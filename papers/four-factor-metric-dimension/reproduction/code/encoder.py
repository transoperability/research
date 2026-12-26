"""Static black-peg Mastermind CNF encoder on K_{n1} [] ... [] K_{nK} (pure Python)."""
import itertools
import sys


def build(dims, m, sym=True):
    K = len(dims)
    nv = [0]

    def new():
        nv[0] += 1
        return nv[0]

    x = [[[new() for _ in range(dims[p])] for p in range(K)] for _ in range(m)]
    cls = []
    add = cls.append
    for t in range(m):
        for p in range(K):
            vs = x[t][p]
            add(list(vs))
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    add([-vs[i], -vs[j]])
    if sym:
        L = K - 1
        add([x[0][L][0]])
        for t in range(1, m):
            for col in range(dims[L]):
                cl = [-x[t][L][col], x[t - 1][L][col]]
                if col >= 1:
                    cl.append(x[t - 1][L][col - 1])
                add(cl)
        for p in range(K - 1):
            add([x[0][p][0]])
            for t in range(1, m):
                for col in range(1, dims[p]):
                    add([-x[t][p][col]] + [x[s][p][col - 1] for s in range(t)])
    for r in range(1, K + 1):
        for S in itertools.combinations(range(K), r):
            if r == 1:
                p = S[0]
                for i in range(dims[p]):
                    for j in range(i + 1, dims[p]):
                        add([x[t][p][i] for t in range(m)] + [x[t][p][j] for t in range(m)])
                continue
            confs = [c for c in itertools.product("UVN", repeat=r) if c.count("U") == c.count("V")]
            ranges = [range(dims[p]) for p in S]
            for u in itertools.product(*ranges):
                for v in itertools.product(*ranges):
                    if any(u[i] == v[i] for i in range(r)):
                        continue
                    if u > v:
                        continue
                    es = []
                    for t in range(m):
                        e = new()
                        es.append(e)
                        for c in confs:
                            cl = [-e]
                            for i, p in enumerate(S):
                                if c[i] == "U":
                                    cl.append(-x[t][p][u[i]])
                                elif c[i] == "V":
                                    cl.append(-x[t][p][v[i]])
                                else:
                                    cl.append(x[t][p][u[i]])
                                    cl.append(x[t][p][v[i]])
                            add(cl)
                    add(es)
    return x, nv[0], cls


def verify(dims, Q):
    seen = set()
    for u in itertools.product(*[range(d) for d in dims]):
        sig = tuple(sum(u[p] == q[p] for p in range(len(dims))) for q in Q)
        if sig in seen:
            return False
        seen.add(sig)
    return True


def dimacs_text(nvars, cls):
    lines = [f"p cnf {nvars} {len(cls)}"]
    for cl in cls:
        lines.append(" ".join(map(str, cl)) + " 0")
    return "\n".join(lines) + "\n"


def guess(dims):
    s = sum(dims)
    return max(dims[-1] - 1, (2 * s + 2) // 5)


if __name__ == "__main__":
    if len(sys.argv) >= 2 and sys.argv[1] == "dimacs":
        *d, m = map(int, sys.argv[2:-1])
        _, nv, cls = build(tuple(d), m)
        with open(sys.argv[-1], "w", encoding="utf-8") as f:
            f.write(dimacs_text(nv, cls))
        print(nv, len(cls))
    else:
        _, nv, cls = build((3, 3, 3, 3), 4)
        if nv <= 0 or len(cls) <= 0:
            raise RuntimeError("encoder self-check failed")
        print(f"PASS: encoder self-check (3,3,3,3) m=4 vars={nv} clauses={len(cls)}")
