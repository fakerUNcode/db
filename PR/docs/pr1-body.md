Fixes #16283

### Problem

`SET key value GET IFDEQ <digest>` (also `IFDNE`) pushes the `GET` reply (the old value) *before* validating the digest, and only then rejects an invalid digest. A client therefore receives **two replies for a single command**, e.g. on current `unstable`:

```
127.0.0.1:6379> SET k abc
127.0.0.1:6379> SET k v GET IFDEQ zzz        # one command
-> "$3\r\nabc\r\n"                            # reply 1 (GET)
   "-ERR must be exactly 16 hexadecimal characters\r\n"   # reply 2
```

Any client reading one reply per command desynchronizes on the next command. Additionally, whether the digest error surfaced at all depended on database state: with the key missing, the command aborted early (nil) and the malformed digest was silently accepted; against a wrong-type key, `WRONGTYPE` masked it.

### Solution

Validate the digest at argument-parsing time (`parseExtendedStringArgumentsOrReply`, the `IFDEQ`/`IFDNE` branches), before any reply is emitted. The late re-validation inside `setGenericCommand` becomes dead code and is removed. Error precedence now matches Redis convention: argument-validation errors are deterministic and reported before any state-dependent behavior (missing key, wrong type).

### Verification

1. Raw protocol, before vs after:

```
$ printf '*6\r\n$3\r\nSET\r\n$1\r\nk\r\n$1\r\nv\r\n$3\r\nGET\r\n$5\r\nIFDEQ\r\n$3\r\nzzz\r\n*1\r\n$4\r\nPING\r\n' | nc localhost 6379
before: "$3\r\nabc\r\n-ERR must be exactly 16 hexadecimal characters\r\n+PONG\r\n"
after:  "-ERR must be exactly 16 hexadecimal characters\r\n+PONG\r\n"
```

2. A valid digest still takes the normal path end to end (`SET k v GET IFDNE 0000000000000000` returns the old value and writes `v`).

3. New regression test in `tests/unit/type/string.tcl` (`Extended SET with GET and an invalid IFDEQ/IFDNE digest replies with a single error`) asserts the single error reply with `readraw`; it fails on the previous code because the first reply is a bulk string, not an error.

4. Adjusted existing tests that relied on the state-dependent ordering (short digests like `1234567890` used in "key doesn't exist" / "wrong type" cases replaced with valid 16-char digests; the semantics under test are unchanged).

5. `./runtest --single unit/type/string` plus `unit/type/incr`, `unit/type/increx`, `unit/other`, `unit/info-keysizes` — all pass.
