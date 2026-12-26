#!/usr/bin/env python3
"""Independent checks for rank-two coefficientwise bounds of bounded ratios
of Lorentzian matrices (Huang-Huh-Soskin-Wang, arXiv:2510.25030v3,
Conjecture 5.5) and for the circulant lower bound on the seven-index
clique-web ratio of Baldi-Kummer (arXiv:2609.03934, Section 3).

Rank-two Hessian entries p_ii = 2 a_i b_i, p_ij = a_i b_j + a_j b_i.
Because every bounded ratio is balanced (2 alpha_ii = -sum_j alpha_ij),
both sides have the same degree at each index, and the substitution
t_i = a_i / b_i is a bijection on monomials.  In t-coordinates
    p_ij -> (t_i + t_j),   p_ii -> 2 t_i,
so the conjectured inequality
    2^(sum alpha_ii) prod_{alpha_ij<0} p_ij^(-alpha_ij)
        >= coefficientwise  prod p_ii^alpha_ii prod_{alpha_ij>0} p_ij^alpha_ij
becomes  S(t) >= t^d G(t)  coefficientwise, where S is the supply product
over negative pairs, G the product over positive off-diagonal pairs and
d_i = alpha_ii.  We compute R = max coef(t^d G)/coef(S); the conjecture
holds iff R <= 1, and the least admissible multiplier is 2^D R.

Usage:  python3 check_independent_lorentzian_bounded_ratios.py [--mutate N]
Exit 0 if every check passes, 1 otherwise.  N in 1..4 injects a fault
that must make the run exit 1.
"""
import sys
import math
import itertools
from fractions import Fraction as Fr

MUT = 0
args = sys.argv[1:]
if args:
    if len(args) == 2 and args[0] == "--mutate" and args[1] in ("1", "2", "3", "4"):
        MUT = int(args[1])
    else:
        sys.stderr.write("usage: [--mutate 1|2|3|4]\n")
        sys.exit(2)

FAILS = []


def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILS.append(label)


# ---------- polynomial arithmetic on dicts {exponent tuple: int} ----------
def pmul_lin(poly, i, j, n):
    """multiply by (t_i + t_j); i == j means 2 t_i"""
    out = {}
    for m, c in poly.items():
        for k in ((i, j) if i != j else (i,)):
            mm = list(m)
            mm[k] += 1
            mm = tuple(mm)
            out[mm] = out.get(mm, 0) + c * (2 if i == j else 1)
    return out


def pmul_mono(poly, d):
    return {tuple(a + b for a, b in zip(m, d)): c for m, c in poly.items()}


def sides(alpha, n):
    """alpha: dict {(i,j): int} for i<j. returns (S, tdG, d)"""
    d = []
    for i in range(n):
        s = sum(v for (a, b), v in alpha.items() if i in (a, b))
        if s % 2 != 0:
            return None
        d.append(-s // 2)
    zero = tuple([0] * n)
    S = {zero: 1}
    G = {zero: 1}
    for (i, j), v in alpha.items():
        for _ in range(abs(v)):
            if v < 0:
                S = pmul_lin(S, i, j, n)
            else:
                G = pmul_lin(G, i, j, n)
    return S, pmul_mono(G, d), d


def ratio_R(S, tdG):
    """max coef(tdG)/coef(S); None if tdG has a monomial missing in S"""
    R = Fr(0)
    for m, c in tdG.items():
        s = S.get(m, 0)
        if s <= 0:
            return None
        R = max(R, Fr(c, s))
    return R


def cut_ok(alpha, n):
    """alpha . delta(S) <= 0 for all S, computed over all 2^n subsets"""
    worst = None
    for mask in range(1 << n):
        val = sum(v for (i, j), v in alpha.items()
                  if ((mask >> i) & 1) != ((mask >> j) & 1))
        worst = val if worst is None else max(worst, val)
    return worst <= 0, worst


# ---------- A. hypermetric exponents ----------
def hyper_alpha(h):
    n = len(h)
    return {(i, j): h[i] * h[j] for i in range(n) for j in range(i + 1, n)
            if h[i] * h[j] != 0}


print("== A. hypermetric exponents alpha_ij = h_i h_j, sum h = 1")
cases = set()
for n in (3, 4, 5):
    for h in itertools.product(range(-2, 3), repeat=n):
        if sum(h) != 1:
            continue
        k = sum(-x for x in h if x < 0)
        if k == 0 or k > 3:
            continue
        cases.add(tuple(sorted(h, reverse=True)))
for h in ((2, 1, 1, -1, -1, -1), (1, 1, 1, 1, -1, -2), (1, 1, 1, 1, -1, -1, -1),
          (3, -1, -1), (2, 2, -1, -1, -1), (2, 1, 1, -3)):
    cases.add(tuple(sorted(h, reverse=True)))
cases = sorted(cases)
allA = True
tight_pure = True
n_cases = 0
for h in cases:
    n = len(h)
    alpha = hyper_alpha(h)
    ok_cut, _ = cut_ok(alpha, n)
    S, tdG, d = sides(alpha, n)
    R = ratio_R(S, tdG)
    k = sum(-x for x in h if x < 0)
    T = sum(abs(x) * (abs(x) - 1) // 2 for x in h)
    D = sum(d)
    bound = Fr(1, 2 ** (T + (1 if MUT == 2 else 0)))
    good = ok_cut and R is not None and R <= bound and D == k + T
    if all(abs(x) <= 1 for x in h) and R != 1:
        tight_pure = False
    if not good:
        allA = False
        print("   bad case", h, "R =", R, "2^-T =", bound)
    n_cases += 1
check(allA, "A1 %d hypermetric cases: cut-valid, D = k + T, and S >= 2^T t^d G "
      "coefficientwise (multiplier 2^k)" % n_cases)
check(tight_pure, "A2 for h in {-1,0,1}^n the ratio R is exactly 1 (multiplier 2^k is least)")
h6 = (2, 1, 1, -1, -1, -1)
S, tdG, d = sides(hyper_alpha(h6), 6)
R6 = ratio_R(S, tdG)
check(R6 is not None and 2 ** sum(d) * R6 == 8,
      "A3 h=(2,1,1,-1,-1,-1): least coefficientwise multiplier = %s (expected 8)"
      % (2 ** sum(d) * R6 if R6 is not None else None))
h6b = (-2, -1, 1, 1, 1, 1)
S, tdG, d = sides(hyper_alpha(h6b), 6)
R6b = ratio_R(S, tdG)
check(R6b is not None and 2 ** sum(d) * R6b == 8,
      "A4 h=(-2,-1,1,1,1,1): least coefficientwise multiplier = %s (expected 8)"
      % (2 ** sum(d) * R6b if R6b is not None else None))

# ---------- B. seven-index clique-web exponent ----------
print("== B. seven-index clique-web exponent (vertices 0..4 leaves, 5,6 hubs)")
cyc = [(0, 2), (0, 3), (1, 3), (1, 4), (2, 4)]   # 13,14,24,25,35 in 1-based labels
alpha7 = {e: 1 for e in cyc}
alpha7[(5, 6)] = 2 if MUT == 4 else 1
for i in range(5):
    alpha7[(i, 5)] = -1
    alpha7[(i, 6)] = -1
ok_cut, worst = cut_ok(alpha7, 7)
check(ok_cut, "B1 alpha . delta(S) <= 0 on all 128 cuts (max = %s)" % worst)
tight = sum(1 for mask in range(1, 127)
            if sum(v for (i, j), v in alpha7.items()
                   if ((mask >> i) & 1) != ((mask >> j) & 1)) == 0) // 2
print("   tight proper cuts (unordered): %d" % tight)
check(sum(alpha7.values()) == -4, "B2 coordinate sum -4, so alpha/4 is normalized")
res = sides(alpha7, 7)
if res is None:
    check(False, "B3 balance")
else:
    S, tdG, d = res
    if MUT == 1:
        S = {}
        z = tuple([0] * 7)
        S[z] = 1
        for i in range(5):
            S = pmul_lin(S, i, 5, 7)
            if i != 4:
                S = pmul_lin(S, i, 6, 7)
        S = pmul_lin(S, 5, 6, 7)
    check(d == [0, 0, 0, 0, 0, 2, 2], "B3 diagonal exponents d = %s" % d)
    R7 = ratio_R(S, tdG)
    check(R7 is not None and R7 <= 1,
          "B4 S >= t^d G coefficientwise (R = %s), i.e. Conjecture 5.5 holds here" % R7)
    check(R7 == 1, "B5 least multiplier 2^4 R = %s (expected 16)" % (16 * R7 if R7 is not None else None))
    diff = dict(S)
    for m, c in tdG.items():
        diff[m] = diff.get(m, 0) - c
    nz = sum(1 for c in diff.values() if c != 0)
    neg = sum(1 for c in diff.values() if c < 0)
    canc = sum(1 for m in tdG if diff.get(m, 0) == 0)
    print("   S has %d monomials, t^dG has %d; S - t^dG: %d nonzero, %d negative, %d cancelled"
          % (len(S), len(tdG), nz, neg, canc))
    check(nz == 628 and neg == 0 and canc == 20,
          "B6 difference has 628 nonzero (all positive) coefficients and 20 exact cancellations")


# ---------- C. circulant family of Baldi-Kummer ----------
def jacobi_eigs(A):
    n = len(A)
    A = [row[:] for row in A]
    for _ in range(200):
        off = sum(A[i][j] ** 2 for i in range(n) for j in range(n) if i != j)
        if off < 1e-24 * max(1.0, sum(A[i][i] ** 2 for i in range(n))):
            break
        for p in range(n):
            for q in range(p + 1, n):
                if abs(A[p][q]) < 1e-300:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * A[p][q])
                t = (1.0 if th >= 0 else -1.0) / (abs(th) + math.sqrt(th * th + 1))
                c = 1 / math.sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    akp, akq = A[k][p], A[k][q]
                    A[k][p] = c * akp - s * akq
                    A[k][q] = s * akp + c * akq
                for k in range(n):
                    apk, aqk = A[p][k], A[q][k]
                    A[p][k] = c * apk - s * aqk
                    A[q][k] = s * apk + c * aqk
    return sorted(A[i][i] for i in range(n))


def Pmat(r, q, t):
    M = [[0] * 7 for _ in range(7)]
    for i in range(5):
        M[i][i] = 1
        for j in range(5):
            if i != j:
                M[i][j] = r if (i - j) % 5 in (1, 4) else q
        M[i][5] = M[i][6] = M[5][i] = M[6][i] = t
    M[5][5] = M[6][6] = M[5][6] = M[6][5] = 1
    return M


def ratio_value(M):
    lg = sum(v * math.log(M[i][j]) for (i, j), v in alpha7.items())
    return math.exp(lg / 4)


def lorentzian(M, tol=1e-9):
    ev = jacobi_eigs([[float(x) for x in row] for row in M])
    scale = max(abs(e) for e in ev)
    return sum(1 for e in ev if e > tol * scale) <= 1, ev


class Q5:
    """a + b sqrt5 with rational a, b"""
    def __init__(self, a, b=0):
        self.a, self.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.a + o.a, s.b + o.b)

    def __sub__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.a - o.a, s.b - o.b)

    def __mul__(s, o):
        o = o if isinstance(o, Q5) else Q5(o)
        return Q5(s.a * o.a + 5 * s.b * o.b, s.a * o.b + s.b * o.a)

    def inv(s):
        n = s.a * s.a - 5 * s.b * s.b
        return Q5(s.a / n, -s.b / n)

    def iszero(s):
        return s.a == 0 and s.b == 0

    def sign(s):
        a, b = s.a, s.b
        if a >= 0 and b >= 0:
            return 0 if (a == 0 and b == 0) else 1
        if a <= 0 and b <= 0:
            return -1
        # opposite signs: compare a^2 with 5 b^2
        if a > 0:
            return 1 if a * a > 5 * b * b else (-1 if a * a < 5 * b * b else 0)
        return 1 if 5 * b * b > a * a else (-1 if 5 * b * b < a * a else 0)

    def f(s):
        return float(s.a) + float(s.b) * math.sqrt(5)


def rank_exact(M):
    M = [[x if isinstance(x, Q5) else Q5(x) for x in row] for row in M]
    n = len(M)
    rk = 0
    col = 0
    rows = list(range(n))
    A = M
    r0 = 0
    for col in range(n):
        piv = None
        for i in range(r0, n):
            if not A[i][col].iszero():
                piv = i
                break
        if piv is None:
            continue
        A[r0], A[piv] = A[piv], A[r0]
        iv = A[r0][col].inv()
        for i in range(r0 + 1, n):
            if not A[i][col].iszero():
                fct = A[i][col] * iv
                A[i] = [A[i][j] - fct * A[r0][j] for j in range(n)]
        r0 += 1
    return r0


print("== C. circulant family P(r,q,t) of Baldi-Kummer")
sup = (5 + math.sqrt(5)) / 4
supv = sup ** 1.25
# C1: Lemma 3.2 of Baldi-Kummer against numerical eigenvalues on a grid
agree = 0
total = 0
for r in (0.5, 1.0, 2.0, 3.0, 5.0, 8.0):
    for q in (0.5, 1.0, 2.5, 4.0, 7.0, 12.0):
        for t in (0.5, 1.0, 1.5, 2.0, 3.0):
            cond = (r + q - 2 >= math.sqrt(5) * abs(r - q) - 1e-12) and (5 * t * t >= 1 + 2 * r + 2 * q - 1e-12)
            lor, _ = lorentzian(Pmat(r, q, t), 1e-10)
            total += 1
            agree += (cond == lor)
check(agree == total, "C1 Lorentzian test (eigenvalues) agrees with the two inequalities of Lemma 3.2 on %d/%d grid points" % (agree, total))
# C2: integer witness
W = (1720, 4500, 50)
lorW, evW = lorentzian(Pmat(*W))
valW = ratio_value(Pmat(*W))
okW = lorW and 18 ** 5 > 16 * 10 ** 5 and abs(valW - 1.8 ** 1.25) < 1e-12
check(okW, "C2 P(1720,4500,50) is Lorentzian (%d positive eigenvalue), value %.6f = 1.8^(5/4); exact 18^5 > 16*10^5"
      % (sum(1 for e in evW if e > 1e-9 * max(abs(x) for x in evW)), valW))
# C3: boundary family with both inequalities tight, exact in Q(sqrt5), rank 3
okC3 = True
vals = []
for tt in (2, 5, 10, 50, 400):
    t = Fr(tt)
    if MUT == 3:
        t = t + Fr(1, 7)
    s = (5 * t * t - 1) / 2            # r + q
    dlt = Q5(0, (t * t - 1) / 2)       # q - r = sqrt5 (t^2 - 1)/2
    q = (Q5(s) + dlt) * Q5(Fr(1, 2))
    r = (Q5(s) - dlt) * Q5(Fr(1, 2))
    tq = Q5(t)
    if MUT == 3:
        q = q + Q5(Fr(1, 1000))
    c1 = (r + q - Q5(2)) - Q5(0, 1) * (q - r)
    c2 = Q5(5) * tq * tq - (Q5(1) + Q5(2) * r + Q5(2) * q)
    M = Pmat(r, q, tq)
    rk = rank_exact(M)
    Mf = Pmat(r.f(), q.f(), float(t))
    lor, ev = lorentzian(Mf, 1e-8)
    v = ratio_value(Mf)
    vals.append(v)
    if not (c1.iszero() and c2.iszero() and rk == 3 and lor and r.sign() > 0 and v < supv):
        okC3 = False
        print("   t=%s: tight=%s,%s rank=%d lorentzian=%s value=%.6f" % (t, c1.iszero(), c2.iszero(), rk, lor, v))
    else:
        print("   t=%s: rank %d, Lorentzian, value %.6f" % (t, rk, v))
check(okC3 and all(a < b for a, b in zip(vals, vals[1:])) and supv - vals[-1] < 1e-4,
      "C3 rank-3 boundary matrices (both Lemma 3.2 inequalities tight, exact in Q(sqrt5)) "
      "give values increasing to ((5+sqrt5)/4)^(5/4) = %.6f" % supv)
# C4: no point of the family exceeds the supremum (q/t^2 <= (5+sqrt5)/4 under Lemma 3.2)
mx = 0.0
for qi in range(1, 400):
    q = qi * 2.5
    r = max((q * (math.sqrt(5) - 1) + 2) / (1 + math.sqrt(5)), 0.0)
    rr = r
    if rr > q:
        continue
    t2 = (1 + 2 * rr + 2 * q) / 5
    mx = max(mx, q / t2)
check(mx <= sup + 1e-12, "C4 on the r<q branch max q/t^2 = %.9f <= (5+sqrt5)/4 = %.9f" % (mx, sup))
# r >= q branch: r - q <= (r+q-2)/sqrt5 ; q/t^2 <= 5q/(1+2r+2q) <= 5/4 there
mx2 = 0.0
for qi in range(1, 200):
    q = qi * 0.5
    r = q
    mx2 = max(mx2, 5 * q / (1 + 2 * r + 2 * q))
check(mx2 <= 1.25, "C5 on the r>=q branch q/t^2 < 5/4 (max %.6f)" % mx2)
zhou = ((79 + 15 * math.sqrt(5)) / 64) ** 1.25
bk = (701 / 400) ** 1.25
check(bk < zhou < valW < supv,
      "C6 order of lower bounds: 2.016384 (BK) < %.6f (rank-3 Gram example) < %.6f (witness) < %.6f (sup)"
      % (zhou, valW, supv))

# ---------- D. two-apex regular graph ratios ----------
print("== D. two-apex regular-graph exponents")


def two_apex(p, edges, d, M):
    a = {}
    for (i, j) in edges:
        a[(min(i, j), max(i, j))] = a.get((min(i, j), max(i, j)), 0) + 1
    E = len(edges)
    a[(p, p + 1)] = E - M
    return a


def maxcut(p, edges):
    best = 0
    for mask in range(1 << p):
        best = max(best, sum(1 for i, j in edges if ((mask >> i) & 1) != ((mask >> j) & 1)))
    return best


okD = True
for name, p, edges in (("C5", 5, [(i, (i + 1) % 5) for i in range(5)]),
                       ("C7", 7, [(i, (i + 1) % 7) for i in range(7)]),
                       ("K5", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
                       ("K33", 6, [(i, j) for i in range(3) for j in range(3, 6)])):
    deg = [0] * p
    for i, j in edges:
        deg[i] += 1
        deg[j] += 1
    d = deg[0]
    M = maxcut(p, edges)
    # use doubled exponents so spoke weights d/2 are integers
    a2 = {k: 2 * v for k, v in two_apex(p, edges, d, M).items()}
    for i in range(p):
        a2[(i, p)] = -d
        a2[(i, p + 1)] = -d
    ok, worst = cut_ok(a2, p + 2)
    s = sum(a2.values())
    good = ok and s == -2 * M
    okD = okD and good
    print("   %s: d=%d |E|=%d maxcut=%d all %d cuts <= 0: %s, coordinate sum %d" % (name, d, len(edges), M, 1 << (p + 2), ok, s // 2))
check(okD, "D1 two-apex exponents are cut-valid with coordinate sum -maxcut (C5, C7, K5, K3,3)")
lam2 = 2 * math.cos(2 * math.pi / 5)
f_c5 = 5 * (1 + lam2) / (2 + 4 * lam2)
check(abs(f_c5 - sup) < 1e-12, "D2 C5 formula p(1+l2)/(d+(p-1)l2) = %.9f equals (5+sqrt5)/4" % f_c5)

print("== summary")
if FAILS:
    print("FAILED: %d" % len(FAILS))
    sys.exit(1)
print("ALL PASS")
sys.exit(0)
