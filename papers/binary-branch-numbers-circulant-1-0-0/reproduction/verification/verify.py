"""Replay for INFORMATICA_MIXCOL_BITBRANCH_THM1 (stdlib, run from the bundle root).
For circ(2,3,1,1) over GF(2^m), m=2,3,4,8, as a 4m x 4m binary matrix A:
 D(A), D(A^T) with D(B)=min_{x!=0} wt(x)+wt(Bx) (exhaustive by input weight, stopping once best <= w+1);
 field MDS test (all square submatrices nonsingular);
 Theorem 1' bound ceil((2D-1)n/D), applied only when D(A^T)>=5."""
import itertools, math, sys
POLY = {2: 0b111, 3: 0b1011, 4: 0b10011, 8: 0b100011011}
def gmul(a, b, m):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> m & 1: a ^= POLY[m]
    return r
def matrix(m):
    coef = [2, 3, 1, 1]; rows = []
    for o in range(4):
        for k in range(m):
            row = 0
            for j in range(4):
                c = coef[(j - o) % 4]
                for i in range(m):
                    if gmul(1 << i, c, m) >> k & 1: row |= 1 << (j * m + i)
            rows.append(row)
    return rows
par = lambda v: bin(v).count('1') & 1
def D(rows, n):
    best = 99
    for w in range(1, n + 1):
        if w + 1 >= best: break
        for S in itertools.combinations(range(n), w):
            x = sum(1 << i for i in S); best = min(best, w + sum(par(r & x) for r in rows))
    return best
def det(M, m):
    M = [r[:] for r in M]; k = len(M); d = 1
    for c in range(k):
        p = next((r for r in range(c, k) if M[r][c]), None)
        if p is None: return 0
        M[c], M[p] = M[p], M[c]; d = gmul(d, M[c][c], m)
        inv = next(x for x in range(1, 1 << m) if gmul(x, M[c][c], m) == 1)
        for r in range(c + 1, k):
            f = gmul(M[r][c], inv, m)
            if f: M[r] = [M[r][j] ^ gmul(f, M[c][j], m) for j in range(k)]
    return d
def singular(m):
    C = [[[2, 3, 1, 1][(j - i) % 4] for j in range(4)] for i in range(4)]
    return sum(1 for k in range(1, 5) for R in itertools.combinations(range(4), k) for Cc in itertools.combinations(range(4), k)
               if det([[C[r][c] for c in Cc] for r in R], m) == 0)
expect = {2: (4, 4, None), 3: (6, 6, 22), 4: (6, 6, 30), 8: (6, 6, 59)}
expect_sing = {2: None, 3: 4, 4: 0, 8: 0}
ok = True
for m in (2, 3, 4, 8):
    R = matrix(m); n = 4 * m
    RT = [sum(((R[u] >> v) & 1) << u for u in range(n)) for v in range(n)]
    dA, dT = D(R, n), D(RT, n)
    lb = math.ceil((2 * dA - 1) * n / dA) if dT >= 5 else None
    sg = singular(m) if m > 2 else None
    good = (dA, dT, lb) == expect[m] and sg == expect_sing[m]
    print(f"m={m} n={n} D(A)={dA} D(A^T)={dT} singular_submatrices={sg} thm1prime_bound={lb} {'PASS' if good else 'FAIL'}"); ok &= good
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
