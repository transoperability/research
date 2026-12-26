#!/usr/bin/env python3
"""Independent checks of the operating-window optimum for a compensated LGAD
gain layer in the uniform exponential-removal model of Galletto et al.,
arXiv:2612.36960v1, Section 3, Eq. (3.3):

    N_eff(Phi) = N_A(0) e^{-c_A Phi} - N_D(0) e^{-k c_A Phi}.

With u = e^{-c_A Phi}, A = N_A(0), D = N_D(0):  N(u) = A u - D u^k, u in (0, 1].
Window reading: the device starts at N(1) = A - D = r (low net doping, bias
near the single-event-burnout limit), the peak of N must not exceed 1 (lowest
usable bias), and life ends when N falls back to r after the peak.  A
standard LGAD with the same c_A runs from N = 1 down to N = r, so
Phi_std = ln(1/r)/c_A and the gain factor is ln(1/u_end)/ln(1/r).

Usage: python3 check_independent_compensated_lgad_window.py [--mutate N]
Exit 0 if every check passes, 1 otherwise; N in 1..4 injects a fault that
must give exit 1.
"""
import sys
import math
from fractions import Fraction as Fr

MUT = 0
argv = sys.argv[1:]
if argv:
    if len(argv) == 2 and argv[0] == "--mutate" and argv[1] in ("1", "2", "3", "4"):
        MUT = int(argv[1])
    else:
        sys.stderr.write("usage: [--mutate 1|2|3|4]\n")
        sys.exit(2)

FAILS = []


def check(cond, label):
    print(("PASS " if cond else "FAIL ") + label)
    if not cond:
        FAILS.append(label)


def N(u, A, D, k):
    return A * u - D * u ** k


def peak(A, D, k):
    """location and value of the maximum of A u - D u^k on 0 < u <= 1 (k > 1)"""
    up = (A / (k * D)) ** (1.0 / (k - 1))
    if up >= 1:
        return 1.0, N(1.0, A, D, k)
    return up, N(up, A, D, k)


def bisect(f, lo, hi, it=200):
    flo = f(lo)
    for _ in range(it):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


def u_end(A, r, k):
    D = A - r
    up, pv = peak(A, D, k)
    if up >= 1:
        return None
    return bisect(lambda u: N(u, A, D, k) - r, 1e-15, up)


def A_star(r, k):
    """largest A with peak value <= 1 (peak value increases with A)"""
    lo, hi = r + 1e-12, 1e6
    return bisect(lambda A: peak(A, A - r, k)[1] - 1.0, lo, hi)


# ---------- A. k = 2 closed form, exact rational ----------
print("== A. k = 2: exact closed form over rationals sigma = s/d in (0,1)")
okA = True
n_sig = 0
for d in range(2, 13):
    for s in range(1, d):
        sg = Fr(s, d)
        r = 1 - sg * sg
        A = 2 * (1 + sg)
        D = (1 + sg) ** 2
        if MUT == 1:
            D = D + Fr(1, 10 ** 6)
        t = 1 / (1 + sg)
        ue = (1 - sg) / (1 + sg)
        # peak of A u - D u^2 is at A/(2D) with value A^2/(4D)
        good = (A - D == r and A / (2 * D) == t and A * A / (4 * D) == 1
                and A * ue - D * ue * ue == r and ue < t < 1
                and 2 > A / D)                     # scenario 4: k > A/D
        # the two roots of A u - D u^2 = r are 1 and r/D (product of roots)
        vieta = ue * (A if MUT == 2 else D) == r
        gap = ue - r / A == (1 - sg) ** 2 / (2 * (1 + sg))
        if not (good and vieta and gap):
            okA = False
            print("   bad sigma", sg)
        n_sig += 1
check(okA, "A1 %d rational windows: N(1)=r, peak exactly 1 at t*, N(u_end)=r, "
      "u_end*D = r, gap formula, scenario 4" % n_sig)
# optimality: for fixed r, u_end = r/(A - r) falls as A rises; A <= 2 + 2 sqrt(1 - r)
okA2 = True
for r in (Fr(3, 4), Fr(15, 16), Fr(24, 25), Fr(1, 2)):
    Amax = 2 + 2 * math.sqrt(1 - r)
    prev = None
    for i in range(1, 200):
        A = float(r) + (Amax - float(r)) * i / 200
        D = A - float(r)
        if A / (2 * D) >= 1:
            continue
        ue = float(r) / D
        if prev is not None and not ue < prev:
            okA2 = False
        prev = ue
    over = Amax * 1.001
    if over * over / (4 * (over - float(r))) <= 1:
        okA2 = False
check(okA2, "A2 u_end decreases strictly in A, and A slightly above 2+2 sqrt(1-r) breaks the peak cap")

# ---------- B. Fig. 1 case ----------
print("== B. Galletto Fig. 1 second k=2 curve: N_A(0)=3, N_D(0)=3-0.75")
A, D = Fr(3), Fr(9, 4)
okB = (A - D == Fr(3, 4) and A * A / (4 * D) == 1 and A / (2 * D) == Fr(2, 3)
       and Fr(3, 4) / D == Fr(1, 3))
check(okB, "B1 A=3, D=9/4: N(0)=3/4, peak 1 at u=2/3, u_end=1/3 (the figure's curve is the k=2 optimum for r=3/4)")
ratio = math.log(3) / math.log(4 / 3)
check(3 ** 481 > 4 ** 381 and 3 ** 482 < 4 ** 382 and 3.81 < ratio < 3.82,
      "B2 ln3/ln(4/3) = %.6f in (3.81, 3.82), exact integer powers agree" % ratio)
okB3 = True
for s, lo, hi in ((Fr(1, 4), 7.91, 7.92), (Fr(1, 5), 9.93, 9.94)):
    r = 1 - s * s
    ue = (1 - s) / (1 + s)
    q = math.log(1 / ue) / math.log(1 / r)
    print("   sigma=%s: r=%s, u_end=%s, ratio %.6f" % (s, r, ue, q))
    okB3 = okB3 and lo < q < hi
check(okB3, "B3 narrow-window ratios in (7.91,7.92) and (9.93,9.94)")

# ---------- C. general k by numerical optimisation ----------
print("== C. general k at r = 3/4: optimise A numerically")
r = 0.75
res = {}
okC = True
for k in (1.25, 1.5, 2.0, 3.0):
    As = A_star(r, k)
    ue = u_end(As, r, k)
    # brute-force optimum over A in a grid: smallest u_end with peak <= 1
    best = None
    for i in range(1, 2001):
        A = r + (As * 1.05 - r) * i / 2000
        D = A - r
        up, pv = peak(A, D, k)
        if pv > 1 + 1e-12 or up >= 1:
            continue
        e = u_end(A, r, k)
        if e is not None and (best is None or e < best[1]):
            best = (A, e)
    res[k] = (As, ue)
    scen4 = k > As / (As - r)
    near = best is not None and abs(best[1] - ue) < 2e-3 and abs(best[0] - As) / As < 2e-3
    okC = okC and scen4 and near
    print("   k=%.2f: A*=%.5f, D*=%.5f, u_end*=%.5f, gain ln(1/u)/ln(1/r)=%.4f, scenario4=%s, grid optimum A=%.4f"
          % (k, As, As - r, ue, math.log(1 / ue) / math.log(1 / r), scen4, best[0] if best else -1))
check(okC, "C1 the cap 'peak = 1' is the optimum on a 2000-point grid for k = 5/4, 3/2, 2, 3 (scenario 4 holds)")
A54, u54 = res[1.25]
hi_u = 0.2495 if MUT == 3 else 0.253
check(0.250 < u54 < hi_u and 8.38 < A54 < 8.42,
      "C2 k=5/4: u_end* = %.5f in (0.250, %.4f), A* = %.4f in (8.38, 8.42)" % (u54, hi_u, A54))
chain = res[1.25][1] < res[1.5][1] < res[2.0][1] < res[3.0][1] < 0.75
check(chain and abs(res[2.0][1] - 1 / 3) < 1e-9,
      "C3 chain u_end(5/4) < u_end(3/2) < u_end(2)=1/3 < u_end(3) < 3/4")
g = math.log(1 / res[1.25][1]) / math.log(3)
factor = 1.30 if MUT == 4 else 1.25
check(g > factor, "C4 fluence of k=5/4 over k=2 = %.4f > %.2f" % (g, factor))

# ---------- D. identities and scenario 1 ----------
print("== D. identities")
okD = True
for w in [Fr(i, 7) for i in range(-14, 22)]:
    okD &= 1 - (2 * w - w * w) == (w - 1) ** 2
    okD &= 2 - (3 * w - w ** 3) == (w - 1) ** 2 * (w + 2)
    for A_, D_ in ((Fr(3), Fr(2)), (Fr(7, 2), Fr(5, 2))):
        r_ = A_ - D_
        okD &= r_ * w * w - (A_ * w * w - D_ * w) == D_ * w * (1 - w)
check(okD, "D1 peak identities for k=2,3 and the k=1/2 deficit identity on 36 rational points")
inv = []
for (A_, D_, kk) in ((Fr(3), Fr(2), Fr(1, 2)), (Fr(27, 8), Fr(1), Fr(2, 3)), (Fr(3), Fr(2), Fr(8, 9))):
    e = 1 / (1 - kk)              # integer here
    u0 = (D_ / A_) ** int(e)
    val = float(A_) * float(u0) - float(D_) * float(u0) ** float(kk)
    inv.append((A_, D_, kk, u0, abs(val) < 1e-12))
for row in inv:
    print("   A=%s D=%s k=%s: zero of N at u=%s (%s)" % row)
check(all(x[4] for x in inv) and inv[0][3] == Fr(4, 9) and inv[1][3] == Fr(512, 19683)
      and inv[2][3] == Fr(512, 19683),
      "D2 type-inversion points: 4/9 (A=3,D=2,k=1/2); 512/19683 for (A=27/8,D=1,k=2/3) and for (A=3,D=2,k=8/9)")
okT = True
for kk in (Fr(5, 4), Fr(3, 2), Fr(2), Fr(3), Fr(7, 3)):
    At = kk / (kk - 1)
    for A_ in (At - Fr(1, 100), At + Fr(1, 100)):
        D_ = A_ - 1
        okT &= ((kk > A_ / D_) == (A_ > At))
check(okT, "D3 with N(0)=1 (Eq. 3.1), scenario 4 (k > A/D) holds exactly when A > k/(k-1)")

# ---------- E. comparison with the paper's own numbers (information) ----------
print("== E. information: paper Fig. 2(b) statement (PDF p. 5) in this model")
cA = 2e-16
ue = math.exp(-cA * 4e15)
sg = (1 - ue) / (1 + ue)
print("   field held to 4e15 n/cm2 at c_A=2e-16, k=2 corresponds to u_end=%.4f, r=%.4f in this model" % (ue, 1 - sg * sg))
print("   paper Table 1 (TCAD, vs carbonated standard): k=2 -> 1.64, k=1.25 -> 2.57")

print("== summary")
if FAILS:
    print("FAILED: %d" % len(FAILS))
    sys.exit(1)
print("ALL PASS")
sys.exit(0)
