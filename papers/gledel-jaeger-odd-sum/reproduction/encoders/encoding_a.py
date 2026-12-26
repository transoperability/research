"""CNF generation extracted from the historical Encoding A; no solver is imported."""

def build(a, b, c, k):
    dims = (a, b, c)
    clauses: list[list[int]] = []
    next_var = 1

    def new_var() -> int:
        nonlocal next_var
        v = next_var
        next_var += 1
        return v

    x = [
        [[new_var() for _ in range(dims[p])] for p in range(3)]
        for _ in range(k)
    ]

    for t in range(k):
        for p in range(3):
            vs = x[t][p]
            clauses.append(vs[:])
            for i in range(len(vs)):
                for j in range(i + 1, len(vs)):
                    clauses.append([-vs[i], -vs[j]])

    # 1) q_0 = (0, 0, 0)
    for p in range(3):
        clauses.append([x[0][p][0]])

    # 2) Per-peg color first-appearance ordering across t=1..k-1
    for p in range(3):
        for col in range(2, dims[p]):
            for t in range(1, k):
                clauses.append([-x[t][p][col]] + [x[s][p][col - 1] for s in range(1, t)])

    # 3) At most 1 unused color per peg
    for p in range(3):
        m = dims[p]
        used = [new_var() for _ in range(m)]
        for col in range(m):
            clauses.append([-used[col]] + [x[t][p][col] for t in range(k)])
            for t in range(k):
                clauses.append([-x[t][p][col], used[col]])
        for c1 in range(m):
            for c2 in range(c1 + 1, m):
                clauses.append([used[c1], used[c2]])

    # Hamming-1
    for p in range(3):
        m = dims[p]
        for u_p in range(m):
            for v_p in range(u_p + 1, m):
                cl = []
                for t in range(k):
                    cl.append(x[t][p][u_p])
                    cl.append(x[t][p][v_p])
                clauses.append(cl)

    # Hamming-2
    for p1, p2 in [(0, 1), (0, 2), (1, 2)]:
        for u1 in range(dims[p1]):
            for v1 in range(u1 + 1, dims[p1]):
                for u2 in range(dims[p2]):
                    for v2 in range(dims[p2]):
                        if u2 == v2:
                            continue
                        ds = [new_var() for _ in range(k)]
                        clauses.append(ds)
                        for t in range(k):
                            d = ds[t]
                            clauses.append([-d, -x[t][p1][u1], -x[t][p2][v2]])
                            clauses.append([-d, -x[t][p1][v1], -x[t][p2][u2]])
                            clauses.append([-d, x[t][p1][u1], x[t][p1][v1], x[t][p2][u2], x[t][p2][v2]])

    # Hamming-3
    for u0 in range(a):
        for v0 in range(u0 + 1, a):
            for u1 in range(b):
                for v1 in range(b):
                    if u1 == v1:
                        continue
                    for u2 in range(c):
                        for v2 in range(c):
                            if u2 == v2:
                                continue
                            ds = [new_var() for _ in range(k)]
                            clauses.append(ds)
                            for t in range(k):
                                d = ds[t]
                                clauses.append([
                                    -d,
                                    x[t][0][u0], x[t][0][v0],
                                    x[t][1][u1], x[t][1][v1],
                                    x[t][2][u2], x[t][2][v2],
                                ])
                                clauses.append([-d, -x[t][0][u0], -x[t][1][v1], x[t][2][u2], x[t][2][v2]])
                                clauses.append([-d, -x[t][0][u0], -x[t][2][v2], x[t][1][u1], x[t][1][v1]])
                                clauses.append([-d, -x[t][0][v0], -x[t][1][u1], x[t][2][u2], x[t][2][v2]])
                                clauses.append([-d, -x[t][0][v0], -x[t][2][u2], x[t][1][u1], x[t][1][v1]])
                                clauses.append([-d, -x[t][1][u1], -x[t][2][v2], x[t][0][u0], x[t][0][v0]])
                                clauses.append([-d, -x[t][1][v1], -x[t][2][u2], x[t][0][u0], x[t][0][v0]])

    return next_var - 1, clauses
