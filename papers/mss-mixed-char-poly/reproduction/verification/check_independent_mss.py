#!/usr/bin/env python3
"""Independent exact checker: finite counterexamples to the Marcus-Spielman-Srivastava
mixed characteristic polynomial conjecture (Ann. of Math. 182 (2015), Sec. 7.2;
stated as Conjecture 1 in Xu-Xu, arXiv:2612.40299v1), and the d = 2 identity/bound.

Exact rational arithmetic only (fractions.Fraction). No floats.
Method per case (d, eps, j, x0):
  * build the families P_{d,eps} and Q^{(j)}_{d,eps} as explicit block-scalar PSD
    families; check sum = I_d, every matrix >= 0, every trace <= eps;
  * mu of a block-scalar family = product over blocks of prod_i (1 - c_i D) x^{size};
    for d <= 17 this is cross-checked against the matching-polynomial expansion of
    the defining formula prod_i (1 - d/dz_i) det(xI + sum z_i A_i)|_{z=0} for
    diagonal matrices;
  * "lambda_max(f) < x0": every Taylor coefficient of f(x0 + y) is > 0 (Descartes);
  * "lambda_max(f) > x0": f(x0) < 0 with positive leading coefficient (IVT);
  * for d <= 17 also an exact Sturm count of roots above x0.
d = 2: mu computed from the definition by multivariate expansion over Gaussian
rationals for deterministic pseudo-random non-commuting Hermitian PSD families.
No arguments: runs everything (rc 0 iff all pass, and every built-in mutation is caught).
Optional single argument M1..M7: runs only that mutation; rc 1 means it was caught.
"""
from fractions import Fraction as Fr
import sys
import math

# ---------------- univariate polynomials (low -> high, Fractions) ----------------

def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p


def pder(p):
    return [k * p[k] for k in range(1, len(p))]


def op1(p, c):
    """(1 - c d/dx) p"""
    q = pder(p)
    return [p[k] - c * (q[k] if k < len(q) else 0) for k in range(len(p))]


def pmul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for k, y in enumerate(b):
                out[i + k] += x * y
    return out


def peval(p, x):
    acc = Fr(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def taylor_coeffs(p, x0):
    c = trim(p)
    out = []
    while c:
        acc = Fr(0)
        vals = []
        for a in reversed(c):
            acc = acc * x0 + a
            vals.append(acc)
        out.append(vals[-1])
        c = list(reversed(vals[:-1]))
    return out


def below(p, x0):
    """True iff certified: every real root of p is < x0 (all Taylor coeffs at x0 > 0)."""
    tc = taylor_coeffs(p, x0)
    return len(tc) >= 2 and all(v > 0 for v in tc)


def above(p, x0):
    """True iff certified: p has a real root > x0 (p(x0) < 0, leading coeff > 0)."""
    p = trim(p)
    return len(p) >= 2 and p[-1] > 0 and peval(p, x0) < 0


def strip_x(p):
    p = trim(p)
    k = 0
    while k < len(p) and p[k] == 0:
        k += 1
    return p[k:]


def prem(a, b):
    a = trim(a)
    b = trim(b)
    db = len(b) - 1
    while a and len(a) - 1 >= db:
        coef = a[-1] / b[-1]
        sh = len(a) - 1 - db
        for i in range(len(b)):
            a[sh + i] -= coef * b[i]
        a = trim(a)
    return a


def sign_changes(vals):
    s = [v for v in vals if v != 0]
    return sum(1 for i in range(1, len(s)) if (s[i] > 0) != (s[i - 1] > 0))


def sturm_roots_above(p, x0):
    p = trim(p)
    seq = [p, trim(pder(p))]
    while len(seq[-1]) > 1:
        r = prem(seq[-2], seq[-1])
        if not r:
            break
        seq.append([-c for c in r])
    v0 = sign_changes([peval(s, x0) for s in seq])
    vinf = sign_changes([s[-1] for s in seq])
    return v0 - vinf

# ---------------- families ----------------

def P_family(d, eps):
    """Scalar family of MSS / Xu-Xu (2): floor(d/eps) copies of (eps/d) I, plus remainder."""
    N = math.floor(Fr(d) / eps)
    rem = 1 - N * eps / d
    fam = [("B", eps / d) for _ in range(N)]
    if rem != 0:
        fam.append(("B", rem))
    return {"B": d}, fam


def Q_family(d, eps, j, upper_eps=None):
    """P_{d-j,eps} on the first d-j coordinates; each of the last j coordinates
    E_mm alone (eps >= 1) or split into floor(1/eps) copies of eps E_mm + remainder."""
    ue = eps if upper_eps is None else upper_eps
    _, up = P_family(d - j, ue)
    blocks = {"B": d - j}
    fam = list(up)
    for m in range(j):
        key = "T%d" % m
        blocks[key] = 1
        if eps >= 1:
            fam.append((key, Fr(1)))
        else:
            k = math.floor(1 / eps)
            fam += [(key, eps) for _ in range(k)]
            if 1 - k * eps != 0:
                fam.append((key, 1 - k * eps))
    return blocks, fam


def valid(blocks, fam, eps, d):
    if sum(blocks.values()) != d:
        return False
    for key, c in fam:
        if c < 0 or c * blocks[key] > eps:
            return False
    for key in blocks:
        if sum(c for k2, c in fam if k2 == key) != 1:
            return False
    return True


def mu_block(blocks, fam):
    p = [Fr(1)]
    for key, size in blocks.items():
        q = [Fr(0)] * size + [Fr(1)]
        for k2, c in fam:
            if k2 == key:
                q = op1(q, c)
        p = pmul(p, q)
    return p


def diag_vectors(blocks, fam, d):
    start = {}
    pos = 0
    for key, size in blocks.items():
        start[key] = (pos, size)
        pos += size
    vecs = []
    for key, c in fam:
        v = [Fr(0)] * d
        a, size = start[key]
        for t in range(a, a + size):
            v[t] = c
        vecs.append(v)
    return vecs


def mu_matching(vecs, d):
    """Defining formula for diagonal matrices: sum over partial injections
    (matrix i -> coordinate) of (-1)^{#matched} x^{#unmatched} prod a_{i,coord}."""
    L = len(vecs)
    dp = {0: [Fr(1)]}
    for k in range(d):
        nd = {}

        def add(mask, poly):
            cur = nd.get(mask)
            if cur is None:
                nd[mask] = list(poly)
            else:
                if len(cur) < len(poly):
                    cur += [Fr(0)] * (len(poly) - len(cur))
                for i, c in enumerate(poly):
                    cur[i] += c
        for mask, poly in dp.items():
            add(mask, [Fr(0)] + poly)
            for i in range(L):
                a = vecs[i][k]
                if a != 0 and not (mask >> i) & 1:
                    add(mask | (1 << i), [-a * c for c in poly])
        dp = nd
    tot = [Fr(0)] * (d + 1)
    for poly in dp.values():
        for i, c in enumerate(poly):
            tot[i] += c
    return trim(tot)

# ---------------- counterexample cases ----------------
# (label, d, eps for P, eps for Q (trace bound of the Q family), eps claimed, j, x0, direction)
# direction "fwd": lambda_max(P) < x0 < lambda_max(Q)   (counterexample)
# direction "rev": lambda_max(Q) < x0 < lambda_max(P)   (no counterexample from Q)

CASES = [
    ("d15_eps7/2", 15, Fr(7, 2), Fr(7, 2), Fr(7, 2), 1, Fr(5873, 1000), "fwd"),
    ("d16_eps3", 16, Fr(3), Fr(3), Fr(3), 1, Fr(547, 100), "fwd"),
    ("d17_eps2", 17, Fr(2), Fr(2), Fr(2), 1, Fr(559, 125), "fwd"),
    ("d16_eps5", 16, Fr(5), Fr(5), Fr(5), 1, Fr(7338, 1000), "fwd"),
    ("d17_eps4", 17, Fr(4), Fr(4), Fr(4), 1, Fr(6521, 1000), "fwd"),
    ("d21_eps5/3", 21, Fr(5, 3), Fr(5, 3), Fr(5, 3), 1, Fr(169, 40), "fwd"),
    ("d25_eps3/2", 25, Fr(3, 2), Fr(3, 2), Fr(3, 2), 1, Fr(1027, 250), "fwd"),
    ("d59_eps2/3_reverse", 59, Fr(2, 3), Fr(2, 3), Fr(2, 3), 1, Fr(304467, 100000), "rev"),
    ("d61_eps2/3", 61, Fr(2, 3), Fr(2, 3), Fr(2, 3), 1, Fr(61, 20), "fwd"),
    ("d66_eps5/7", 66, Fr(5, 7), Fr(5, 7), Fr(5, 7), 1, Fr(78849, 25000), "fwd"),
    ("d70_eps3/4", 70, Fr(3, 4), Fr(3, 4), Fr(3, 4), 1, Fr(323121, 100000), "fwd"),
    ("d73_eps3/5", 73, Fr(3, 5), Fr(3, 5), Fr(3, 5), 1, Fr(294407, 100000), "fwd"),
    ("d89_eps4/5", 89, Fr(4, 5), Fr(4, 5), Fr(4, 5), 1, Fr(3362333, 1000000), "fwd"),
]

# irrational eps in (lo, hi): Q built at lo (so Q is in A(d, eps)), P evaluated at hi;
# lambda_max(P_{d,eps}) < lambda_max(P_{d,hi}) needs the hand monotonicity lemma
# (Theorem 3 of the note) on an interval where floor(d/eps) is constant.
IRR = [
    ("d71_eps1/sqrt2", 71, Fr(707106, 10 ** 6), Fr(707107, 10 ** 6), Fr(315146, 100000), "isqrt2inv"),
    ("d42_epssqrt2", 42, Fr(1414213, 10 ** 6), Fr(1414214, 10 ** 6), Fr(42107, 10000), "sqrt2"),
    ("d100_epspi/4", 100, Fr(785398, 10 ** 6), Fr(785399, 10 ** 6), Fr(33503, 10000), "pi4"),
    ("d20_epse", 20, Fr(2718281, 10 ** 6), Fr(2718282, 10 ** 6), Fr(541, 100), "e"),
]


def bracket_ok(kind, lo, hi):
    if kind == "sqrt2":
        return lo * lo < 2 < hi * hi
    if kind == "isqrt2inv":
        return 2 * lo * lo < 1 < 2 * hi * hi
    if kind == "e":
        s = Fr(0)
        f = 1
        for k in range(0, 21):
            if k > 0:
                f *= k
            s += Fr(1, f)
        upper = s + Fr(2, math.factorial(21))
        return lo < s and upper < hi

    def atan_bounds(m, K):
        terms = [Fr((-1) ** k, (2 * k + 1) * m ** (2 * k + 1)) for k in range(K + 1)]
        a = sum(terms[:K])
        b = sum(terms)
        return (min(a, b), max(a, b))
    if kind == "pi4":
        a5 = atan_bounds(5, 30)
        a239 = atan_bounds(239, 10)
        return lo < 4 * a5[0] - a239[1] and 4 * a5[1] - a239[0] < hi
    return False


def check_case(d, epsP, epsQ, epsC, j, x0, direction, small, mutation=None):
    bP, fP = P_family(d, epsP)
    if mutation == "drop_remainder":
        fP = [t for t in fP if t[1] == epsP / d]
    if mutation == "Q_upper_eps4":
        bQ, fQ = Q_family(d, epsQ, j, upper_eps=Fr(4))
    elif mutation == "Q_is_P":
        bQ, fQ = bP, list(fP)
    else:
        bQ, fQ = Q_family(d, epsQ, j)
    okfam = valid(bP, fP, epsP, d) and valid(bQ, fQ, epsC, d)
    muP = mu_block(bP, fP)
    muQ = mu_block(bQ, fQ)
    if direction == "fwd":
        okroot = below(muP, x0) and above(muQ, x0)
    else:
        okroot = below(muQ, x0) and above(muP, x0)
    extra = ""
    ok_small = True
    if small:
        mP2 = mu_matching(diag_vectors(bP, fP, d), d)
        mQ2 = mu_matching(diag_vectors(bQ, fQ, d), d)
        same = (mP2 == trim(muP)) and (mQ2 == trim(muQ))
        sP = strip_x(muP)
        sQ = strip_x(muQ)
        cP = sturm_roots_above(sP, x0) if peval(sP, x0) != 0 else -1
        cQ = sturm_roots_above(sQ, x0) if peval(sQ, x0) != 0 else -1
        if direction == "fwd":
            st = (cP == 0 and cQ >= 1)
        else:
            st = (cQ == 0 and cP >= 1)
        ok_small = same and st
        extra = " matching_def=%s sturm_above(P,Q)=(%d,%d) deg_stripped(P,Q)=(%d,%d)" % (
            same, cP, cQ, len(sP) - 1, len(strip_x(mu_block(*P_family(d - j, epsQ)))) - 1)
    return okfam and okroot and ok_small, "family_ok=%s roots_ok=%s%s" % (okfam, okroot, extra)

# ---------------- d = 2 from the definition (Gaussian rationals) ----------------

def cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def mv_add(P, Q):
    R = dict(P)
    for k, v in Q.items():
        R[k] = cadd(R.get(k, (Fr(0), Fr(0))), v)
    return R


def mv_mul(P, Q):
    R = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            R[k] = cadd(R.get(k, (Fr(0), Fr(0))), cmul(v1, v2))
    return R


def mu_def_2x2(mats):
    """mats: list of (a, b, c, dd) for [[a, b+ic],[b-ic, dd]]. Returns real coeffs [c0,c1,c2]."""
    L = len(mats)
    n = L + 1

    def var(idx):
        e = [0] * n
        e[idx] = 1
        return tuple(e)
    zero = tuple([0] * n)
    X = {var(0): (Fr(1), Fr(0))}
    M00 = dict(X)
    M11 = dict(X)
    M01 = {}
    M10 = {}
    for i, (a, b, c, dd) in enumerate(mats):
        zi = var(i + 1)
        M00 = mv_add(M00, {zi: (a, Fr(0))})
        M11 = mv_add(M11, {zi: (dd, Fr(0))})
        M01 = mv_add(M01, {zi: (b, c)})
        M10 = mv_add(M10, {zi: (b, -c)})
    neg = {zero: (Fr(-1), Fr(0))}
    det = mv_add(mv_mul(M00, M11), mv_mul(neg, mv_mul(M01, M10)))
    out = [(Fr(0), Fr(0))] * 3
    for k, v in det.items():
        if all(e <= 1 for e in k[1:]):
            sgn = (-1) ** sum(k[1:])
            out[k[0]] = cadd(out[k[0]], (sgn * v[0], sgn * v[1]))
    if any(v[1] != 0 for v in out):
        return None
    return [v[0] for v in out]


def lcg(state):
    return (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)


def d2_families(count):
    st = 12345
    fams = []
    for t in range(count):
        L = 2 + t % 4
        raw = []
        for i in range(L - 1):
            st = lcg(st)
            b = (st >> 20) % 7 - 3
            st = lcg(st)
            c = (st >> 20) % 7 - 3
            st = lcg(st)
            a = Fr(b * b + c * c + (st >> 20) % 5 + 1)
            st = lcg(st)
            dd = Fr(b * b + c * c + (st >> 20) % 5) + 1
            if a * dd < b * b + c * c:
                dd = Fr(b * b + c * c) / a + 1
            raw.append((a, Fr(b), Fr(c), dd))
        K = Fr(1)
        while True:
            sc = [(a / K, b / K, c / K, dd / K) for (a, b, c, dd) in raw]
            la = 1 - sum(m[0] for m in sc)
            lb = -sum(m[1] for m in sc)
            lc = -sum(m[2] for m in sc)
            ld = 1 - sum(m[3] for m in sc)
            if la >= 0 and ld >= 0 and la * ld - lb * lb - lc * lc >= 0:
                break
            K *= 2
        fams.append(sc + [(la, lb, lc, ld)])
    return fams


def det2(m):
    return m[0] * m[3] - m[1] * m[1] - m[2] * m[2]


def check_d2(mutate_sign=False):
    ok = True
    n = 0
    for fam in d2_families(120):
        for m in fam:
            if m[0] < 0 or m[3] < 0 or det2(m) < 0:
                ok = False
        if sum(m[0] for m in fam) != 1 or sum(m[3] for m in fam) != 1 or \
                sum(m[1] for m in fam) != 0 or sum(m[2] for m in fam) != 0:
            ok = False
        mu = mu_def_2x2(fam)
        sd = sum(det2(m) for m in fam)
        claim = [1 + (sd if mutate_sign else -sd), Fr(-2), Fr(1)]
        if mu is None or mu != claim:
            ok = False
        eps = max(m[0] + m[3] for m in fam)
        for e in (eps, eps * Fr(3, 2)):
            N = math.floor(2 / e)
            rem = 1 - N * e / 2
            sdP = N * (e / 2) ** 2 + rem * rem
            if sd > sdP:
                ok = False
        n += 1
    return ok, n

# ---------------- driver ----------------

MUTS = {
    "M1": "d15 direction reversed (claim lambda_max(Q) < x0 < lambda_max(P))",
    "M2": "d15 with Q replaced by P (no block split)",
    "M3": "d15 P family without its remainder matrix (sum != I)",
    "M4": "d15 Q upper block built with trace bound 4 > 7/2",
    "M5": "d2 identity with the wrong sign: (x-1)^2 + sum det",
    "M6": "d15 separator x0 = 1",
    "M7": "d59 eps=2/3 claimed as forward counterexample at x0=304467/100000",
}


def run_mutation(name):
    c = CASES[0]
    if name == "M1":
        return check_case(c[1], c[2], c[3], c[4], c[5], c[6], "rev", True)[0]
    if name == "M2":
        return check_case(c[1], c[2], c[3], c[4], c[5], c[6], "fwd", True, "Q_is_P")[0]
    if name == "M3":
        return check_case(c[1], c[2], c[3], c[4], c[5], c[6], "fwd", True, "drop_remainder")[0]
    if name == "M4":
        return check_case(c[1], c[2], c[3], c[4], c[5], c[6], "fwd", True, "Q_upper_eps4")[0]
    if name == "M5":
        return check_d2(mutate_sign=True)[0]
    if name == "M6":
        return check_case(c[1], c[2], c[3], c[4], c[5], Fr(1), "fwd", True)[0]
    if name == "M7":
        c7 = CASES[7]
        return check_case(c7[1], c7[2], c7[3], c7[4], c7[5], c7[6], "fwd", False)[0]
    return True


def main():
    args = sys.argv[1:]
    if args:
        name = args[0]
        if name not in MUTS:
            sys.stdout.write("unknown mutation %s\n" % name)
            return 2
        passed = run_mutation(name)
        sys.stdout.write("MUTATION %s (%s): %s\n" % (name, MUTS[name], "NOT CAUGHT" if passed else "CAUGHT"))
        return 0 if passed else 1
    allok = True
    for (lab, d, eP, eQ, eC, j, x0, dirn) in CASES:
        ok, info = check_case(d, eP, eQ, eC, j, x0, dirn, d <= 17)
        allok = allok and ok
        sys.stdout.write("%s %s x0=%s %s: %s\n" % ("PASS" if ok else "FAIL", lab, x0, dirn, info))
    for (lab, d, lo, hi, x0, kind) in IRR:
        br = bracket_ok(kind, lo, hi)
        Nlo = math.floor(Fr(d) / lo)
        Nhi = math.floor(Fr(d) / hi)
        nconst = (Nlo == Nhi) and (Fr(d) / hi != Nhi)
        okc, info = check_case(d, hi, lo, lo, 1, x0, "fwd", False)
        ok = br and nconst and okc
        allok = allok and ok
        sys.stdout.write("%s %s eps in (%s,%s) bracket=%s N_const=%s(N=%d) x0=%s: %s\n" % (
            "PASS" if ok else "FAIL", lab, lo, hi, br, nconst, Nlo, x0, info))
    ok2, n2 = check_d2()
    allok = allok and ok2
    sys.stdout.write("%s d2_definition_identity_and_bound families=%d\n" % ("PASS" if ok2 else "FAIL", n2))
    caught = 0
    for name in sorted(MUTS):
        p = run_mutation(name)
        if not p:
            caught += 1
        sys.stdout.write("MUTATION %s %s\n" % (name, "CAUGHT" if not p else "NOT CAUGHT"))
    allok = allok and caught == len(MUTS)
    sys.stdout.write("SUMMARY all_pass=%s mutations_caught=%d/%d\n" % (allok, caught, len(MUTS)))
    return 0 if allok else 1


if __name__ == "__main__":
    sys.exit(main())
