#!/usr/bin/env python3
"""Independent checker for the swap-difference claims on arXiv:2612.39215v1 (Conjecture 3.10).

Written from the definitions only, not from the bundled scripts:
  * Alexander polynomial of a closed 3-braid from the UNREDUCED Burau
    representation (Laurent polynomials, exact integers): Delta(t) is the
    2x2 principal minor of I - rho(beta) (last row/column deleted).
    Calibrated on trefoil, figure-eight, Borromean rings, 6_3, 3_1#3_1.
  * A swap (paper, Figure 11) of two adjacent sequences of crossings along the
    middle Seifert circle is the transposition of two cyclically adjacent
    syllables sigma_1^{-a} , sigma_2^{b} in the braid word.
  * |Delta| = absolute values of coefficients; the script checks that the
    signs really alternate (Crowell-Murasugi) before taking absolute values.
  * Trapezoidal = strictly increasing, plateau, strictly decreasing (Fox (1)).
Run:  python3 -I independent_check.py
"""
import itertools, random, sys

# ---------- Laurent polynomials as dict exp -> int ----------
def norm(p):
    return {e: c for e, c in p.items() if c}
def add(p, q, s=1):
    r = dict(p)
    for e, c in q.items():
        r[e] = r.get(e, 0) + s * c
    return norm(r)
def mul(p, q):
    r = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            r[e1 + e2] = r.get(e1 + e2, 0) + c1 * c2
    return norm(r)
def const(c):
    return {0: c} if c else {}
T = {1: 1}
def divexact(p, d):
    """exact long division of Laurent polys; raises if not divisible."""
    p = dict(p); q = {}
    dmax = max(d); dmin = min(d); lc = d[dmax]
    while p:
        pm = max(p)
        e = pm - dmax
        if e + dmin < min(p):
            raise ValueError("not divisible")
        c, r = divmod(p[pm], lc)
        if r:
            raise ValueError("not divisible")
        q[e] = c
        p = add(p, mul({e: c}, d), -1)
    return q
def to_list(p):
    """strip powers of t, return coefficient list low->high."""
    if not p:
        return []
    lo, hi = min(p), max(p)
    return [p.get(e, 0) for e in range(lo, hi + 1)]

# ---------- unreduced Burau on 3 strands ----------
def eye():
    return [[const(1 if i == j else 0) for j in range(3)] for i in range(3)]
def mmul(A, B):
    return [[add(add(mul(A[i][0], B[0][j]), mul(A[i][1], B[1][j])), mul(A[i][2], B[2][j]))
             for j in range(3)] for i in range(3)]
def gen(i, sign):
    M = eye()
    k = i - 1
    if sign > 0:
        blk = [[add(const(1), T, -1), T], [const(1), {}]]
    else:
        tinv = {-1: 1}
        blk = [[{}, const(1)], [tinv, add(const(1), tinv, -1)]]
    for a in range(2):
        for b in range(2):
            M[k + a][k + b] = blk[a][b]
    return M
G = {(1, 1): gen(1, 1), (1, -1): gen(1, -1), (2, 1): gen(2, 1), (2, -1): gen(2, -1)}
PHI3 = {0: 1, 1: 1, 2: 1}

def alex_word(word):
    """word = list of (generator, sign). returns Alexander polynomial dict (up to +-t^k)."""
    M = eye()
    for g in word:
        M = mmul(M, G[g])
    I = eye()
    A = [[add(I[i][j], M[i][j], -1) for j in range(3)] for i in range(3)]
    minor = add(mul(A[0][0], A[1][1]), mul(A[0][1], A[1][0]), -1)
    return minor   # principal (n-1)-minor of I - unreduced Burau = Delta (calibrated below)

def abs_alex(word):
    L = to_list(alex_word(word))
    if not L:
        return L
    s = [1 if c > 0 else -1 for c in L]
    # Crowell-Murasugi: nonzero, strictly alternating signs
    for i, c in enumerate(L):
        if c == 0 or s[i] != s[0] * (-1) ** i:
            raise AssertionError("signs do not alternate: %s" % L)
    return [abs(c) for c in L]

def syllables_to_word(syl):
    """syl = list of (gen, exponent) cyclic syllables."""
    w = []
    for g, e in syl:
        w += [(g, 1 if e > 0 else -1)] * abs(e)
    return w

def alt_braid(a, b):
    """sigma1^{-a1} sigma2^{b1} ... as syllable list."""
    syl = []
    for x, y in zip(a, b):
        syl += [(1, -x), (2, y)]
    return syl

def swap(syl, j):
    """transpose cyclically adjacent syllables j, j+1, then merge equal neighbours."""
    s = list(syl); n = len(s)
    k = (j + 1) % n
    s[j], s[k] = s[k], s[j]
    # merge cyclically
    changed = True
    while changed and len(s) > 1:
        changed = False
        for i in range(len(s)):
            i2 = (i + 1) % len(s)
            if s[i][0] == s[i2][0] and i != i2:
                g = s[i][0]; e = s[i][1] + s[i2][1]
                if i2 > i:
                    s = s[:i] + [(g, e)] + s[i2 + 1:]
                else:  # wrap
                    s = [(g, e)] + s[1:i]
                changed = True
                break
    return s

def is_trap(L):
    n = len(L)
    if n == 0 or any(c <= 0 for c in L):
        return False
    i = 0
    while i + 1 < n and L[i + 1] > L[i]:
        i += 1
    j = i
    while j + 1 < n and L[j + 1] == L[j]:
        j += 1
    while j + 1 < n and L[j + 1] < L[j]:
        j += 1
    return j == n - 1 and L == L[::-1]

def plateau(L):
    m = max(L)
    return sum(1 for c in L if c == m)

def diff(LA, LB):
    assert len(LA) == len(LB), (LA, LB)
    d = [x - y for x, y in zip(LA, LB)]
    return d

def strip0(d):
    i, j = 0, len(d)
    while i < j and d[i] == 0: i += 1
    while j > i and d[j - 1] == 0: j -= 1
    return d[i:j], i, len(d) - j

OUT = []
def report(k, v):
    OUT.append("%s=%s" % (k, v)); print("%s=%s" % (k, v), flush=True)

# ---------- calibration ----------
cal = {
    "trefoil_s1^3(3strand,+s2)": (syllables_to_word([(1, 3), (2, 1)]), [1, 1, 1]),
    "fig8": (syllables_to_word(alt_braid([1, 1], [1, 1])), [1, 3, 1]),
    "borromean": (syllables_to_word(alt_braid([1, 1, 1], [1, 1, 1])), [1, 4, 6, 4, 1]),
    "6_3(paper L')": (syllables_to_word(alt_braid([2, 1], [2, 1])), [1, 3, 5, 3, 1]),
    "3_1#mirror3_1": (syllables_to_word(alt_braid([3], [3])), [1, 2, 3, 2, 1]),
}
okc = 0
for k, (w, exp) in cal.items():
    got = abs_alex(w)
    print("CAL", k, got, "expected", exp, flush=True)
    okc += got == exp
report("CALIBRATION_OK", "%d/%d" % (okc, len(cal)))

# ---------- Theorem 1: (s1^-1 s2)^l ----------
def P(n):
    Pm2, Pm1 = [1], [1, 1, 1]
    if n == 0: return [1]
    if n == 1: return [1, 1, 1]
    for _ in range(2, n + 1):
        a = [0] * (len(Pm1) + 2)
        for i, c in enumerate(Pm1):
            for j in range(3): a[i + j] += c
        for i, c in enumerate(Pm2): a[i + 2] -= c
        Pm2, Pm1 = Pm1, a
    return Pm1
bad1 = []; plat = {}
LMAX1 = 30
for l in range(2, LMAX1 + 1):
    syl = alt_braid([1] * l, [1] * l)
    LA = abs_alex(syllables_to_word(syl))
    diffs = set()
    for j in range(2 * l):
        LB = abs_alex(syllables_to_word(swap(syl, j)))
        d = diff(LA, LB)
        core, lz, rz = strip0(d)
        diffs.add(tuple(d))
        if not (lz == 1 and rz == 1 and is_trap(core) and core == P(l - 2)):
            bad1.append((l, j, d))
    if len(diffs) != 1: bad1.append((l, "swaps differ"))
    plat[l] = plateau(P(l - 2))
report("THM1_ALL_SWAPS_EQUAL_uP_TRAP_l2..%d" % LMAX1, "OK" if not bad1 else bad1[:3])
report("THM1_PLATEAU(l:len)", {l: plat[l] for l in range(2, 9)})
report("THM1_STRICT_UNIMODAL_l5..400", all(plateau(P(n)) == 1 and is_trap(P(n)) for n in range(3, 399)))
# log-concavity of P_n, n<=150
def lc(L): return all(L[i] * L[i] >= L[i - 1] * L[i + 1] for i in range(1, len(L) - 1))
report("THM1_LOGCONCAVE_n0..150", all(lc(P(n)) for n in range(0, 151)))
# Chebyshev identity: P_n(u) = u^n U_n((u+1+u^-1)/2) -> U_n(x) recurrence with 2x=u+1+u^-1
def cheb_check(n):
    # U_0=1, U_1=2x; U_k = 2x U_{k-1} - U_{k-2}; work with u^k U_k as polys
    A, B = [1], [1, 1, 1]   # u^0 U_0, u^1 U_1 = u*(u+1+1/u)
    for k in range(2, n + 1):
        C = [0] * (len(B) + 2)
        for i, c in enumerate(B):
            for j in range(3): C[i + j] += c
        for i, c in enumerate(A): C[i + 2] -= c
        A, B = B, C
    return (A if n == 0 else B) if n <= 1 else B
report("THM1_CHEBYSHEV_n0..40", all(cheb_check(n) == P(n) for n in range(0, 41)))
from math import comb
def binom_form(n):
    out = []
    for k in range(0, 2 * n + 1):
        s = 0
        for m in range(0, n + 1):
            if (k - m) % 2 or k < m: continue
            h = (k - m) // 2
            if h > n - m: continue
            s += comb((k + m) // 2, m) * comb(n - h, m)
        out.append(s)
    return out
report("THM1_BINOMIAL_n0..40", all(binom_form(n) == P(n) for n in range(0, 41)))

# ---------- Theorem 2: length-3 alternating 3-braids, every swap ----------
def qint(m): return [1] * m if m > 0 else []
def pmul(a, b):
    if not a or not b: return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r
def padd(*ps):
    n = max(len(p) for p in ps); r = [0] * n
    for p in ps:
        for i, c in enumerate(p): r[i] += c
    while r and r[-1] == 0: r.pop()
    return r
def pneg(p): return [-c for c in p]
def shift(p, k): return [0] * k + p if p else []
def Q3(a, b, c, d):
    t1 = pmul(pmul(qint(a), qint(b)), padd(shift([1], c + d), shift(pmul(qint(c), qint(d)), 1)))
    return padd(t1, pmul(qint(a), qint(d)), pmul(qint(c), qint(b)), pneg(pmul(qint(c), qint(d))))

def check_alt_braid(a, b, want_formula=False):
    syl = alt_braid(a, b); l = len(a)
    LA = abs_alex(syllables_to_word(syl))
    res = []
    for j in range(2 * l):
        LB = abs_alex(syllables_to_word(swap(syl, j)))
        d = diff(LA, LB)
        core, lz, rz = strip0(d)
        ok = lz == 1 and rz == 1 and is_trap(core)
        fok = None
        if want_formula and l == 3:
            i = j // 2
            if j % 2 == 1:   # syllables (2,b_i),(1,a_{i+1}) swapped: (r,s)=(b_i,a_{i+1})
                r, s = b[i], a[(i + 1) % 3]
                A_, B_, C_, D_ = a[i], b[(i + 1) % 3], a[(i + 2) % 3], b[(i + 2) % 3]
            else:            # syllables (1,a_i),(2,b_i): (r,s)=(a_i,b_i)
                r, s = a[i], b[i]
                A_, B_, C_, D_ = b[(i + 2) % 3], a[(i + 1) % 3], b[(i + 1) % 3], a[(i + 2) % 3]
            f = pmul(pmul(qint(r), qint(s)), Q3(A_, B_, C_, D_))
            fok = (core == f)
        res.append((ok, fok, d))
    return res

R = 4
n_ok = n_tot = n_f = 0; badex = []
for a in itertools.product(range(1, R + 1), repeat=3):
    for b in itertools.product(range(1, R + 1), repeat=3):
        for ok, fok, d in check_alt_braid(list(a), list(b), True):
            n_tot += 1; n_ok += ok; n_f += bool(fok)
            if not ok or not fok: badex.append((a, b, d))
report("THM2_LEN3_EVERY_SWAP_TRAP_EXACTSPAN_params1..%d" % R, "%d/%d" % (n_ok, n_tot))
report("THM2_LEN3_FORMULA_u[r][s]Q3", "%d/%d" % (n_f, n_tot))
if badex: report("THM2_FIRST_BAD", badex[:3])

# commutator identity on 2x2 matrices X=[[1,1],[0,u]], Y=[[1,0],[u,u]] (paper normalisation of the package)
def m2(A, B):
    return [[padd(pmul(A[i][0], B[0][j]), pmul(A[i][1], B[1][j])) for j in range(2)] for i in range(2)]
def m2pow(M, k):
    R_ = [[[1], []], [[], [1]]]
    for _ in range(k): R_ = m2(R_, M)
    return R_
X = [[[1], [1]], [[], [0, 1]]]; Y = [[[1], []], [[0, 1], [0, 1]]]
K = [[padd(m2(Y, X)[i][j], pneg(m2(X, Y)[i][j])) for j in range(2)] for i in range(2)]
okc = True
for bb in range(1, 13):
    for cc in range(1, 13):
        L_ = m2(m2pow(Y, bb), m2pow(X, cc)); R_ = m2(m2pow(X, cc), m2pow(Y, bb))
        for i in range(2):
            for j in range(2):
                if padd(L_[i][j], pneg(R_[i][j])) != pmul(pmul(qint(bb), qint(cc)), K[i][j]):
                    okc = False
report("THM2_COMMUTATOR_b,c<=12", okc)

# 4-term decomposition
def B_(a, b, m): return padd(pmul(pmul(qint(a), qint(b)), qint(m + 1)), pneg(shift(pmul(pmul(qint(a - 1), qint(b - 1)), qint(m - 1)), 2)))
ok4 = all(Q3(a, b, c, d) == padd(B_(a, b, c + d), shift(pmul(pmul(qint(a - 1), qint(d - 1)), qint(b + c - 1)), 2),
                                  shift(pmul(pmul(qint(b - 1), qint(c - 1)), qint(a + d - 1)), 2),
                                  shift(pmul(pmul(pmul(qint(a - 1), qint(b - 1)), qint(c - 1)), qint(d - 1)), 3))
          for a, b, c, d in itertools.product(range(1, 9), repeat=4))
report("THM2_FOUR_TERM_a..d<=8", ok4)

# ---------- beyond the package: lengths 4 and 5, every swap ----------
random.seed(20261226)
for l, R2, nsamp in ((4, 3, None), (5, 3, 600), (6, 4, 200)):
    tot = ok = 0; bads = []
    if nsamp is None:
        it = ((list(a[:l]), list(a[l:])) for a in itertools.product(range(1, R2 + 1), repeat=2 * l))
    else:
        it = (([random.randint(1, R2) for _ in range(l)], [random.randint(1, R2) for _ in range(l)]) for _ in range(nsamp))
    for a, b in it:
        for o, _, d in check_alt_braid(a, b):
            tot += 1; ok += o
            if not o: bads.append((a, b, d))
    report("LEN%d_EVERY_SWAP_TRAP_EXACTSPAN" % l, "%d/%d" % (ok, tot) + ("" if not bads else " first bad %s" % (bads[0],)))

# ---------- Theorem 3: pretzel Seifert model (package model, my own determinant) ----------
from fractions import Fraction
def V(p1, p2, p3):
    return [[Fraction(p1 + p2, 2), Fraction(-(p2 + 1), 2)], [Fraction(-(p2 - 1), 2), Fraction(p2 + p3, 2)]]
def det_poly(M):
    """determinant of matrix of polys (lists) by Laplace expansion"""
    n = len(M)
    if n == 1: return M[0][0]
    tot = []
    for c in range(n):
        sub = [row[:c] + row[c + 1:] for row in M[1:]]
        term = pmul(M[0][c], det_poly(sub))
        tot = padd(tot, term if c % 2 == 0 else pneg(term)) if term else tot
    return tot
def seifert_abs(Vm):
    n = len(Vm)
    M = [[[x for x in padd([Vm[j][i]], [0, Vm[i][j]])] for j in range(n)] for i in range(n)]  # V^T + t V
    d = det_poly(M)
    while d and d[0] == 0: d = d[1:]
    s = 1 if d[-1] > 0 else -1
    if any(c * s <= 0 for c in d): raise AssertionError("mixed signs %s" % d)
    return [int(c * s) for c in d]
def sum_matrix(p, q, A):
    V1 = V(*p); W = V(*q)
    V2 = [[-W[0][0], -W[1][0]], [-W[0][1], -W[1][1]]]  # -V(q)^T
    Z = Fraction(0)
    return [[V1[0][0], V1[0][1], Z, Z], [V1[1][0], V1[1][1], Z, Z],
            [Fraction(A[0][0]), Fraction(A[0][1]), V2[0][0], V2[0][1]],
            [Fraction(A[1][0]), Fraction(A[1][1]), V2[1][0], V2[1][1]]]
A3 = [[1, -1], [0, 1]]
# six rank-one swap matrices q p^T, p,q in {e1,e2,e1-e2} pattern (from the package's list; geometry not re-derived)
SW = [[[0, -1], [0, 1]], [[0, 0], [0, 1]], [[0, 0], [1, 0]], [[1, 0], [0, 0]], [[1, -1], [0, 0]], [[1, -1], [-1, 1]]]
report("CAL_TREFOIL_V(1,1,1)", seifert_abs(V(1, 1, 1)))
report("CAL_5_2_V(1,1,3)", seifert_abs(V(1, 1, 3)))
report("BORROMEAN_MODEL", seifert_abs(sum_matrix((1, 1, 1), (1, 1, 1), A3)))
LA = seifert_abs(sum_matrix((1, 1, 3), (3, 1, 1), A3))
report("L10a140_MODEL(paper:4,16,24,16,4)", LA)
report("L10a140_SWAPS", [seifert_abs(sum_matrix((1, 1, 3), (3, 1, 1), s)) for s in SW])
# N_k closed form vs model over odd {1..9}^6
def Nk(p, q):
    p1, p2, p3 = p; q1, q2, q3 = q
    return [p3 * (q2 + q3) + p2 * (q2 - q3), p3 * (q2 + q3) + p1 * (q3 - q2),
            p1 * (q1 + q3) + p3 * (q3 - q1), p1 * (q1 + q3) + p2 * (q1 - q3),
            p2 * (q1 + q2) + p1 * (q1 - q2), p2 * (q1 + q2) + p3 * (q2 - q1)]
odds = (1, 3, 5, 7, 9)
tot = ok_set = ge3 = mod4 = trap_iff = 0
for p in itertools.product(odds, repeat=3):
    for q in itertools.product(odds, repeat=3):
        LA = seifert_abs(sum_matrix(p, q, A3))
        ds = []
        for s in SW:
            LB = seifert_abs(sum_matrix(p, q, s))
            ds.append(tuple(diff(LA, LB)))
        tot += 1
        # model diffs as multiset vs formula multiset (labelling of swaps is the package's)
        form = sorted((0, (N + 2) // 4, N // 2, (N + 2) // 4, 0) for N in Nk(p, q))
        ok_set += sorted(ds) == form
        mod4 += all(N % 4 == 2 for N in Nk(p, q))
        good = [d for d in ds if strip0(list(d))[1:] == (1, 1) and is_trap(strip0(list(d))[0])]
        ge3 += len(good) >= 3
        idx_ok = all(d == (0, (N + 2) // 4, N // 2, (N + 2) // 4, 0) for d, N in zip(ds, Nk(p, q)))
        trap_iff += all((strip0(list(d))[1:] == (1, 1) and is_trap(strip0(list(d))[0])) == (N >= 2)
                        for d, N in zip(ds, Nk(p, q))) and idx_ok
report("THM3_MODEL_DIFFS_MATCH_Nk_FORMULA(odd<=9)", "%d/%d" % (ok_set, tot))
report("THM3_Nk_EQUIV_2_MOD_4", "%d/%d" % (mod4, tot))
report("THM3_AT_LEAST_3_GOOD", "%d/%d" % (ge3, tot))
report("THM3_INDEXWISE_FORMULA_AND_TRAP_IFF_N>=2", "%d/%d" % (trap_iff, tot))

# ---------- Prop 5.1 algebra with random acute S1,S2 ----------
import math
def inv2(M):
    a, b, c, d = M[0][0], M[0][1], M[1][0], M[1][1]; D = a * d - b * c
    return [[d / D, -b / D], [-c / D, a / D]]
def mm(A, B): return [[sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def tr_(A): return A[0][0] + A[1][1]
def tp(A): return [[A[j][i] for j in range(2)] for i in range(2)]
okp = okpair = 0; NT = 3000; neg_all = 0
for _ in range(NT):
    def rand_acute():
        # inverse block of a random grounded Laplacian of a theta-type network (3 conductances)
        g = [Fraction(random.randint(1, 30), random.randint(1, 30)) for _ in range(3)]
        Lp = [[g[0] + g[1], -g[1]], [-g[1], g[1] + g[2]]]
        return inv2(Lp)
    S1, S2 = rand_acute(), rand_acute()
    base = tr_(mm(mm(mm(A3, S1), tp(A3)), S2))
    Q = [base - tr_(mm(mm(mm(s, S1), tp(s)), S2)) for s in SW]
    x1, x2, x3 = S1[0][0], S1[1][1], S1[0][0] + S1[1][1] - 2 * S1[0][1]
    y1, y2, y3 = S2[0][0], S2[1][1], S2[0][0] + S2[1][1] - 2 * S2[0][1]
    a1, a2, a3 = (x1 + x3 - x2) / 2, (x1 + x2 - x3) / 2, (x2 + x3 - x1) / 2
    b1, b2, b3 = (y1 + y3 - y2) / 2, (y1 + y2 - y3) / 2, (y2 + y3 - y1) / 2
    formula = [a1 * (b1 + b2) + a2 * (b2 - b1), a1 * (b1 + b2) + a3 * (b1 - b2),
               a3 * (b1 + b3) + a1 * (b1 - b3), a3 * (b1 + b3) + a2 * (b3 - b1),
               a2 * (b2 + b3) + a3 * (b3 - b2), a2 * (b2 + b3) + a1 * (b2 - b3)]
    okp += sorted(Q) == sorted(formula)
    dS = (S1[0][0] * S1[1][1] - S1[0][1] ** 2) * (S2[0][0] * S2[1][1] - S2[0][1] ** 2)
    okpair += sum(1 for qv in Q if qv + dS > 0) >= 3
report("PROP51_Qk_FORMULA_MULTISET(random acute)", "%d/%d" % (okp, NT))
report("PROP51_>=3_POSITIVE_EXCESS(random acute)", "%d/%d" % (okpair, NT))

print("\n".join(OUT))
