"""Independent check of the log-Rice threshold package (Men et al., arXiv:2612.37197v1).

Written without reusing the origin scripts. Two routes are kept apart:
  A. Continued-fraction convergents of F(x) = e^x E_1(x) are built from the
     classical partial numerators (1, 1, 1, 2, 2, 3, 3, ...) and checked as
     exact polynomial identities.
  B. Numbers are checked WITHOUT the continued fraction: ln via exp-Taylor
     bisection, E_1 via its convergent power series
         E_1(x) = -gamma - ln x + sum_{n>=1} (-1)^(n+1) x^n / (n * n!),
     with gamma taken from its published decimal expansion (input constant).
Imports: math (float hints only, every hint is re-certified exactly), fractions, sys.
Usage: python3 -I -B check_independent_logrice.py [--mutate 1|2|3]
"""
import math
import sys
from fractions import Fraction as Fr

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    print("usage: [--mutate 1|2|3]")
    sys.exit(2)

FAILS = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        FAILS.append(name)


# ---------------- Route A: exact polynomial algebra ----------------
def padd(a, b):
    n = max(len(a), len(b))
    r = [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pmul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            r[i + j] += u * v
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def pneg(a):
    return [-c for c in a]


def pder(a):
    r = [i * a[i] for i in range(1, len(a))] or [0]
    while len(r) > 1 and r[-1] == 0:
        r.pop()
    return r


def peval(a, x):
    s = Fr(0)
    for c in reversed(a):
        s = s * x + c
    return s


X = [0, 1]


def convergents(kmax):
    # F(x) = 1/(x + 1/(1 + 1/(x + 2/(1 + 2/(x + 3/(1 + ...))))))
    # partial numerators a_1..: 1,1,1,2,2,3,3,...; partial denominators x,1,x,1,...
    nums = [1] + [(j + 2) // 2 for j in range(kmax - 1)]
    dens = [X if j % 2 == 0 else [1] for j in range(kmax)]
    Pm, P = [1], [0]
    Qm, Q = [0], [1]
    out = {}
    for k in range(kmax):
        Pn = padd(pmul(dens[k], P), pmul([nums[k]], Pm))
        Qn = padd(pmul(dens[k], Q), pmul([nums[k]], Qm))
        Pm, P, Qm, Q = P, Pn, Q, Qn
        out[k + 1] = (P, Q)
    return out


CV = convergents(8)
expected = {1: [0, 1], 2: [-1], 3: [0, 2], 4: [-4], 5: [0, 12], 6: [-36]}
if MUT == 1:
    expected[6] = [-35]
res_ok = True
for k in range(1, 7):
    P, Q = CV[k]
    # x P Q - x (P' Q - P Q') - Q^2
    r = padd(padd(pmul(X, pmul(P, Q)), pneg(pmul(X, padd(pmul(pder(P), Q), pneg(pmul(P, pder(Q))))))), pneg(pmul(Q, Q)))
    if r != expected[k]:
        res_ok = False
check("A1 residual numerators k=1..6 = x,-1,2x,-4,12x,-36 (exact polynomials)", res_ok)

extra = []
for k in (7, 8):
    P, Q = CV[k]
    extra.append(padd(padd(pmul(X, pmul(P, Q)), pneg(pmul(X, padd(pmul(pder(P), Q), pneg(pmul(P, pder(Q))))))), pneg(pmul(Q, Q))))
print("INFO residual numerators k=7,8:", extra[0], extra[1])


def cross(i, j):
    Pi, Qi = CV[i]
    Pj, Qj = CV[j]
    return padd(pmul(Pi, Qj), pneg(pmul(Pj, Qi)))


check("A2 cross differences P4Q2-P2Q4=1, P6Q4-P4Q6=4, P5Q6-P6Q5=12, P3Q5-P5Q3=2x, P1Q3-P3Q1=x",
      cross(4, 2) == [1] and cross(6, 4) == [4] and cross(5, 6) == [12]
      and cross(3, 5) == [0, 2] and cross(1, 3) == [0, 1])
check("A3 all Q_k (k<=6) have nonnegative coefficients and Q_k(x)>0 for x>0",
      all(all(c >= 0 for c in CV[k][1]) and any(c > 0 for c in CV[k][1]) for k in range(1, 7)))


def conv(k, x):
    P, Q = CV[k]
    return peval(P, x) / peval(Q, x)


# ---------------- Route B: no continued fraction ----------------
def fact(n):
    r = 1
    for i in range(2, n + 1):
        r *= i
    return r


def exp_bounds(q):
    q = Fr(q)
    if q < 0:
        lo, hi = exp_bounds(-q)
        return 1 / hi, 1 / lo
    m = 0
    y = q
    while y > Fr(1, 2):
        y /= 2
        m += 1
    N = 30
    t = sum(y ** n / fact(n) for n in range(N + 1))
    rem = 2 * y ** (N + 1) / fact(N + 1)
    lo, hi = t, t + rem
    for _ in range(m):
        lo, hi = lo * lo, hi * hi
    return lo, hi


def ln_bracket(t, eps=Fr(1, 10 ** 13)):
    t = Fr(t)
    h = Fr(math.log(t.numerator) - math.log(t.denominator)).limit_denominator(10 ** 15)
    a, b = h - eps, h + eps
    if not (exp_bounds(a)[1] < t < exp_bounds(b)[0]):
        raise SystemExit("ln bracket not certified")
    return a, b


GAMMA_LO = Fr(577215664901532, 10 ** 15)
GAMMA_HI = Fr(577215664901533, 10 ** 15)


def E1_bounds(x):
    x = Fr(x)
    lnlo, lnhi = ln_bracket(x)
    N = 2 * int(x) + 40
    s = Fr(0)
    parts = []
    for n in range(1, N + 2):
        s += (-1) ** (n + 1) * x ** n / (n * fact(n))
        parts.append(s)
    slo, shi = min(parts[-2], parts[-1]), max(parts[-2], parts[-1])
    return -GAMMA_HI - lnhi + slo, -GAMMA_LO - lnlo + shi


def F_bounds(x):
    e_lo, e_hi = E1_bounds(x)
    x_lo, x_hi = exp_bounds(x)
    return x_lo * e_lo, x_hi * e_hi


L2, H2 = ln_bracket(2)
L100, H100 = ln_bracket(100)

D5 = Fr(1, 10 ** 5)
check("B1 SNR_50 = sqrt(2 ln 2) in (1.17741, 1.17742)", (117741 * D5) ** 2 < 2 * L2 and 2 * H2 < (117742 * D5) ** 2)
check("B2 SNR_99 = sqrt(2 ln 100) in (3.03485, 3.03486)", (303485 * D5) ** 2 < 2 * L100 and 2 * H100 < (303486 * D5) ** 2)
check("B3 ln100/ln2 in (6.64385, 6.64386)", 664385 * D5 < L100 / H2 and H100 / L2 < 664386 * D5)

# |b_p1(99%)| = (1/2) E_1(ln 100), E_1 decreasing
eH = E1_bounds(H100)
eL = E1_bounds(L100)
b_lo, b_hi = eH[0] / 2, eL[1] / 2
D7 = Fr(1, 10 ** 7)
win_lo = 9150 * D7 if MUT == 2 else 9147 * D7
check("B4 |b_p1^Rice(99%)| = E_1(ln100)/2 in (9147e-7, 9154e-7)", win_lo < b_lo and b_hi < 9154 * D7)
print("INFO |b_p1(99 pct)| in [" + format(b_lo.numerator / b_lo.denominator, ".10f") + ", " + format(b_hi.numerator / b_hi.denominator, ".10f") + "]")
dc = Fr(1, 1600)
check("B5 delta_cross(99%, N_s=800) = |b_p1|+1/1600 in (15397e-7, 15404e-7)",
      15397 * D7 < b_lo + dc and b_hi + dc < 15404 * D7)
v2 = (8 * L100 * (Fr(1, 500) - b_hi), 8 * H100 * (Fr(1, 500) - b_lo))
v1 = (8 * L100 * (Fr(1, 100) - b_hi), 8 * H100 * (Fr(1, 100) - b_lo))
D4 = Fr(1, 10 ** 4)
check("B6 V_crit(99%, 1/500) in (0.1998, 0.2001)", (1998 * D4) ** 2 < v2[0] and v2[1] < (2001 * D4) ** 2)
check("B7 V_crit(99%, 1/100) in (0.5784, 0.5786)", (5784 * D4) ** 2 < v1[0] and v1[1] < (5786 * D4) ** 2)

# x_*: root of F(x) = 1 (peak of x E_1(x)); F is decreasing
up = Fr(43, 100) if MUT == 3 else Fr(519, 1000)
check("B8 F(0.379) > 1 > F(x_hi) with x_hi = 0.519 (series, no continued fraction)",
      F_bounds(Fr(379, 1000))[0] > 1 and F_bounds(up)[1] < 1)
check("B9 sharper: x_* in (0.4348, 0.4349)", F_bounds(Fr(4348, 10000))[0] > 1 and F_bounds(Fr(4349, 10000))[1] < 1)

# Cross-route: convergent bracket C6 < F < C5 against series values
pts = [Fr(1, 4), Fr(1, 2), Fr(1), Fr(3), Fr(46, 10), Fr(8)]
check("B10 C6(x) < F(x) < C5(x) at x in {1/4,1/2,1,3,4.6,8} (series bounds)",
      all(conv(6, p) < F_bounds(p)[0] and F_bounds(p)[1] < conv(5, p) for p in pts))

print("SUMMARY", "ALL_PASS" if not FAILS else "FAIL " + ",".join(f.split()[0] for f in FAILS), "mutate=" + str(MUT))
sys.exit(0 if not FAILS else 1)
