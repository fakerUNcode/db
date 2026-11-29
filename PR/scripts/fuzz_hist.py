import socket, random, sys

HOST, PORT = "127.0.0.1", int(sys.argv[1]) if len(sys.argv) > 1 else 7399
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
NOPS = int(sys.argv[3]) if len(sys.argv) > 3 else 20000
random.seed(SEED)


class R:
    def __init__(self, host, port):
        self.s = socket.create_connection((host, port))
        self.buf = b""

    def cmd(self, *args):
        out = b"*%d\r\n" % len(args)
        for a in args:
            if isinstance(a, str):
                a = a.encode()
            elif isinstance(a, int):
                a = str(a).encode()
            out += b"$%d\r\n%s\r\n" % (len(a), a)
        self.s.sendall(out)
        return self.read()

    def readline(self):
        while b"\r\n" not in self.buf:
            d = self.s.recv(65536)
            if not d:
                raise ConnectionError("closed")
            self.buf += d
        l, self.buf = self.buf.split(b"\r\n", 1)
        return l

    def read(self):
        line = self.readline()
        t, rest = line[:1], line[1:]
        if t == b"+":
            return rest.decode()
        if t == b"-":
            return Exception(rest.decode())
        if t == b":":
            return int(rest)
        if t == b"$":
            n = int(rest)
            if n == -1:
                return None
            while len(self.buf) < n + 2:
                d = self.s.recv(65536)
                if not d:
                    raise ConnectionError("closed")
                self.buf += d
            v, self.buf = self.buf[:n], self.buf[n + 2:]
            return v
        if t == b"*":
            n = int(rest)
            if n == -1:
                return None
            return [self.read() for _ in range(n)]
        raise ValueError(line)


r = R(HOST, PORT)
print("PING ->", r.cmd("PING"))
print("assert ->", r.cmd("DEBUG", "KEYSIZES-HIST-ASSERT", "1"))

KEYS = ["k%d" % i for i in range(12)]
FIEL = ["f%d" % i for i in range(6)]
MEMB = ["m%d" % i for i in range(8)]
hist = []


def run(*args):
    hist.append(list(args))
    if len(hist) > 400:
        hist.pop(0)
    try:
        return r.cmd(*args)
    except (ConnectionError, BrokenPipeError, socket.timeout, OSError):
        print("!!! CONNECTION LOST after:", args)
        print("!!! last commands:")
        for h in hist[-80:]:
            if h[0] in ("RESTORE",):
                print("   ", h[0], h[1], "<dump...>")
            else:
                print("   ", h)
        sys.exit(2)


def rand_val():
    c = random.random()
    if c < 0.2:
        return ""
    if c < 0.4:
        return "x" * random.choice([1, 2, 3, 5, 9, 17, 33])
    return "v%d" % random.randint(0, 50)


def build_op():
    k = random.choice(KEYS)
    k2 = random.choice(KEYS)
    f = random.choice(FIEL)
    m = random.choice(MEMB)
    c = random.random()
    if c < 0.06:
        return ["SET", k, rand_val()]
    if c < 0.08:
        return ["SET", k, rand_val(), "EX", str(random.choice([1, 2, 50]))]
    if c < 0.10:
        return ["GETDEL", k]
    if c < 0.12:
        return ["DEL", k]
    if c < 0.13:
        return ["UNLINK", k]
    if c < 0.15:
        return ["APPEND", k, rand_val()]
    if c < 0.17:
        return ["SETRANGE", k, str(random.choice([0, 1, 5, 40, 300])), rand_val()]
    if c < 0.19:
        return ["SETBIT", k, str(random.choice([0, 1, 7, 64, 1000])), str(random.choice([0, 1]))]
    if c < 0.21:
        return ["PEXPIREAT", k, str(random.choice([1, 1000]))]
    if c < 0.22:
        return ["GETEX", k, "EX", "5"]
    if c < 0.26:
        flags = random.choice([[], ["NX"], ["XX"], ["GT"], ["LT"], ["CH"]])
        return ["ZADD", k] + flags + [str(random.randint(0, 99)), m]
    if c < 0.27:
        return ["ZADD", k, "INCR", str(random.choice([-5, 1, 2])), m]
    if c < 0.29:
        return ["ZREM", k, m]
    if c < 0.30:
        return ["ZPOPMIN", k, str(random.choice([1, 2, 5]))]
    if c < 0.31:
        return ["ZREMRANGEBYRANK", k, "0", "-1"]
    if c < 0.32:
        return ["ZRANGESTORE", k2, k, "0", "-1"]
    if c < 0.35:
        return ["SADD", k, m]
    if c < 0.36:
        return ["SREM", k, m]
    if c < 0.37:
        return ["SPOP", k, str(random.choice([1, 2, 5]))]
    if c < 0.38:
        return ["SMOVE", k, k2, m]
    if c < 0.40:
        return ["SINTERSTORE", k2, k, k2]
    if c < 0.41:
        return ["SDIFFSTORE", k2, k, k2]
    if c < 0.44:
        return ["LPUSH", k, m]
    if c < 0.46:
        return ["LPOP", k, str(random.choice([1, 2, 5]))]
    if c < 0.47:
        return ["LREM", k, str(random.choice([0, 1, 3])), m]
    if c < 0.48:
        return ["LTRIM", k, str(random.choice([0, 1])), str(random.choice([-1, 0, 2]))]
    if c < 0.49:
        return ["LMOVE", k, k2, random.choice(["LEFT", "RIGHT"]), random.choice(["LEFT", "RIGHT"])]
    if c < 0.52:
        return ["HSET", k, f, rand_val()]
    if c < 0.54:
        return ["HDEL", k, f]
    if c < 0.56:
        return ["HSET", k, f, rand_val(), "EX", str(random.choice([1, 2, 60]))]
    if c < 0.58:
        return ["HINCRBY", k, f, str(random.choice([1, -1, 5]))]
    if c < 0.60:
        return ["XADD", k, "*", f, rand_val()]
    if c < 0.61:
        return ["XTRIM", k, "MAXLEN", str(random.choice([0, 1, 5]))]
    if c < 0.63:
        return ["RENAME", k, k2]
    if c < 0.65:
        return ["COPY", k, k2]
    if c < 0.66:
        return ["COPY", k, k2, "REPLACE"]
    if c < 0.67:
        return ["MOVE", k, "15"]
    if c < 0.69:
        d = run("DUMP", k)
        if isinstance(d, bytes):
            return ["RESTORE", k2, "0", d, "REPLACE"]
        return ["PING"]
    if c < 0.72:
        return ["TOUCH", k]
    if c < 0.73:
        return ["SELECT", "15"]
    if c < 0.75:
        return ["SELECT", "0"]
    if c < 0.76:
        return ["DBSIZE"]
    return ["SET", k, rand_val()]


for i in range(NOPS):
    op = build_op()
    run(*op)
    if i % 5000 == 0:
        print("op", i, flush=True)
print("DONE", NOPS, "ops, seed", SEED)
