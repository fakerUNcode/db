Fixes #16282

### Problem

When `SET ... GET ...` is propagated to replicas / AOF, the `GET` option is dropped by scanning the argument vector for tokens equal to `"get"`. The value of a conditional option (`IFEQ`/`IFNE`/`IFDEQ`/`IFDNE`) is an arbitrary string; if it is literally `get`, the scan strips it as well and propagates a syntactically broken command, e.g.:

```
127.0.0.1:6379> SET foo get
127.0.0.1:6379> SET foo bar GET IFEQ get     # succeeds, foo = bar
```

The AOF/replication stream receives `SET foo bar IFEQ` (missing the value). After an AOF restart the write is lost:

```
# AOF replay log: == CRITICAL == This server is sending an error to its
# AOF-loading-client: '-ERR syntax error' after processing the command 'set'
127.0.0.1:6379> GET foo
"get"          # the write is gone
```

### Solution

Make the strip walk option-aware (in `setGenericCommand`):

* removing an argument with `rewriteClientCommandArgument(c, j, NULL)` shifts the following arguments into its slot, so after a removal the same index is revisited instead of advancing (the old code iterated backwards to avoid the shifting problem);
* when a conditional token (`ifeq`/`ifne`/`ifdeq`/`ifdne`) is seen, its value is skipped (`j += 2`), so a value of `"get"` is never examined as an option.

Expire-option values cannot collide (`EX/PX/EXAT/PXAT` values are validated numeric before the command succeeds), so only the conditional options need the skip.

### Verification

1. Standalone repro with `--appendonly yes`:

```
before fix: AOF contains *4 SET foo bar IFEQ        -> replay error, foo = "get"
after fix:  AOF contains *5 SET foo bar IFEQ get    -> clean replay, foo = "bar"
```

2. New regression test in `tests/unit/type/string.tcl` (`Extended SET GET strips only the GET option when propagating`) uses `attach_to_replication_stream` to assert the propagated command is exactly `set foo bar IFEQ get`; it fails on the previous code which propagated `set foo bar IFEQ`.

3. Edge cases covered by existing + new tests: repeated `GET` tokens are still all stripped; `SET k get GET` (value equals "get") still propagates intact; conditional + expire combinations unchanged (`SET ... GET ... EX n` is fully rewritten to `SET ... PXAT n` before the GET strip).

4. `./runtest --single unit/type/string`, plus `unit/expire`, `unit/dump`, `unit/other`, `unit/aofrw` — all pass.
