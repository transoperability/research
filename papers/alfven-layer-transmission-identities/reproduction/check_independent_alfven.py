#!/usr/bin/env python3
"""Independent check of the multi-layer Alfven transmission identities.

Usage: python3 -I -B check_independent_alfven.py [--mutate 1|2|3]

Reference model: K.-S. Lee, J. Chae, S. Kang, "A Multi-Layer Model for Alfven
Wave Transmission in the Solar Atmosphere", arXiv:2612.37688v1 (Eqs. 13-28, 35-38),
and J. Chae, K.-S. Lee, ApJ 954, 45 (2023), Eqs. 36-38, 52-53.

Part A uses exact rationals (fractions.Fraction).
Part B rebuilds the paper's own coefficient formulation (Eqs. 19, 21, 23,
25-28) in complex floating point and compares it with the closed-form layer
propagator; tolerance 1e-9 relative.

Matrix convention: a layer propagator in the basis (rho^1/4 v, rho^1/4 b) is
    P = [[A, iB], [iC, D]],  A, B, C, D real,  det P = AD + BC = 1,
    T = 4 / ((A+D)^2 + (B+C)^2),  R = ((D-A)^2 + (B-C)^2) / ((A+D)^2 + (B+C)^2).
Mutations 1-3 inject false claims; each must make the script exit with rc=1.
"""
import math
import sys
import itertools
from fractions import Fraction as Q

MUT = 0
if len(sys.argv) == 3 and sys.argv[1] == "--mutate" and sys.argv[2] in ("1", "2", "3"):
    MUT = int(sys.argv[2])
elif len(sys.argv) != 1:
    sys.stderr.write("usage: python3 -I -B check_independent_alfven.py [--mutate 1|2|3]\n")
    sys.exit(2)

FAILS = []


def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + ((" | " + info) if info else ""))
    if not ok:
        FAILS.append(name)


# ---------------- Part A: exact rational algebra ----------------
def gmul(p, q):
    a1, b1, c1, d1 = p
    a2, b2, c2, d2 = q
    # [[a1, i b1],[i c1, d1]] * [[a2, i b2],[i c2, d2]]
    return (a1 * a2 - b1 * c2, a1 * b2 + b1 * d2, c1 * a2 + d1 * c2, d1 * d2 - c1 * b2)


def gdet(p):
    a, b, c, d = p
    return a * d + b * c


def gTR(p):
    a, b, c, d = p
    den = (a + d) ** 2 + (b + c) ** 2
    return Q(4) / den, ((d - a) ** 2 + (b - c) ** 2) / den


# A1: Poynting identity den - Rnum = 4 det, and det multiplicativity, on a grid
vals = [Q(-3, 2), Q(-1), Q(0), Q(1, 3), Q(2)]
ok1 = True
ok2 = True
grid = list(itertools.product(vals, repeat=4))
for p in grid[::37]:
    a, b, c, d = p
    if ((a + d) ** 2 + (b + c) ** 2) - ((d - a) ** 2 + (b - c) ** 2) != 4 * gdet(p):
        ok1 = False
    for q in grid[::211]:
        if gdet(gmul(p, q)) != gdet(p) * gdet(q):
            ok2 = False
check("A1_poynting_identity_den_minus_Rnum_eq_4det", ok1)
check("A2_det_multiplicative_group_closure", ok2)

# A3: single constant-gradient layer at its cutoff w = |wc|: P = [[1 - s t, -i t], [-i t, 1 + s t]]
ok3 = True
for t in (Q(1, 5), Q(1, 2), Q(1), Q(17, 10), Q(3)):
    for s in (1, -1):
        T, R = gTR((1 - s * t, -t, -t, 1 + s * t))
        ok3 = ok3 and T == 1 / (1 + t * t) and T + R == 1
T17, R17 = gTR((1 - Q(17, 10), -Q(17, 10), -Q(17, 10), 1 + Q(17, 10)))
check("A3_cutoff_single_layer_T_eq_1_over_1_plus_tau2", ok3 and T17 == Q(100, 389) and R17 == Q(289, 389),
      "dtau=17/10: T=%s R=%s" % (T17, R17))

# A4: symmetric tent (rise then fall, equal |wc|, equal dtau) at the common cutoff
ok4 = True
for t in (Q(1, 5), Q(1, 2), Q(1), Q(17, 10), Q(2)):
    up = (1 - t, -t, -t, 1 + t)
    dn = (1 + t, -t, -t, 1 - t)
    T, R = gTR(gmul(dn, up))
    claim = 1 / (1 + 4 * t ** 4)
    if MUT == 2:
        claim = 1 / (1 + 4 * t ** 2)  # false claim
    ok4 = ok4 and T == claim and R == 4 * t ** 4 / (1 + 4 * t ** 4)
check("A4_tent_cutoff_T_eq_1_over_1_plus_4tau4", ok4)


# A5: zero-frequency limit: each layer P_j(0+) = diag(sqrt(v_j/v_j+1), sqrt(v_j+1/v_j));
# T0 depends on endpoints only (= paper Eq. 38 / Velli 1993 Eq. 16) and
# T0 = sech^2(tau_net) >= sech^2(tau_tot), equality iff the profile is monotone.
def sech2_from_exp(e):  # sech^2(x) with e = exp(x)
    return Q(4) / (e + 1 / e) ** 2


roots = [Q(1), Q(3), Q(2), Q(5), Q(4), Q(9)]  # sqrt(vA) = (1,3,2,5,4,9), vA = (1,9,4,25,16,81)
ok5 = True
eq_iff_monotone = True
n_profiles = 0
for perm in itertools.permutations(roots[1:5]):
    prof = [roots[0]] + list(perm) + [roots[5]]
    P = (Q(1), Q(0), Q(0), Q(1))
    etot = Q(1)
    for x, y in zip(prof, prof[1:]):
        P = gmul((x / y, Q(0), Q(0), y / x), P)
        etot *= (y / x) if y > x else (x / y)
    T0, _ = gTR(P)
    v0, vN = prof[0] ** 2, prof[-1] ** 2
    ok5 = ok5 and T0 == 4 * v0 * vN / (v0 + vN) ** 2 and T0 == sech2_from_exp(prof[-1] / prof[0])
    st = sech2_from_exp(etot)
    mono = all(y > x for x, y in zip(prof, prof[1:]))
    ok5 = ok5 and T0 >= st
    eq_iff_monotone = eq_iff_monotone and ((T0 == st) == mono)
    n_profiles += 1
base_T0 = Q(4 * 81) / (82 * 82)
etot_base = Q(3) * Q(3, 2) * Q(5, 2) * Q(5, 4) * Q(9, 4)
claim_gap = base_T0 > sech2_from_exp(etot_base)
if MUT == 1:
    claim_gap = base_T0 == sech2_from_exp(etot_base)  # false claim: T0 = sech^2(tau_tot)
check("A5_zero_freq_endpoint_only_and_sech2_net_ge_sech2_tot", ok5 and eq_iff_monotone and claim_gap
      and base_T0 == Q(81, 1681) and etot_base == Q(2025, 64),
      "profiles=%d, T0=%s, exp(tau_tot)=%s" % (n_profiles, base_T0, etot_base))

# A6: perfect transmission iff A = D and B = C (this convention); witnesses both ways
okp = gTR((Q(3, 5), Q(4, 5), Q(4, 5), Q(3, 5)))[0] == 1 and gdet((Q(3, 5), Q(4, 5), -Q(4, 5), Q(41, 15))) == 1 and gTR((Q(3, 5), Q(4, 5), -Q(4, 5), Q(41, 15)))[0] < 1
check("A6_perfect_transmission_iff_A_eq_D_and_B_eq_C", okp)


# ---------------- Part B: the paper's own formulation (complex floats) ----------------
def cexp(z):
    m = math.exp(z.real)
    return complex(m * math.cos(z.imag), m * math.sin(z.imag))


def mm(X, Y):
    return [[X[0][0] * Y[0][0] + X[0][1] * Y[1][0], X[0][0] * Y[0][1] + X[0][1] * Y[1][1]],
            [X[1][0] * Y[0][0] + X[1][1] * Y[1][0], X[1][0] * Y[0][1] + X[1][1] * Y[1][1]]]


def minv(X):
    d = X[0][0] * X[1][1] - X[0][1] * X[1][0]
    return [[X[1][1] / d, -X[0][1] / d], [-X[1][0] / d, X[0][0] / d]]


def layer(w, wc):
    r = w / abs(wc)
    sig = complex(math.sqrt(r * r - 1), 0) if r > 1 else complex(0, math.sqrt(1 - r * r))  # Eq. 15
    q = wc / (w + sig * abs(wc))  # Eq. 15
    return r, sig, q


def A_mat(sig, q, tau):  # Eq. 19
    e1 = cexp(1j * sig * tau)
    e2 = cexp(-1j * sig * tau)
    return [[(1 + 1j * q) * e1, (1 - 1j * q) * e2], [(-1 + 1j * q) * e1, (1 + 1j * q) * e2]]


def closed_P(w, wc, dtau):  # closed-form layer propagator to be tested
    r, sig, _ = layer(w, wc)
    s = 1 if wc > 0 else -1
    if MUT == 3:
        s = -s  # false claim: wrong gradient sign on the diagonal
    Cc = cexp(1j * sig * dtau)
    Cc = (Cc + 1 / Cc) / 2  # cos(sig*dtau)
    Ss = (cexp(1j * sig * dtau) - cexp(-1j * sig * dtau)) / (2j) / sig  # sin(sig*dtau)/sig
    return [[Cc - s * Ss, -1j * r * Ss], [-1j * r * Ss, Cc + s * Ss]]


def stack(v, L):
    out = []
    tau = 0.0
    for j in range(len(L)):
        wc = 0.5 * (v[j + 1] - v[j]) / L[j]  # Eq. 10
        dt = 0.5 * abs(math.log(v[j + 1] / v[j]))  # Eq. 35
        out.append((wc, tau, tau + dt, dt))
        tau += dt
    return out


def T_paper(v, L, w):
    """Transmission from Eqs. 21, 22, 25-28 with C_in = 1."""
    lay = stack(v, L)
    Mt = [[1, 0], [0, 1]]
    for j in range(len(lay) - 1):
        wc0, _, t1, _ = lay[j]
        wc1 = lay[j + 1][0]
        _, s0, q0 = layer(w, wc0)
        _, s1, q1 = layer(w, wc1)
        Mt = mm(mm(minv(A_mat(s1, q1, t1)), A_mat(s0, q0, t1)), Mt)  # Eq. 21-22
    _, sg0, q0 = layer(w, lay[0][0])
    _, sgN, qN = layer(w, lay[-1][0])
    t0, tN = lay[0][1], lay[-1][2]
    # Eq. 25: e^{i s0 t0} C0 - i q0 e^{-i s0 t0} D0 = 1
    r1 = (cexp(1j * sg0 * t0), -1j * q0 * cexp(-1j * sg0 * t0))
    # Eq. 26 applied to (C_N-1, D_N-1) = Mt (C0, D0)
    a2, b2 = 1j * qN * cexp(1j * sgN * tN), cexp(-1j * sgN * tN)
    r2 = (a2 * Mt[0][0] + b2 * Mt[1][0], a2 * Mt[0][1] + b2 * Mt[1][1])
    det = r1[0] * r2[1] - r1[1] * r2[0]
    C0, D0 = r2[1] / det, -r2[0] / det
    CN = Mt[0][0] * C0 + Mt[0][1] * D0
    Cout = (1 - qN * qN) * cexp(1j * sgN * tN) * CN  # Eq. 27
    return abs(Cout) ** 2  # Eq. 28


def T_closed(v, L, w):
    P = [[1, 0], [0, 1]]
    for wc, _, _, dt in stack(v, L):
        P = mm(closed_P(w, wc, dt), P)
    A, B, C, D = P[0][0].real, P[0][1].imag, P[1][0].imag, P[1][1].real
    resid = abs(P[0][0].imag) + abs(P[0][1].real) + abs(P[1][0].real) + abs(P[1][1].imag) + abs(A * D + B * C - 1)
    return 4 / ((A + D) ** 2 + (B + C) ** 2), resid


def close(x, y, tol=1e-9):
    return abs(x - y) <= tol * max(1.0, abs(x), abs(y))


# B1: closed-form P_j equals A_j(tau_j+1) A_j(tau_j)^-1 (Eq. 23), propagating and evanescent, both signs
okb1 = True
for wc, tau0, dt in ((0.7, 0.3, 0.9), (-0.7, 1.1, 0.9), (2.0, 0.0, 1.7), (-1.3, 0.4, 0.25)):
    for w in (0.05, 0.4, 1.9, 3.7):
        if abs(w / abs(wc) - 1) < 1e-3:
            continue
        _, sg, q = layer(w, wc)
        Pe = mm(A_mat(sg, q, tau0 + dt), minv(A_mat(sg, q, tau0)))
        Pc = closed_P(w, wc, dt)
        okb1 = okb1 and all(abs(Pe[i][k] - Pc[i][k]) < 1e-9 * (1 + abs(Pe[i][k])) for i in (0, 1) for k in (0, 1))
check("B1_closed_form_layer_propagator_eq_paper_Eq23", okb1)

# B2: T from the paper's boundary-value formulation equals the closed form 4/((A+D)^2+(B+C)^2)
stacks = [
    ([1.0, 3.0], [1.0]),
    ([1.0, 9.0, 4.0, 25.0], [2.0, 1.5, 3.0]),
    ([5.0, 2.0, 2.5, 30.0, 7.0], [0.7, 1.3, 0.4, 2.2]),
]
okb2 = True
worst = 0.0
for v, L in stacks:
    for w in (0.01, 0.3, 0.77, 1.5, 4.0, 11.0):
        Tp = T_paper(v, L, w)
        Tc, res = T_closed(v, L, w)
        worst = max(worst, abs(Tp - Tc))
        okb2 = okb2 and close(Tp, Tc) and res < 1e-9 and 0 < Tc <= 1 + 1e-12
check("B2_paper_Eqs21_25_28_T_eq_closed_form", okb2, "max |dT| = %.2e" % worst)

# B3: single layer, unified T1 = 1/(1+S^2) equals Chae-Lee (2023) Eq. 38/52 form |(1-q^2)e^{i s t}/(1-q^2 e^{2 i s t})|^2
okb3 = True
for wc, dt in ((1.0, 1.7), (-0.6, 0.8), (2.5, 2.0)):
    for w in (0.1, 0.5, 0.999, 1.001, 2.0, 6.0):
        r, sg, q = layer(w * abs(wc), wc)
        Tcl = abs((1 - q * q) * cexp(1j * sg * dt) / (1 - q * q * cexp(2j * sg * dt))) ** 2
        S = ((cexp(1j * sg * dt) - cexp(-1j * sg * dt)) / (2j) / sg).real
        okb3 = okb3 and close(Tcl, 1 / (1 + S * S))
check("B3_unified_single_layer_eq_Chae_Lee_Eq52", okb3)

# B4: near the cutoff the paper's basis is singular (det A = 2(1-q^2) -> 0) but T is continuous
wc, dt = 1.0, 1.7
dets = []
okb4 = True
for eps in (1e-3, 1e-7, 1e-9):
    for w in (1 - eps, 1 + eps):
        _, sg, q = layer(w, wc)
        dets.append(abs(2 * (1 - q * q)))
        okb4 = okb4 and abs(T_paper([1.0, math.exp(2 * dt)], [(math.exp(2 * dt) - 1) / 2], w) - 100.0 / 389.0) < 1e-3 + 10 * eps ** 0.5
check("B4_cutoff_basis_singular_but_T_continuous", okb4 and min(dets) < 1e-3, "min|det A| = %.1e" % min(dets))

# B5: paper Table 1 tau_tot vs Eq. 38 values (0.035 FAL-C, 0.053 FAL-P): sech^2(tau_tot) matches,
# i.e. the printed numbers are consistent with tau_net = tau_tot (no net-cancelling reversal)
sc = 1 / math.cosh(2.35) ** 2
sp = 1 / math.cosh(2.15) ** 2
check("B5_table1_tau_tot_consistent_with_Eq38_values", abs(sc - 0.035) < 1e-3 and abs(sp - 0.053) < 1e-3,
      "sech^2(2.35)=%.4f sech^2(2.15)=%.4f" % (sc, sp))

print("SUMMARY: %d FAIL" % len(FAILS) if FAILS else "SUMMARY: ALL PASS")
sys.exit(1 if FAILS else 0)
