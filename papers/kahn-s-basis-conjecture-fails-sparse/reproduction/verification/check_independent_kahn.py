"""Independent checker: Kahn's basis conjecture, Harvey arXiv:2612.37886v1, and an
8-element rank-4 sparse paving matroid M_sp.

Written from the definitions only (bases, exchange axiom, paving, Kahn selection).
Imports: itertools, sys.  Usage: python3 -I -B check_independent_kahn.py [--mut K]
Exit code 0 iff every check passes.
"""
import itertools
import sys

MUT = 0
if len(sys.argv) >= 3 and sys.argv[1] == "--mut":
    MUT = int(sys.argv[2])

RESULTS = []


def rec(name, ok, detail):
    RESULTS.append(ok)
    print("%-4s %s %s" % ("PASS" if ok else "FAIL", name, detail))


def popc(x):
    return bin(x).count("1")


def mask(it):
    m = 0
    for e in it:
        m |= 1 << e
    return m


# ---------------------------------------------------------------------------
# Generic matroid tools on ground set {0..N-1}, bases given as bitmasks
# ---------------------------------------------------------------------------
def exchange_ok(bases):
    S = set(bases)
    for A in bases:
        for B in bases:
            d = A & ~B
            x = 0
            while d:
                if d & 1:
                    bx = A & ~(1 << x)
                    e = B & ~A
                    y = 0
                    found = False
                    while e:
                        if e & 1 and (bx | (1 << y)) in S:
                            found = True
                            break
                        e >>= 1
                        y += 1
                    if not found:
                        return False
                d >>= 1
                x += 1
    return True


def indep_table(N, bases):
    t = [False] * (1 << N)
    for b in bases:
        sub = b
        while True:
            t[sub] = True
            if sub == 0:
                break
            sub = (sub - 1) & b
    return t


def min_circuit_size(N, ind):
    best = N + 1
    for s in range(1 << N):
        if not ind[s]:
            # circuit: every proper subset independent
            ok = True
            x = s
            i = 0
            while x:
                if x & 1 and not ind[s & ~(1 << i)]:
                    ok = False
                    break
                x >>= 1
                i += 1
            if ok and popc(s) < best:
                best = popc(s)
    return best


def kahn_solve(grid, ind, count_all=False, limit=None):
    """grid[i][j] = list of elements; ind = independence table.
    Returns (number_of_solutions_found, one_solution)."""
    n = len(grid)
    rm = [0] * n
    cm = [0] * n
    sol = [[None] * n for _ in range(n)]
    found = [0, None]

    def bt(p):
        if p == n * n:
            found[0] += 1
            if found[1] is None:
                found[1] = [row[:] for row in sol]
            return not count_all
        i, j = divmod(p, n)
        r0 = rm[i]
        c0 = cm[j]
        for e in grid[i][j]:
            bit = 1 << e
            if (r0 & bit) or (c0 & bit):
                continue
            nr = r0 | bit
            nc = c0 | bit
            if not ind[nr] or not ind[nc]:
                continue
            rm[i] = nr
            cm[j] = nc
            sol[i][j] = e
            if bt(p + 1):
                return True
            if limit is not None and found[0] >= limit:
                return True
        rm[i] = r0
        cm[j] = c0
        return False

    bt(0)
    return found[0], found[1]


def verify_selection(grid, sol, bases_set):
    n = len(grid)
    for i in range(n):
        for j in range(n):
            if sol[i][j] not in grid[i][j]:
                return False
    for i in range(n):
        r = [sol[i][j] for j in range(n)]
        c = [sol[j][i] for j in range(n)]
        if len(set(r)) != n or len(set(c)) != n:
            return False
        if mask(r) not in bases_set or mask(c) not in bases_set:
            return False
    return True


# ---------------------------------------------------------------------------
# Part A.  Harvey's wheel M(W_n), n = 2m.  Spokes s_0..s_{n-1} = 0..n-1,
# rims r_0..r_{n-1} = n..2n-1.  Hub = vertex 0, outer vertex k+1.
# s_k = {0, k+1},  r_k = {k+1, (k+1) mod n + 1}.
# ---------------------------------------------------------------------------
def wheel_edges(n):
    E = []
    for k in range(n):
        E.append((0, k + 1))
    for k in range(n):
        E.append((k + 1, (k + 1) % n + 1))
    return E


def forest_table(nv, E):
    ne = len(E)
    t = [False] * (1 << ne)
    for s in range(1 << ne):
        par = list(range(nv))

        def f(u):
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            return u
        ok = True
        for k in range(ne):
            if s >> k & 1:
                a = f(E[k][0])
                b = f(E[k][1])
                if a == b:
                    ok = False
                    break
                par[a] = b
        t[s] = ok
    return t


def is_spanning_tree(nv, E, elems):
    if len(elems) != nv - 1 or len(set(elems)) != nv - 1:
        return False
    par = list(range(nv))

    def f(u):
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        return u
    for k in elems:
        a = f(E[k][0])
        b = f(E[k][1])
        if a == b:
            return False
        par[a] = b
    return True


def harvey_grid(m, r, c):
    n = 2 * m
    OS = [2 * k for k in range(m)]
    ES = [2 * k + 1 for k in range(m)]
    OR = [n + 2 * k for k in range(m)]
    ER = [n + 2 * k + 1 for k in range(m)]
    g = []
    for i in range(n):
        row = []
        for j in range(n):
            rims = OR if i < r else ER
            spk = OS if j < c else ES
            row.append(sorted(rims + spk))
        g.append(row)
    return g


# ===========================================================================
# 1. Harvey n = 4 (Theorem 5 of the PDF): bases, unsolvability
# ===========================================================================
E4 = wheel_edges(4)
T4 = forest_table(5, E4)
W4_bases = [mask(c) for c in itertools.combinations(range(8), 4) if T4[mask(c)]]
W4_set = set(W4_bases)
ind_w4 = indep_table(8, W4_bases)
G4 = harvey_grid(2, 1, 1)
cells_ok = all(mask(G4[i][j]) in W4_set for i in range(4) for j in range(4))
rec("W4.bases", len(W4_bases) == 45 and exchange_ok(W4_bases) and cells_ok,
    "bases=%d exchange=ok cells_are_bases=%s" % (len(W4_bases), cells_ok))
rec("W4.not_paving", min_circuit_size(8, ind_w4) == 3, "min_circuit=%d" % min_circuit_size(8, ind_w4))
cnt, _ = kahn_solve(G4, ind_w4, count_all=True)
rec("W4.harvey_thm5_no_selection", cnt == 0, "solutions=%d (complete enumeration)" % cnt)

# ===========================================================================
# 2. The sparse paving matroid M_sp (letter's M_4^sp), same labelling:
#    s1..s4 = 0..3, r1..r4 = 4..7 ; B1=OS+OR, B2=ES+OR, B3=OS+ER, B4=ES+ER
# ===========================================================================
H = [(0, 1, 4, 6), (2, 3, 4, 6), (1, 2, 5, 7), (0, 3, 5, 7),
     (0, 2, 4, 5), (0, 2, 6, 7), (1, 3, 5, 6), (1, 3, 4, 7)]
if MUT == 1:
    H = H[:7]                       # mutation: drop a circuit-hyperplane
if MUT == 2:
    H = H[:7] + [(0, 1, 4, 5)]      # mutation: not sparse paving / not a matroid
Hm = [mask(h) for h in H]
SP_bases = [mask(c) for c in itertools.combinations(range(8), 4) if mask(c) not in Hm]
SP_set = set(SP_bases)
ind_sp = indep_table(8, SP_bases)
dual_bases = [255 ^ b for b in SP_bases]
ind_dual = indep_table(8, dual_bases)
ex = exchange_ok(SP_bases)
mc = min_circuit_size(8, ind_sp)
mcd = min_circuit_size(8, ind_dual)
rec("SP.matroid_and_sparse_paving",
    ex and len(SP_bases) == 62 and mc == 4 and mcd == 4,
    "bases=%d exchange=%s min_circuit=%d min_cocircuit=%d" % (len(SP_bases), ex, mc, mcd))
maxint = max(popc(a & b) for a, b in itertools.combinations(Hm, 2))
rec("SP.hyperplane_intersections", maxint <= 2, "max|H&H'|=%d" % maxint)
B1, B2, B3, B4 = mask((0, 2, 4, 6)), mask((1, 3, 4, 6)), mask((0, 2, 5, 7)), mask((1, 3, 5, 7))
rec("SP.B1..B4_are_bases", all(b in SP_set for b in (B1, B2, B3, B4)), "")

# self-duality: phi = identity on spokes, r_i -> r_{i+1}
phi = [0, 1, 2, 3, 5, 6, 7, 4]
img = set(mask(phi[e] for e in range(8) if b >> e & 1) for b in SP_bases)
rec("SP.self_dual_via_phi", img == set(dual_bases), "")
# not identically self-dual
rec("SP.not_identically_self_dual", set(dual_bases) != SP_set, "")

# Kahn on Harvey's n=4 array, complete enumeration
cnt, _ = kahn_solve(G4, ind_sp, count_all=True)
rec("SP.no_kahn_selection_on_H4", cnt == 0, "solutions=%d (complete enumeration)" % cnt)

# relaxation: each single H relaxed -> solvable; check own solution and the letter's witnesses
letter_w = [
    [[0, 1, 4, 6], [2, 3, 5, 7], [5, 7, 1, 3], [7, 5, 3, 1]],
    [[2, 3, 4, 6], [0, 1, 5, 7], [5, 7, 1, 3], [7, 5, 3, 1]],
    [[0, 3, 4, 6], [2, 1, 5, 7], [5, 7, 1, 3], [7, 5, 3, 1]],
    [[2, 1, 4, 6], [0, 3, 5, 7], [5, 7, 1, 3], [7, 5, 3, 1]],
    [[4, 1, 3, 6], [0, 5, 1, 7], [2, 7, 5, 3], [5, 3, 7, 1]],
    [[6, 1, 3, 4], [0, 5, 7, 1], [2, 7, 5, 3], [7, 3, 1, 5]],
    [[4, 1, 3, 6], [0, 5, 7, 1], [2, 7, 5, 3], [7, 3, 1, 5]],
    [[6, 1, 3, 4], [0, 5, 1, 7], [2, 7, 5, 3], [5, 3, 7, 1]],
]
rel_ok = True
for t in range(len(Hm)):
    bs = set(SP_bases) | {Hm[t]}
    ind_t = indep_table(8, list(bs))
    c_t, s_t = kahn_solve(G4, ind_t)
    good = c_t > 0 and verify_selection(G4, s_t, bs) and verify_selection(G4, letter_w[t], bs) \
        and not verify_selection(G4, letter_w[t], SP_set)
    rel_ok = rel_ok and good
rec("SP.each_single_relaxation_solvable", rel_ok, "8/8 own solver + letter witnesses")

# the two extra compatible hyperplanes {spokes}, {rims}
H10 = Hm + [mask((0, 1, 2, 3)), mask((4, 5, 6, 7))]
b10 = [mask(c) for c in itertools.combinations(range(8), 4) if mask(c) not in H10]
ind10 = indep_table(8, b10)
c10, _ = kahn_solve(G4, ind10, count_all=True)
rec("SP10.also_matroid_and_counterexample",
    exchange_ok(b10) and len(b10) == 60 and min_circuit_size(8, ind10) == 4 and c10 == 0,
    "10 hyperplanes: still sparse paving, still no selection")

# Identification with named matroids (data copied from the SageMath catalogue,
# which cites Oxley, Matroid Theory, 2nd ed., 2011, pp. 650-651).
def find_iso(X, Y):
    X = list(X)
    Y = set(Y)
    if len(X) != len(Y):
        return None
    for p in itertools.permutations(range(8)):
        if all(mask(p[e] for e in range(8) if x >> e & 1) in Y for x in X):
            return p
    return None


P8pp_nsc = ["abfh", "bceg", "cdfh", "adeg", "acef", "bdfg", "acgh", "bdeh"]
P8pp_H = [mask("abcdefgh".index(ch) for ch in w) for w in P8pp_nsc]
P8_mat = [[1, 0, 0, 0, 2, 1, 1, 0], [0, 1, 0, 0, 1, 1, 0, 1],
          [0, 0, 1, 0, 1, 0, 1, 1], [0, 0, 0, 1, 0, 1, 1, 2]]


def det_int(M):
    if len(M) == 1:
        return M[0][0]
    return sum((-1) ** c * M[0][c] * det_int([row[:c] + row[c + 1:] for row in M[1:]]) for c in range(len(M)))


P8_H = [mask(c) for c in itertools.combinations(range(8), 4)
        if det_int([[P8_mat[r][k] for k in c] for r in range(4)]) % 3 == 0]
iso1 = find_iso(Hm, P8pp_H)
iso2 = find_iso(H10, P8_H)
rec("NAME.M_sp_isomorphic_to_P8''", iso1 is not None, "phi=%s" % (iso1,))
rec("NAME.M_sp_plus_2_isomorphic_to_P8(ternary)", iso2 is not None and len(P8_H) == 10, "phi=%s" % (iso2,))

# ===========================================================================
# 3. Representability of M_sp
# ===========================================================================
PERM4 = []
for p in itertools.permutations(range(4)):
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if p[a] > p[b])
    PERM4.append((p, -1 if inv % 2 else 1))


def make_field(p, k, poly):
    """GF(p^k); elements = ints 0..p^k-1 (base-p digits = coefficients);
    poly = list of k+1 coefficients (monic, low degree first) of an irreducible."""
    q = p ** k

    def to_v(a):
        v = []
        for _ in range(k):
            v.append(a % p)
            a //= p
        return v

    def to_i(v):
        a = 0
        for c in reversed(v):
            a = a * p + c
        return a
    add = [[to_i([(x + y) % p for x, y in zip(to_v(a), to_v(b))]) for b in range(q)] for a in range(q)]
    neg = [to_i([(-x) % p for x in to_v(a)]) for a in range(q)]
    mul = [[0] * q for _ in range(q)]
    for a in range(q):
        for b in range(q):
            va, vb = to_v(a), to_v(b)
            prod = [0] * (2 * k)
            for i in range(k):
                for j in range(k):
                    prod[i + j] = (prod[i + j] + va[i] * vb[j]) % p
            for d in range(2 * k - 1, k - 1, -1):
                c = prod[d]
                if c:
                    for t in range(k + 1):
                        prod[d - k + t] = (prod[d - k + t] - c * poly[t]) % p
            mul[a][b] = to_i(prod[:k])
    return q, add, neg, mul


def detk(M, F):
    q, add, neg, mul = F
    k = len(M)
    if k == 0:
        return 1
    if k == 1:
        return M[0][0]
    acc = 0
    for c in range(k):
        sub = [row[:c] + row[c + 1:] for row in M[1:]]
        t = mul[M[0][c]][detk(sub, F)]
        acc = add[acc][t if c % 2 == 0 else neg[t]]
    return acc


COMB = list(itertools.combinations(range(8), 4))
# For [I | A]: the 4x4 minor on columns X is +- the minor of A on
# rows {0..3} \ (X & {0..3}) and columns (X & {4..7}) - 4.
MINOR_IDX = []
for c in [x for x in COMB if mask(x) in Hm] + [x for x in COMB if mask(x) not in Hm]:
    rows = [r for r in range(4) if r not in c]
    colsA = [x - 4 for x in c if x >= 4]
    MINOR_IDX.append((rows, colsA, mask(c) in Hm))


def represents_A(A, F):
    for rows, colsA, isH in MINOR_IDX:
        d = detk([[A[r][cc] for cc in colsA] for r in rows], F)
        if (d == 0) != isH:
            return False
    return True


FIELDS = {
    2: make_field(2, 1, [0, 1]), 3: make_field(3, 1, [0, 1]),
    4: make_field(2, 2, [1, 1, 1]), 5: make_field(5, 1, [0, 1]),
    7: make_field(7, 1, [0, 1]), 8: make_field(2, 3, [1, 1, 0, 1]),
    9: make_field(3, 2, [1, 0, 1]),
}
if MUT == 3:
    # mutation: substitute GF(5) arithmetic for GF(4)
    FIELDS[4] = FIELDS[5]
for p in (11, 13, 17, 19, 23):
    FIELDS[p] = make_field(p, 1, [0, 1])


def basis_cols(A):
    """A = 4x4 rows; returns 8 column vectors of [I | A]."""
    cols = []
    for j in range(4):
        cols.append(tuple(1 if r == j else 0 for r in range(4)))
    for j in range(4):
        cols.append(tuple(A[r][j] for r in range(4)))
    return cols


# 3a. Normalisation: all 16 sets (I - i + j) are bases, so every entry of A is
#     non-zero and row/column scaling makes row 0 and column 0 of A all ones.
swap_ok = all(mask([x for x in range(4) if x != i] + [j]) in SP_set for i in range(4) for j in range(4, 8))
rec("REP.normalisation_lemma_premises", swap_ok and mask((0, 1, 2, 3)) in SP_set, "")

exh = {}
for q in (2, 3, 4, 5):
    F = FIELDS[q]
    nz = list(range(1, F[0]))
    count = 0
    form_ok = True
    for v in itertools.product(nz, repeat=9):
        A = [[1, 1, 1, 1], [1, v[0], v[1], v[2]], [1, v[3], v[4], v[5]], [1, v[6], v[7], v[8]]]
        if represents_A(A, F):
            count += 1
            # letter's normal form A(b,y), columns c4..c7 = (1,1,1,1),(1,by,b,by),(1,1,b,b),(1,y,1,by)
            # after normalising row 0 / col 0 this is: b=A[2][2], y=A[1][3], and
            # row1 = (1,by,1,y), row2 = (1,b,b,1), row3 = (1,by,b,by)
            mul = F[3]
            b = A[2][2]
            y = A[1][3]
            by = mul[b][y]
            if not (A[1] == [1, by, 1, y] and A[2] == [1, b, b, 1] and A[3] == [1, by, b, by]):
                form_ok = False
    exh[q] = (count, form_ok)
rec("REP.no_rep_over_GF2_GF3_GF4",
    exh[2][0] == 0 and exh[3][0] == 0 and exh[4][0] == 0,
    "normalised reps: GF2=%d GF3=%d GF4=%d (exhaustive)" % (exh[2][0], exh[3][0], exh[4][0]))
rec("REP.GF5_all_reps_are_A(b,y)", exh[5][0] > 0 and exh[5][1],
    "normalised reps over GF5=%d, all of the form A(b,y)" % exh[5][0])


def cond_count(F):
    q, add, neg, mul = F
    c = 0
    for b in range(2, q):
        for y in range(2, q):
            by = mul[b][y]
            if by != 1 and mul[by][y] != 1:
                c += 1
    return c


# 3b. Over each listed finite field: A(b,y) represents M_sp exactly when the
#     6-factor condition holds (exhaustive over all b, y in F*)
fam_ok = True
detail = []
for q in (5, 7, 8, 9, 11, 13, 17, 19, 23):
    F = FIELDS[q]
    mul = F[3]
    good = 0
    for b in range(1, q):
        for y in range(1, q):
            by = mul[b][y]
            A = [[1, 1, 1, 1], [1, by, 1, y], [1, b, b, 1], [1, by, b, by]]
            r = represents_A(A, F)
            cnd = b != 1 and y != 1 and by != 1 and mul[by][y] != 1
            if r != cnd:
                fam_ok = False
            if r:
                good += 1
    if good == 0 or good != cond_count(F):
        fam_ok = False
    detail.append("%d:%d" % (q, good))
rec("REP.family_iff_condition_q5..23", fam_ok, "good (b,y) pairs " + " ".join(detail))

# 3c. Polynomial certificate over Z[b,y]: CH minors vanish identically and each
#     basis minor is +-b^i y^j (b-1)^e1 (y-1)^e2 (by-1)^e3 (by^2-1)^e4.
def padd(P, Q, s=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0) + s * v
        if R[k] == 0:
            del R[k]
    return R


def pmul(P, Q):
    R = {}
    for (a, b), u in P.items():
        for (c, d), v in Q.items():
            k = (a + c, b + d)
            R[k] = R.get(k, 0) + u * v
            if R[k] == 0:
                del R[k]
    return R


ONE = {(0, 0): 1}
ZERO = {}
Pb = {(1, 0): 1}
Py = {(0, 1): 1}
Pby = {(1, 1): 1}
COLS_P = [[ONE, ZERO, ZERO, ZERO], [ZERO, ONE, ZERO, ZERO], [ZERO, ZERO, ONE, ZERO], [ZERO, ZERO, ZERO, ONE],
          [ONE, ONE, ONE, ONE], [ONE, Pby, Pb, Pby], [ONE, ONE, Pb, Pb], [ONE, Py, ONE, Pby]]
if MUT == 4:
    COLS_P[7] = [ONE, Py, ONE, Py]  # mutation: wrong normal form entry


def pdet(idx):
    acc = {}
    for p, s in PERM4:
        t = ONE
        for r in range(4):
            t = pmul(t, COLS_P[idx[r]][p[r]])
        acc = padd(acc, t, s)
    return acc


FACT = [padd(Pb, ONE, -1), padd(Py, ONE, -1), padd(Pby, ONE, -1), padd({(1, 2): 1}, ONE, -1)]


def ppow(P, e):
    R = ONE
    for _ in range(e):
        R = pmul(R, P)
    return R


PRODS = []
for e in itertools.product(range(3), repeat=4):
    pr = ONE
    for k in range(4):
        pr = pmul(pr, ppow(FACT[k], e[k]))
    PRODS.append((e, pr))


def factors_ok(D):
    if not D:
        return False
    # strip monomial content
    mi = min(k[0] for k in D)
    mj = min(k[1] for k in D)
    Dn = {(a - mi, b - mj): v for (a, b), v in D.items()}
    for e, pr in PRODS:
        if pr == Dn:
            return True
        neg = {k: -v for k, v in pr.items()}
        if neg == Dn:
            return True
    return False


cert_ok = True
used = [0, 0, 0, 0]
for c in COMB:
    D = pdet(c)
    if mask(c) in Hm:
        if D:
            cert_ok = False
    else:
        if not factors_ok(D):
            cert_ok = False
D4567 = pdet((4, 5, 6, 7))
target = pmul(ppow(FACT[0], 2), FACT[3])
letter_target = pmul(Pb, target)
sgn_ok = D4567 == target or {k: -v for k, v in D4567.items()} == target
rec("REP.polynomial_certificate_Z[b,y]", cert_ok and sgn_ok,
    "8 CH minors == 0, 62 basis minors = +-monomial*product of {b-1,y-1,by-1,by^2-1}")
rec("REP.det(A)=(b-1)^2(by^2-1)_not_letter's_b(b-1)^2(by^2-1)",
    sgn_ok and D4567 != letter_target and {k: -v for k, v in D4567.items()} != letter_target, "")

# ===========================================================================
# 4. Harvey wheel family H_{2m}(r,c)
# ===========================================================================
def wheel_ctx(m):
    n = 2 * m
    E = wheel_edges(n)
    return n, E


def check_sel_early(m, g, a):
    n = 2 * m
    E = wheel_edges(n)
    for i in range(n):
        for j in range(n):
            if a[i][j] not in g[i][j]:
                return False
    for i in range(n):
        if not is_spanning_tree(n + 1, E, a[i]):
            return False
        if not is_spanning_tree(n + 1, E, [a[k][i] for k in range(n)]):
            return False
    return True



# 4a. m = 2: exhaustive solvability for all (r,c) in [1,3]^2
law_ok = True
n, E = wheel_ctx(2)
T = forest_table(n + 1, E)
for r in range(1, n):
    for c in range(1, n):
        cnt, sol_ = kahn_solve(harvey_grid(2, r, c), T)
        expect = (r * c) % 2 == 0
        if MUT == 5 and (r, c) == (1, 1):
            expect = True   # mutation: claim Harvey's H_4(1,1) solvable
        if (cnt > 0) != expect:
            law_ok = False
        if cnt > 0 and not check_sel_early(2, harvey_grid(2, r, c), sol_):
            law_ok = False
rec("WHEEL.m=2_solvable_iff_2|rc", law_ok, "exhaustive over 9 grids")

# 4a'. m = 3: solution certificates for every (r,c) with 3 | rc (SAT models,
#      verified here); the 16 grids with 3 !| rc were shown UNSAT separately
#      (kissat + drat-trim), and by the hand proof.
MODELS3 = {
    (3, 1, 3): [[6, 10, 8, 5, 3, 1], [2, 0, 7, 11, 9, 3], [9, 4, 0, 7, 1, 11], [11, 9, 2, 3, 7, 5], [4, 2, 11, 9, 5, 7], [0, 7, 4, 1, 11, 9]],
    (3, 2, 3): [[6, 2, 0, 8, 5, 10], [8, 4, 10, 6, 1, 3], [0, 11, 9, 1, 3, 7], [4, 7, 2, 9, 11, 5], [11, 0, 7, 3, 9, 1], [2, 9, 4, 5, 7, 11]],
    (3, 4, 3): [[4, 8, 6, 10, 3, 1], [0, 2, 4, 6, 8, 10], [10, 0, 8, 5, 6, 3], [6, 10, 2, 1, 5, 8], [2, 4, 0, 7, 9, 11], [9, 7, 11, 3, 1, 5]],
    (3, 5, 3): [[2, 8, 10, 1, 5, 6], [0, 6, 4, 8, 10, 3], [8, 10, 6, 3, 1, 5], [6, 0, 8, 5, 3, 10], [10, 4, 2, 6, 8, 1], [4, 2, 0, 9, 11, 7]],
    (3, 3, 1): [[8, 5, 3, 10, 1, 6], [10, 1, 6, 3, 5, 8], [6, 10, 5, 1, 8, 3], [0, 3, 1, 7, 11, 9], [2, 7, 9, 11, 3, 5], [4, 11, 7, 5, 9, 1]],
    (3, 3, 2): [[10, 4, 1, 6, 8, 3], [2, 6, 5, 8, 1, 10], [8, 0, 3, 10, 6, 5], [4, 9, 11, 1, 5, 7], [7, 2, 9, 5, 3, 11], [0, 11, 7, 3, 9, 1]],
    (3, 3, 4): [[2, 6, 8, 0, 10, 5], [6, 10, 0, 4, 3, 8], [10, 2, 4, 8, 1, 6], [9, 4, 7, 11, 5, 1], [0, 9, 2, 7, 11, 3], [4, 0, 11, 2, 7, 9]],
    (3, 3, 5): [[0, 10, 6, 8, 2, 5], [10, 4, 8, 2, 6, 1], [6, 8, 10, 0, 4, 3], [9, 2, 4, 11, 0, 7], [4, 0, 2, 7, 11, 9], [2, 7, 0, 4, 9, 11]],
    (3, 3, 3): [[8, 2, 6, 5, 10, 1], [6, 0, 10, 3, 5, 8], [4, 10, 8, 1, 6, 3], [0, 4, 2, 9, 7, 11], [2, 7, 0, 11, 3, 9], [11, 9, 4, 7, 1, 5]],
    (2, 1, 2): [[2, 0, 4, 6], [7, 2, 5, 3], [5, 7, 3, 1], [0, 5, 1, 7]],
    (2, 2, 1): [[2, 1, 4, 6], [0, 3, 6, 4], [7, 5, 1, 3], [5, 7, 3, 1]],
    (2, 2, 3): [[4, 0, 2, 6], [0, 2, 6, 4], [7, 5, 0, 1], [2, 7, 5, 3]],
    (2, 3, 2): [[6, 4, 3, 1], [4, 6, 1, 3], [2, 0, 6, 4], [0, 2, 7, 5]],
    (2, 2, 2): [[0, 4, 3, 6], [2, 6, 4, 1], [7, 2, 5, 3], [5, 0, 1, 7]],

}
m3_ok = True
for (mm, r, c), g in MODELS3.items():
    if (r * c) % mm != 0 or not check_sel_early(mm, harvey_grid(mm, r, c), g):
        m3_ok = False
need = set((mm, r, c) for mm in (2, 3) for r in range(1, 2 * mm) for c in range(1, 2 * mm) if (r * c) % mm == 0)
rec("WHEEL.certificates_for_all_m|rc_cases_m=2,3", m3_ok and set(MODELS3) == need,
    "%d certificates" % len(MODELS3))

# 4b. letter's closed form for H_{2m}(r,m), 1<=r<=m, m=2..10
def closed_rm(m, r):
    n = 2 * m
    a = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i < m and j < m:
                a[i][j] = 2 * ((i + j) % m)
            elif i < r and j >= m:
                a[i][j] = n + 2 * ((i + j - m) % m)
            elif i < m and j >= m:
                a[i][j] = n + 2 * ((i + j - m - 1) % m) + 1
            elif j < m:
                a[i][j] = n + 2 * ((i - m + j) % m) + 1
            else:
                a[i][j] = 2 * ((i - m + j - m) % m) + 1
    return a


cf_ok = True
ncf = 0
for m in range(2, 11):
    for r in range(1, m + 1):
        ncf += 1
        if not check_sel_early(m, harvey_grid(m, r, m), closed_rm(m, r)):
            cf_ok = False
rec("WHEEL.closed_form_H(r,m)_r<=m_m=2..10", cf_ok, "%d instances" % ncf)

# 4c. H_8(2,2) witness from the letter (spokes 0..7, rims 8..15)
W822 = [[0, 2, 5, 7, 12, 14, 8, 10], [4, 6, 8, 10, 1, 3, 12, 14], [2, 9, 11, 13, 3, 15, 5, 7],
        [6, 11, 1, 3, 9, 7, 13, 15], [9, 0, 3, 15, 13, 11, 1, 5], [11, 4, 13, 5, 15, 9, 7, 1],
        [13, 15, 9, 1, 7, 5, 3, 11], [15, 13, 7, 11, 5, 1, 9, 3]]
if MUT == 6:
    W822[0][0], W822[0][1] = W822[0][1], W822[0][0]
rec("WHEEL.H8(2,2)_witness", check_sel_early(4, harvey_grid(4, 2, 2), W822), "")

# 4d. m = 4: solution certificates (SAT models, verified here) for the divisible
#     cases (2,2),(2,6),(6,2),(6,6) with 4 !| r, 4 !| c, (4,4), and every (4,c):
#     the r = m half, which the letter's transposition argument does not cover
MODELS4 = {
    (2, 2): [[12, 8, 10, 7, 1, 5, 3, 14], [14, 10, 5, 8, 12, 1, 7, 3], [2, 0, 3, 11, 15, 9, 13, 5], [6, 15, 1, 13, 7, 3, 9, 11], [11, 13, 15, 1, 3, 7, 5, 9], [9, 6, 7, 3, 13, 15, 11, 1], [4, 2, 13, 9, 5, 11, 15, 7], [0, 4, 11, 5, 9, 13, 1, 15]],
    (2, 6): [[2, 10, 12, 4, 6, 0, 14, 8], [0, 2, 8, 14, 4, 6, 12, 10], [4, 13, 15, 0, 2, 9, 5, 11], [15, 6, 11, 9, 0, 13, 1, 3], [11, 0, 2, 13, 15, 4, 9, 5], [13, 15, 0, 6, 9, 11, 3, 1], [9, 4, 6, 2, 11, 15, 7, 13], [6, 9, 4, 11, 13, 2, 15, 7]],
    (6, 2): [[2, 6, 12, 8, 10, 5, 1, 14], [12, 10, 7, 5, 3, 1, 14, 8], [14, 0, 8, 10, 7, 12, 5, 3], [8, 14, 10, 1, 5, 3, 12, 7], [4, 8, 3, 7, 12, 14, 10, 1], [10, 12, 1, 3, 14, 7, 8, 5], [0, 2, 5, 13, 15, 9, 3, 11], [6, 4, 13, 11, 1, 15, 7, 9]],
    (6, 6): [[6, 10, 2, 14, 12, 0, 5, 8], [0, 8, 14, 10, 4, 6, 3, 12], [8, 2, 12, 4, 6, 14, 10, 1], [10, 4, 8, 0, 14, 2, 12, 7], [4, 0, 6, 8, 2, 12, 14, 10], [2, 6, 4, 12, 0, 10, 8, 14], [15, 13, 11, 2, 9, 4, 7, 5], [13, 15, 0, 6, 11, 9, 1, 3]],
    (4, 4): [[4, 2, 12, 14, 10, 1, 7, 8], [0, 8, 6, 10, 12, 14, 3, 5], [14, 0, 4, 6, 3, 10, 8, 12], [10, 12, 8, 2, 14, 7, 5, 1], [2, 4, 0, 13, 5, 15, 11, 9], [13, 6, 15, 9, 7, 11, 1, 3], [6, 11, 2, 0, 15, 3, 9, 13], [9, 15, 11, 4, 1, 5, 13, 7]],
    (4, 1): [[6, 1, 3, 5, 8, 14, 12, 10], [4, 7, 14, 1, 10, 12, 3, 8], [2, 8, 10, 14, 1, 5, 7, 12], [0, 14, 12, 7, 3, 8, 10, 5], [11, 3, 15, 9, 7, 1, 5, 13], [13, 11, 7, 3, 5, 9, 15, 1], [9, 5, 1, 15, 11, 3, 13, 7], [15, 9, 5, 11, 13, 7, 1, 3]],
    (4, 2): [[0, 6, 8, 5, 3, 12, 14, 10], [4, 12, 3, 1, 14, 8, 10, 7], [14, 2, 1, 7, 8, 10, 5, 12], [8, 10, 7, 14, 12, 1, 3, 5], [11, 15, 9, 3, 5, 7, 1, 13], [13, 0, 5, 15, 9, 3, 11, 1], [6, 4, 11, 9, 1, 13, 7, 15], [2, 9, 13, 11, 7, 5, 15, 3]],
    (4, 3): [[12, 0, 6, 5, 14, 10, 3, 8], [8, 6, 2, 1, 10, 14, 12, 5], [2, 14, 4, 8, 7, 1, 10, 12], [0, 4, 10, 14, 3, 12, 8, 7], [15, 11, 9, 3, 1, 5, 7, 13], [6, 9, 13, 7, 11, 15, 1, 3], [11, 13, 0, 9, 15, 3, 5, 1], [4, 2, 15, 11, 5, 7, 13, 9]],
    (4, 5): [[4, 12, 10, 6, 0, 8, 3, 14], [10, 2, 4, 8, 6, 12, 14, 1], [14, 6, 8, 0, 2, 5, 12, 10], [12, 4, 0, 2, 14, 7, 10, 8], [0, 9, 15, 11, 4, 13, 1, 5], [9, 0, 2, 15, 13, 3, 5, 11], [6, 11, 13, 4, 9, 1, 15, 7], [2, 15, 6, 13, 11, 9, 7, 3]],
    (4, 6): [[12, 10, 4, 14, 8, 0, 7, 3], [10, 8, 12, 2, 14, 6, 1, 5], [4, 2, 6, 12, 0, 10, 14, 8], [8, 0, 14, 4, 6, 2, 12, 10], [6, 13, 9, 0, 11, 4, 15, 1], [2, 4, 0, 9, 13, 15, 5, 11], [0, 15, 11, 6, 2, 9, 3, 13], [15, 6, 2, 11, 4, 13, 9, 7]],
    (4, 7): [[2, 4, 12, 14, 8, 6, 10, 1], [12, 2, 8, 4, 10, 14, 0, 7], [6, 12, 10, 0, 4, 8, 14, 3], [0, 8, 14, 2, 6, 10, 12, 5], [11, 0, 6, 9, 2, 13, 4, 15], [15, 6, 4, 11, 0, 2, 9, 13], [9, 15, 0, 6, 13, 4, 2, 11], [4, 11, 2, 13, 15, 0, 6, 9]],
}
if MUT == 8:
    MODELS4[(2, 6)][0][0], MODELS4[(2, 6)][0][1] = MODELS4[(2, 6)][0][1], MODELS4[(2, 6)][0][0]
m4_ok = len(MODELS4) == 11 and all(check_sel_early(4, harvey_grid(4, r, c), g) for (r, c), g in MODELS4.items())
rec("WHEEL.m=4_composite_and_r=m_cases_solvable", m4_ok, "certificates for %s" % sorted(MODELS4))
# 4e. revert cell (0,0) of H_{2m}(1,1) to OR+ES: letter's closed form, m = 2..11
def revert_grid(m):
    g = harvey_grid(m, 1, 1)
    n = 2 * m
    g[0][0] = sorted([n + 2 * k for k in range(m)] + [2 * k + 1 for k in range(m)])
    return g


def revert_sol(m):
    n = 2 * m
    a = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == 0:
                if j == 0:
                    a[i][j] = 1
                elif j < m:
                    a[i][j] = 2 * j + 1
                else:
                    a[i][j] = n + 2 * (j - m)
            elif i < m:
                if j == 0:
                    a[i][j] = (2 * i + 2) % n
                elif j < m:
                    a[i][j] = 2 * ((i + j) % m) + 1
                else:
                    a[i][j] = n + 2 * ((j - m + m - 1 + i) % m) + 1
            else:
                if j < m:
                    a[i][j] = n + 2 * ((i - m + j) % m) + 1
                else:
                    a[i][j] = 2 * ((i - m + j - m) % m) + 1
    return a


rv_ok = all(check_sel_early(m, revert_grid(m), revert_sol(m)) for m in range(2, 12))
rec("WHEEL.revert(0,0)_closed_form_m=2..11", rv_ok, "")

# ===========================================================================
# 5. Positive results
# ===========================================================================
# 5a. rank 2 (simple => U_{2,d}): every 2x2 array of 2-subsets of {0..7}
pairs = list(itertools.combinations(range(8), 2))
r2_ok = True
for c00 in pairs:
    for c01 in pairs:
        for c10 in pairs:
            for c11 in pairs:
                ok = False
                for x00 in c00:
                    for x01 in c01:
                        if x01 == x00:
                            continue
                        for x10 in c10:
                            if x10 == x00:
                                continue
                            for x11 in c11:
                                if x11 != x01 and x11 != x10:
                                    ok = True
                                    break
                            if ok:
                                break
                        if ok:
                            break
                    if ok:
                        break
                if not ok:
                    r2_ok = False
rec("RANK2.all_2x2_lists_on_8_labels", r2_ok, "%d arrays" % (len(pairs) ** 4))


# 5b. rank 3 with two distinct bases: every labelled rank-3 matroid on B1 u B2
def rank3_matroids(nn, b1, b2):
    tri = [mask(c) for c in itertools.combinations(range(nn), 3)]
    others = [t for t in tri if t not in (b1, b2)]
    out = []
    for bits in range(1 << len(others)):
        fam = [b1, b2] + [others[i] for i in range(len(others)) if bits >> i & 1]
        if exchange_ok(fam):
            out.append(fam)
    return out


r3_ok = True
r3_detail = []
for nn, b1, b2 in ((6, (0, 1, 2), (3, 4, 5)), (5, (0, 1, 2), (0, 3, 4)), (4, (0, 1, 2), (0, 1, 3))):
    ms = rank3_matroids(nn, mask(b1), mask(b2))
    if MUT == 7 and nn == 6:
        ms.append([mask(b1), mask(b2)])   # mutation: a non-matroid family
    nfail = 0
    for fam in ms:
        if not exchange_ok(fam):
            nfail += 1
            continue
        ind = indep_table(nn, fam)
        for g in range(512):
            grid = [[list(b1) if (g >> (3 * i + j)) & 1 == 0 else list(b2) for j in range(3)] for i in range(3)]
            cnt, _ = kahn_solve(grid, ind)
            if cnt == 0:
                nfail += 1
    if nfail:
        r3_ok = False
    r3_detail.append("|E|=%d matroids=%d fails=%d" % (nn, len(ms), nfail))
rec("RANK3.k=2_all_matroids_all_512_grids", r3_ok, "; ".join(r3_detail))

# 5c. M(K4) is not strongly base orderable for the two disjoint bases {0,1,2},{3,4,5}
K4_lines = [(0, 1, 3), (0, 2, 4), (1, 4, 5), (2, 3, 5)]
K4b = [mask(c) for c in itertools.combinations(range(6), 3) if c not in K4_lines]
K4set = set(K4b)
sbo = False
for p in itertools.permutations((3, 4, 5)):
    good = True
    for S in range(8):
        X = [p[k] if S >> k & 1 else k for k in range(3)]
        if mask(X) not in K4set:
            good = False
    if good:
        sbo = True
rec("RANK3.M(K4)_not_SBO_for_disjoint_pair", exchange_ok(K4b) and not sbo, "")

# 5d. independence number of J(6,3) = 4
trip = [mask(c) for c in itertools.combinations(range(6), 3)]
best = 0
for k in range(1, 7):
    for fam in itertools.combinations(trip, k):
        if all(popc(a & b) <= 1 for a, b in itertools.combinations(fam, 2)):
            best = k
            break
rec("J63.independence_number=4", best == 4, "independence number of J(6,3) = %d" % best)

# 5e. Adding v* = s1 + s3 to cell (0,0) of Harvey's n=4 array over Q (letter's 5.2)
def detQ(v):
    acc = 0
    for p, s in PERM4:
        t = s
        for r in range(4):
            t *= v[r][p[r]]
        acc += t
    return acc


S_ = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
R_ = [tuple(S_[(i + 1) % 4][k] - S_[i][k] for k in range(4)) for i in range(4)]
VEC = {"s1": S_[0], "s2": S_[1], "s3": S_[2], "s4": S_[3], "r1": R_[0], "r2": R_[1], "r3": R_[2], "r4": R_[3],
       "v*": (1, 0, 1, 0)}
M52 = [["v*", "s2", "r1", "r3"], ["r2", "s4", "s2", "r4"], ["r4", "r2", "s4", "s2"], ["s3", "r4", "r2", "s4"]]
B11 = {"s1", "s3", "r1", "r3", "v*"}
B1j = {"s2", "s4", "r1", "r3"}
Bi1 = {"s1", "s3", "r2", "r4"}
Bij = {"s2", "s4", "r2", "r4"}
cell = True
for i in range(4):
    for j in range(4):
        allowed = B11 if (i, j) == (0, 0) else (B1j if i == 0 else (Bi1 if j == 0 else Bij))
        if M52[i][j] not in allowed:
            cell = False
dets = [detQ([VEC[x] for x in M52[i]]) for i in range(4)] + [detQ([VEC[M52[k][j]] for k in range(4)]) for j in range(4)]
rec("LIST5.v*_cell(0,0)_restores", cell and all(d != 0 for d in dets), "dets=%s" % dets)

ok_all = all(RESULTS)
print("SUMMARY %d/%d %s" % (sum(1 for x in RESULTS if x), len(RESULTS), "PASS_ALL" if ok_all else "FAIL"))
sys.exit(0 if ok_all else 1)
