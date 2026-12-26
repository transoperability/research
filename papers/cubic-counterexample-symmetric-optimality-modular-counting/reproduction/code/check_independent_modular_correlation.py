# Independent check for  (Hosseini-Viola 2612.35411). Written from the paper, not from the source code.
import itertools, math
from decimal import Decimal, getcontext
from math import comb


def _cexp(z):
    """exp of a complex number using math only."""
    z = complex(z)
    r = math.exp(z.real)
    return complex(r * math.cos(z.imag), r * math.sin(z.imag))
getcontext().prec = 60

def S(k, w):  # elementary symmetric S_k at weight w, over F2 (Lucas): C(w,k) mod 2
    return comb(w, k) & 1 if k <= w else (1 if k == 0 else 0)

# ---- Part 1: r=4 exact (Gaussian integers) ----
ok4 = True
for n in range(1, 41):
    a = b = 0  # sum_w C(n,w) (-1)^{S2(w)} i^w = a + b i
    p = [0, 0, 0, 0]
    for w in range(n + 1):
        sg = -1 if S(2, w) else 1
        c = comb(n, w)
        p[w % 4] += c
        u = [(1, 0), (0, 1), (-1, 0), (0, -1)][w % 4]
        a += sg * c * u[0]; b += sg * c * u[1]
    # S2 attains |.|^2 = 1/2 exactly  <=> a^2+b^2 = 2^(2n-1)
    # best over ALL f: max_psi sum_j p_j|Re(e^{-i psi} i^j)| / 2^n = sqrt((p0+p2)^2+(p1+p3)^2)/2^n
    best_sq_num = (p[0] + p[2]) ** 2 + (p[1] + p[3]) ** 2
    if not (a * a + b * b == 2 ** (2 * n - 1) and 2 * best_sq_num == 2 ** (2 * n)):
        ok4 = False; print("r=4 fail n=", n)
print("R4_EXACT n=1..40 S2_sq=1/2 and allf_sq=1/2:", ok4)

# ---- Part 2: MOD_7, exact Z[zeta7] coefficient vectors, norms compared at 60 digits ----
def dcos(x):
    x = Decimal(x); t = Decimal(1); s = Decimal(1); k = 0
    while True:
        k += 2; t = -t * x * x / (k * (k - 1)); s += t
        if abs(t) < Decimal(10) ** -58: return s
PI = Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
C7 = [dcos(2 * PI * d / 7) for d in range(7)]
def norm7(A):  # |sum A_r zeta^r|^2 = sum_{r,s} A_r A_s cos(2pi(r-s)/7)
    return sum(A[r] * A[s] * C7[(r - s) % 7] for r in range(7) for s in range(7))

def corr_vec(n, sign_of):  # sign_of(x tuple) -> +-1 ; brute force over all inputs
    A = [0] * 7
    for x in itertools.product((0, 1), repeat=n):
        A[sum(x) % 7] += sign_of(x)
    return A

def P3_sign(x):  # P3 = S2(t) + S2(y) S1(t), y=x[0:3], t=x[3:]  (evaluated as F2 polynomial)
    y, t = x[:3], x[3:]
    s2t = sum(t[i] * t[j] for i in range(len(t)) for j in range(i + 1, len(t))) & 1
    s2y = (y[0] * y[1] + y[0] * y[2] + y[1] * y[2]) & 1
    s1t = sum(t) & 1
    return -1 if (s2t + s2y * s1t) & 1 else 1

def P3_vec(n):  # weight-class formula
    A = [0] * 7
    for wy in range(4):
        for wt in range(n - 2):
            bit = (S(2, wt) + S(2, wy) * S(1, wt)) & 1
            A[(wy + wt) % 7] += (-1 if bit else 1) * comb(3, wy) * comb(n - 3, wt)
    return A

def sym_best(n):  # all 16 symmetric deg<=3 = span S0..S3
    best = Decimal(-1)
    for co in itertools.product((0, 1), repeat=4):
        A = [0] * 7
        for w in range(n + 1):
            bit = sum(co[k] * S(k, w) for k in range(4)) & 1
            A[w % 7] += (-1 if bit else 1) * comb(n, w)
        best = max(best, norm7(A))
    return best

# brute force validates the weight formula for n=4..12 (direct F2 evaluation, 2^n inputs)
bf = all(corr_vec(n, P3_sign) == P3_vec(n) for n in range(4, 13))
print("P3 weight formula == brute force over all 2^n inputs, n=4..12:", bf)
res = []
for n in range(6, 31):
    pn, sn = norm7(P3_vec(n)), sym_best(n)
    ratio = (pn / sn).sqrt()
    res.append((n, pn > sn, ratio))
print("MOD7 P3 beats all 16 sym (n: win, ratio):")
for n, w, r in res: print("  n=%d win=%s ratio=%.10f" % (n, w, r))
first = min(n for n, w, r in res if w and all(w2 for n2, w2, r2 in res if n2 >= n))
print("n0 (first n from which all n<=30 win) =", first)

# ---- Part 3: asymptotic ratios for the families (float, n -> infinity via dominant DFT mode) ----
def asym_ratio(r_mod, D, B, sign_y):  # sign_y(wy) -> function w -> bit, symmetric deg<=D comparison
    per = 1
    while per <= D: per *= 2
    phi = 2 * math.pi / r_mod
    lam = [(1 + _cexp(2j * math.pi * k / per) * _cexp(1j * phi)) / 2 for k in range(per)]
    k0 = max(range(per), key=lambda k: abs(lam[k]))
    def ck(f):  # coefficient of mode k0 for sign pattern f on Z/per
        return sum(f[w] * _cexp(-2j * math.pi * k0 * w / per) for w in range(per)) / per
    best = 0.0
    for co in itertools.product((0, 1), repeat=D + 1):
        f = [(-1) ** (sum(co[k] * S(k, w) for k in range(D + 1)) & 1) for w in range(per)]
        best = max(best, abs(ck(f)))
    num = 0
    for wy in range(B + 1):
        g = sign_y(wy)
        f = [(-1) ** g(w) for w in range(per)]
        num += comb(B, wy) * _cexp(1j * phi * wy) * ck(f)
    return abs(num) / (2 ** B * abs(lam[k0]) ** B * best)

def delta(L, r):
    h = L // 2
    return lambda w: S(h, w + r) ^ S(h, w) if False else (((w + r) // h) % 2) ^ ((w // h) % 2)

print("Thm1 asym MOD7 d=3 B=3:", asym_ratio(7, 3, 3, lambda wy: (lambda w: (S(2, w) + S(2, wy) * S(1, w)) & 1)))
for rm in (13, 14, 15):
    print("FamC d=5 MOD%d B=3:" % rm, asym_ratio(rm, 5, 3, lambda wy: (lambda w: (S(4, w) + S(2, wy) * S(3, w)) & 1)))
print("FamB d=6 MOD15 B=23:", asym_ratio(15, 6, 23, lambda wy: (lambda w: (S(4, w) + S(4, wy) * S(2, w)) & 1)))
print("FamB d=6 MOD3 B=23:", asym_ratio(3, 6, 23, lambda wy: (lambda w: (S(4, w) + S(4, wy) * S(2, w)) & 1)))
dl = delta(16, 3)
print("FamA L=16 r=3 d=15 MOD31 B=47:", asym_ratio(31, 15, 47, lambda wy: (lambda w: (((w // 8) % 2) + ((wy // 8) % 2) * dl(w)) & 1)))
# Hosseini-Viola Proposition 2 reproduction (d=6, MOD3, B=3 prefix x1x2x3)
print("HV Prop2 asym MOD3:", asym_ratio(3, 6, 3, lambda wy: (lambda w: (S(4, w) + S(3, w) + S(2, w) + (1 if wy == 3 else 0) * (S(3, w) + S(1, w))) & 1)))
u = _cexp(-1j * math.pi / 12)
print("HV printed |2+3u+3u^2|/|(1+u)^3| =", abs(2 + 3 * u + 3 * u * u) / abs((1 + u) ** 3))
print("c(L)=2/(L sin(pi/L)) L=4,8:", 2 / (4 * math.sin(math.pi / 4)), 2 / (8 * math.sin(math.pi / 8)))
# calibration: HV Proposition 2 with Q symmetric in ALL of x (Q(x) = Q(|y|+|t|)); P(1,1,1,t)=Q(0,0,0,t)
Qw = lambda w: (S(4, w) + S(3, w) + S(2, w)) & 1
print("HV Prop2 (calibrated) asym MOD3:", asym_ratio(3, 6, 3, lambda wy: (lambda w: Qw(w) if wy == 3 else Qw(w + wy))))

import sys
args = sys.argv[1:]
if args not in ([], ["--negative"]):
    print("usage: check_independent_modular_correlation.py [--negative]", file=sys.stderr)
    sys.exit(2)
if not ok4 or not bf:
    print("CHECK_FAIL", file=sys.stderr)
    sys.exit(1)
if args == ["--negative"]:
    # Negative control: n=12 must NOT beat all 16 symmetric polynomials
    pn12, sn12 = norm7(P3_vec(12)), sym_best(12)
    if not (pn12 > sn12):
        print("NEGATIVE_CONTROL_FAIL: n=12 does NOT beat all symmetric polynomials", file=sys.stderr)
        sys.exit(1)
    sys.exit(2)
