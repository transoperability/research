#!/usr/bin/env python3
"""Independent exact check of quartic-gauge-coupling bounds for gamma gamma -> W W
(Guo, Wang, Yang, arXiv:2612.26827v1; equation and table numbers as in the PDF).

1. Partial-wave bounds, Eqs. (2.3)-(2.6): project every high-energy amplitude of Table 2
   onto Wigner functions with exact rational polynomial integration, impose |T^J| <= 2 and
   recover all thirteen prefactors 128, 512, 64, 256, 128, 256, 1024 (M) and 8, 24, 32 (T).
   Bounds are compared squared, so the sqrt(2) and sqrt(6) factors stay exact.
2. The J = 0 linear forms of the two equal-helicity photon channels and the J = 2 / J = 0
   ratio of partial amplitudes for the alpha_4 coupling.
3. The coefficient degeneracies implied by the vertex couplings (alpha_0 .. alpha_4) against
   the 10 TeV threshold endpoints of Table 8, using s_W^2 = 0.2337.
4. The positivity wedge, Eq. (5.3), on the level set C_M1 - C_M7/2 = c (exact LP endpoints),
   and the 3 TeV values 4.893 and 19.57 quoted on p.24.
5. The 10 TeV T_1 one-sided and two-sided gains (Tables 8, 11) and the interference bracket.
Standard library only; exact Fractions. Exit 0 iff all pass. --mutate k breaks one input.
"""

import sys
from fractions import Fraction as F

MUT = 0


# ---- polynomials in x = cos(theta), dict power -> Fraction
def pmul(a, b):
    out = {}
    for i, u in a.items():
        for j, v in b.items():
            out[i + j] = out.get(i + j, 0) + u * v
    return out


def padd(a, b, cb=1):
    out = dict(a)
    for j, v in b.items():
        out[j] = out.get(j, 0) + cb * v
    return out


def pint(a):
    # integral over x in [-1, 1]
    return sum(v * (F(2, k + 1) if k % 2 == 0 else 0) for k, v in a.items())


ONE = {0: F(1)}
HALF_PLUS = {0: F(1, 2), 1: F(1, 2)}    # cos^2(theta/2)
HALF_MINUS = {0: F(1, 2), 1: F(-1, 2)}  # sin^2(theta/2)
COS4H = pmul(HALF_PLUS, HALF_PLUS)
SIN4H = pmul(HALF_MINUS, HALF_MINUS)
COS2T_PLUS3_OVER4 = {0: F(1, 2), 2: F(1, 2)}  # (cos 2theta + 3)/4 = (x^2 + 1)/2
SIN2 = {0: F(1), 2: F(-1)}

# Wigner functions: (polynomial, squared extra factor) -- d^2_{20} = sqrt(6)/4 (1 - x^2)
D = {
    (0, 0, 0): (ONE, F(1)),
    (2, 0, 0): ({0: F(-1, 2), 2: F(3, 2)}, F(1)),
    (2, 2, 2): (COS4H, F(1)),
    (2, 2, -2): (SIN4H, F(1)),
    (2, 2, 0): (SIN2, F(6, 16)),
}

# channels: (alpha index, amplitude polynomial per unit alpha, lambda, lambda', delta)
# from Table 2 (p.6); lambda = l1 - l2, lambda' = l3 - l4
CHANNELS = [
    (0, ONE, 0, 0, 1),                                # ++00
    (1, {0: F(1, 4)}, 0, 0, 1),                       # ++00
    (1, {0: F(1, 8), 2: F(-1, 8)}, 2, 0, 0),          # +-00, sin^2 / 8
    (2, {0: F(2)}, 0, 0, 1), (2, {0: F(2)}, 0, 0, 1),  # ++++, ++--
    (3, {0: F(1, 2)}, 0, 0, 1), (3, {0: F(1, 2)}, 0, 0, 1),
    (3, {k: v / 2 for k, v in COS4H.items()}, 2, 2, 0),
    (3, {k: v / 2 for k, v in SIN4H.items()}, 2, -2, 0),
    (4, COS2T_PLUS3_OVER4, 0, 0, 1),                  # ++--
    (4, COS4H, 2, 2, 0), (4, SIN4H, 2, -2, 0),
]


def alpha_bound_sq():
    """Squared bound on |alpha_a| in units (sqrt(2) pi)^2, min over channels and J.
    T^J = 1/(16 pi sqrt(1+delta)) * int d^J m dx; |T| <= 2  =>
    |alpha| <= 32 pi sqrt(1+delta) / |I|,  squared / (2 pi^2) = 512 (1+delta) / I^2."""
    best = {}
    for a, m, lam, lamp, delta in CHANNELS:
        for J in (0, 2):
            key = (J, lam, lamp)
            if key not in D:
                continue
            poly, extra = D[key]
            I = pint(pmul(poly, m))
            if I == 0:
                continue
            I2 = I * I * extra
            b2 = F(512) * (1 + delta) / I2
            if a not in best or b2 < best[a]:
                best[a] = b2
    return best


def main():
    global MUT
    if len(sys.argv) == 3 and sys.argv[1] == "--mutate":
        MUT = int(sys.argv[2])
    res = []

    # 1. prefactors. C = alpha / coefficient; M: alpha = e^2 v^2 / 8 * k * (c/s)^p * C
    b2 = alpha_bound_sq()
    # (alpha index, |k|, power p of c/s); paper prefactor K and its (s/c) power
    M_ops = {"M0": (0, F(1), 0), "M1": (1, F(1), 0), "M2": (0, F(2), 2), "M3": (1, F(2), 2),
             "M4": (0, F(1), 1), "M5": (1, F(2), 1), "M7": (1, F(1, 2), 0)}
    paper_M = {"M0": 128, "M1": 512, "M2": 64, "M3": 256, "M4": 128, "M5": 256, "M7": 1024}
    T_ops = {"T0": 2, "T1": 4, "T2": 3, "T5": 2, "T6": 4, "T7": 3}
    paper_T = {"T0": 8, "T1": 24, "T2": 32, "T5": 8, "T6": 24, "T7": 32}
    if MUT == 1:
        paper_M["M1"] = 256
    ok = True
    for name, (a, k, p) in M_ops.items():
        # |C| <= 8 / (e^2 v^2) * bound_alpha / k * (s/c)^p ; compare K^2 = (8 / k)^2 * b2
        K2 = (F(8) / k) ** 2 * b2[a]
        if K2 != paper_M[name] ** 2:
            ok = False
            print("  %s: K^2 = %s, paper %d^2" % (name, K2, paper_M[name]))
    for name, a in T_ops.items():
        if b2[a] != paper_T[name] ** 2:
            ok = False
            print("  %s: K^2 = %s, paper %d^2" % (name, b2[a], paper_T[name]))
    res.append((ok, "all 13 partial-wave prefactors of Eqs. (2.5)-(2.6) recovered from Table 2"))

    # 2. J = 0 linear forms (x 3 * 16 sqrt2 pi) and J=2/J=0 ratio for alpha_4
    f_pppp = [3 * pint({0: F(2)}), 3 * pint({0: F(1, 2)}), 0]
    f_ppmm = [3 * pint({0: F(2)}), 3 * pint({0: F(1, 2)}), 3 * pint(COS2T_PLUS3_OVER4)]
    print("  J=0 forms: ++++ -> %s ; ++-- -> %s (coefficients of a2, a3, a4)" % (f_pppp, f_ppmm))
    blind = (-1, 4, 0)
    ok = (f_pppp == [12, 3, 0] and f_ppmm == [12, 3, 4]
          and sum(c * v for c, v in zip(f_ppmm, blind)) == 0
          and sum(c * v for c, v in zip(f_pppp, blind)) == 0)
    res.append((ok, "J=0 forms are 12a2+3a3 (++++) and 12a2+3a3+4a4 (++--); (-1,4,0) is J=0-blind"))
    # |T^2(+-+-)| / |T^0(++--)| for alpha_4, squared
    I0 = pint(COS2T_PLUS3_OVER4)
    I2 = pint(pmul(COS4H, COS4H))
    ratio2 = (I2 * I2 / 1) / (I0 * I0 / 2)
    print("  alpha_4: int d^0 m = %s, int d^2_22 m = %s, (T^2/T^0)^2 = %s" % (I0, I2, ratio2))
    res.append((ratio2 == F(9, 50), "alpha_4 squared ratio T^2(+-+-)/T^0(++--) = 9/50 under Eq. (2.3)"))

    # 3. degeneracies against Table 8 (10 TeV, cuts and BDT endpoints, three columns)
    sw2 = F(2337, 10000) if MUT != 2 else F(2400, 10000)
    cw2 = 1 - sw2
    tab = {
        "M0": [-44.99, 44.36, -55.19, 54.56, -71.06, 70.46, -29.72, 29.84, -36.63, 36.76, -47.88, 48.01],
        "M2": [-6.86, 6.764, -8.415, 8.319, -10.84, 10.74, -4.531, 4.55, -5.586, 5.605, -7.301, 7.321],
        "M4": [-24.83, 24.51, -30.46, 30.14, -39.23, 38.93, -16.4, 16.49, -20.22, 20.31, -26.43, 26.53],
        "M1": [-165.3, 162.3, -202.7, 199.7, -262.1, 259.3, -112.2, 108.1, -137.8, 133.7, -179.4, 175.3],
        "M3": [-25.2, 24.75, -30.9, 30.45, -39.96, 39.54, -17.11, 16.48, -21.01, 20.38, -27.36, 26.73],
        "M5": [-44.64, 45.82, -54.96, 56.14, -71.42, 72.54, -29.71, 31.13, -36.78, 38.19, -48.26, 49.68],
        "M7": [-324.6, 330.5, -399.4, 405.3, -518.6, 524.2, -216.2, 224.4, -267.3, 275.6, -350.5, 358.8],
    }
    # expected ratio C_other / C_ref (squared to avoid sqrt), with sign
    ratio_sq = {"M2": (F(1), (sw2 / (2 * cw2)) ** 2), "M4": (F(1), sw2 / cw2),
                "M3": (F(1), (sw2 / (2 * cw2)) ** 2), "M5": (F(-1), sw2 / (4 * cw2)), "M7": (F(-1), F(4))}
    ref = {"M2": "M0", "M4": "M0", "M3": "M1", "M5": "M1", "M7": "M1"}
    ok = True
    worst = 0.0
    for name, (sgn, r2) in ratio_sq.items():
        base = tab[ref[name]]
        vals = tab[name]
        if sgn < 0:  # sign flip: endpoints swap
            pairs = [(base[i], vals[i + 1] if i % 2 == 0 else vals[i - 1]) for i in range(12)]
        else:
            pairs = list(zip(base, vals))
        for b, v in pairs:
            if (b > 0) == (v > 0) and sgn < 0:
                ok = False
            pred = (float(r2) ** 0.5) * abs(b)
            rel = abs(abs(v) - pred) / pred
            worst = max(worst, rel)
    ok = ok and worst < 0.02
    print("  worst relative deviation from the vertex-coupling ratios: %.4f" % worst)
    res.append((ok, "M0:M2:M4 and M1:M3:M5:M7 endpoints of Table 8 follow the alpha_0 / alpha_1 ratios"))

    # 4. positivity wedge on the level set C_M1 - C_M7/2 = c
    c = F(9785, 1000)
    # constraints C_M1 >= 0, -2 C_M1 <= C_M7 <= C_M1, C_M7 = 2 (C_M1 - c)
    lo = c / 2  # from -2 M1 <= 2 M1 - 2c
    hi = 2 * c  # from 2 M1 - 2c <= M1
    if MUT == 3:
        hi = 3 * c
    vertices_ok = all(-2 * m1 <= 2 * (m1 - c) <= m1 for m1 in (lo, hi))
    outside = not (-2 * (lo - F(1, 1000)) <= 2 * (lo - F(1, 1000) - c)) and not (2 * (hi + F(1, 1000) - c) <= hi + F(1, 1000))
    ok = vertices_ok and outside and round(float(lo), 3) == 4.893 and round(float(hi), 2) == 19.57
    res.append((ok, "Eq. (5.3) on C_eff = 9.785: C_M1 in [c/2, 2c] = [4.8925, 19.57], C_M7 in [-c, 2c]"))

    # 5. 10 TeV T_1 gains and bracket
    cut_p, bdt_p = F(106, 100), F(6249, 10000)
    cut_m, bdt_m = F(2217, 1000), F(1752, 1000)
    R2p = 1 - bdt_p / cut_p
    R2 = 1 - (bdt_m + bdt_p) / (cut_m + cut_p)
    D1, D2 = F(5549, 100), F(2596, 100)
    lin = 1 - D2 / D1
    # quadratic end 1 - sqrt(D2/D1): compare (1 - R)^2 with D2/D1
    inside = (1 - R2p) ** 2 < D2 / D1 if MUT != 4 else (1 - R2p) ** 2 > D2 / D1
    inside = inside and R2p < lin
    # implied a, b per selection from the interference shares of Table 9 (53.2 %, 64.3 %)
    a_cut = F(532, 1000) * D1 / cut_p
    a_bdt = F(643, 1000) * D2 / bdt_p
    b_cut = F(468, 1000) * D1 / cut_p ** 2
    b_bdt = F(357, 1000) * D2 / bdt_p ** 2
    print("  T1 10 TeV: R2+ = %.4f, R2 = %.4f, bracket (%.4f, %.4f); implied a %.2f/%.2f, b %.2f/%.2f (cuts/BDT)"
          % (float(R2p), float(R2), 1 - float(D2 / D1) ** 0.5, float(lin), float(a_cut), float(a_bdt), float(b_cut), float(b_bdt)))
    ok = inside and round(float(R2p) * 100, 1) == 41.0 and round(float(R2) * 100, 1) == 27.5
    res.append((ok, "T1 at 10 TeV: R2+ = 41.0 %, R2 = 27.5 %, R2+ inside the same-(a,b) bracket"))

    fails = [m for ok, m in res if not ok]
    for ok, m in res:
        print(("PASS " if ok else "FAIL ") + m)
    print("RESULT %d/%d PASS" % (len(res) - len(fails), len(res)))
    sys.exit(0 if not fails else 1)


if __name__ == "__main__":
    main()
