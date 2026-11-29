# Root-cause comment draft for redis/redis#16159

> 用途：作为对已有 issue #16159 的「补充完善」。发布时直接粘贴正文部分。
> 状态：草稿，等待用户 GitHub 认证后发布。

---

## Body

Hi @doc-sheet @sundb — I dug into this and can reproduce both symptoms deterministically on **8.0.4**; they are two visible artifacts of the same underlying drift that was already fixed on master by #13923 (May 2025, first released in 8.2), plus two 8.0.x-specific rendering quirks.

**Root cause (pre-#13923):** when a command emptied a collection element-by-element and then deleted the now-empty key, the deletion went through plain `dbDelete()` → `kvsUpdateHistogram(type, oldLen=0, -1)` → `hist[0]--`, although bin 0 was never incremented for collection types that cannot be empty (list/set/zset/hash). Each such lifecycle leaks `-1` into bin 0 and `+1` into the bin of the last real size. Over years of traffic this accumulates to exactly the kind of small negative counts seen here (e.g. `0=18446744073706783108` = -2,768,508).

**Minimal repro on 8.0.4:**

```
$ redis-server --version # 8.0.4
127.0.0.1:6379> ZADD z 1 a 2 b 3 c
(integer) 3
127.0.0.1:6379> INFO keysizeS   # -> db0_distrib_zsets_items:2=1
127.0.0.1:6379> ZREMRANGEBYRANK z 0 -1
(integer) 3
127.0.0.1:6379> ZADD z2 1 a
(integer) 1
127.0.0.1:6379> INFO keysizes
db0_distrib_zsets_items:0=18446744073709551615,1=12=1
```

Both artifacts visible in that one line:

1. `0=18446744073709551615` is bin 0 = **-1**. On 8.0.x the histogram array is `uint64_t`, so the decrement wraps to 2^64-1 and is printed via `%llu`. (`z` also leaves a `+1` residue in bin `2` — the row should have been empty.)
2. `1=12=1` shows the **missing comma** @doc-sheet observed: the 8.0.x printer decides the separator from the accumulated `cnt == 0` (`cnt += kvstoreHist[i]`), not from "did we already print a bin". The wrapped -1 cancels the following positive counts back to 0, so the next bin is appended without a comma.

**Why current master (and 8.2+) is not affected:**

- #13923 introduced `dbDeleteSkipKeysizesUpdate()` and converted all empty-then-delete command flows to it, so bin 0 is never debited for unempty-able types (the transient bin-0 bridge is balanced).
- The printer was since rewritten (`printed` flag, `int64_t` rows), so even a hypothetical drift would neither wrap nor eat separators.
- I verified empirically on current master (255.255.255): ~1.4M randomized adversarial ops across all collection types (empty-and-delete flows, type overwrites, RENAME/COPY/MOVE/DUMP+RESTORE, expiry/lazy-expire/lazyfree variants, hash-field expiry), with `DEBUG KEYSIZES-HIST-ASSERT 1` live scan-comparison enabled plus a `DEBUG_ASSERTIONS` build (fires on any `hist[bin]--` dipping below zero) — zero drift, zero negative bins.

**Suggestion:** unless the 8.0 branch is still getting backports, I think this can be closed as fixed by #13923 / released with 8.2+. The same reasoning answers the "sometimes no comma" observation in [comment](https://github.com/redis/redis/issues/16159#issuecomment-): it is the `uint64_t` wrap interacting with the old separator logic, not a formatting bug of its own.
