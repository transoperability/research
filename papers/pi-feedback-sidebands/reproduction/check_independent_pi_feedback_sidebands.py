#!/usr/bin/env python3
"""Independent check of sideband identities for a main cavity under I/Q PI feedback.

Source model: W. Liang, T. He, Q. Luo, W. Li, Z. Bai, G. Feng,
"Mode-zero instability driven by the main cavity with PI feedback in
double-rf systems", arXiv:2612.34019v1, Eqs. (7), (10), (12), (13), Table I.

Part A  exact (Fraction) check of the reduced baseband impedance
        R_L / Z = G - i D(x), x = omega - omega_rf, built as a complex
        quotient (not from the closed forms), against the closed forms for
        the resistive sideband difference, the critical and resonant
        integral gains, the quartic derivative numerator and the
        residual-phase (K_i = 0) difference.
Part B  exact Table I arithmetic (cos^2 phi_s, detuning ratios, Q and
        shunt-impedance ratios, delay-limited gain estimates).
Part C  floating-point comparison of the reduced model with the full
        Eqs. (7), (9)-(13) (averaging, hold, delay, exact Lorentzian,
        exact discrete PI) at the Table I superconducting parameters.
        The loop delay (text p. 5: about 2 us) is taken either as the
        command delay alone (1000 buckets) or as the total including
        averaging (800 + 199 buckets).

Exit status 0 if every check passes, 1 otherwise.
--mutate N (N = 1..4) injects a known error; each must make the run fail.
stdlib only.
"""
import math
import sys
from fractions import Fraction as Fr


def _cexp(z):
    # exp(z) for complex z with math only (same value as cmath.exp)
    z = complex(z)
    r = math.exp(z.real)
    return complex(r * math.cos(z.imag), r * math.sin(z.imag))


def parse_args(argv):
    mut = 0
    i = 0
    while i < len(argv):
        a = argv[i]
        if a == "--mutate" and i + 1 < len(argv) and argv[i + 1] in ("1", "2", "3", "4"):
            mut = int(argv[i + 1])
            i += 2
        else:
            sys.stdout.write("bad argument: " + a + "\n")
            sys.exit(2)
    return mut


MUT = parse_args(sys.argv[1:])
FAILS = []


def check(name, ok, info=""):
    sys.stdout.write(("PASS " if ok else "FAIL ") + name + (" " + info if info else "") + "\n")
    if not ok:
        FAILS.append(name)


# ---------- complex Fraction helpers ----------
def cdiv(a, b):
    (ar, ai), (br, bi) = a, b
    den = br * br + bi * bi
    return ((ar * br + ai * bi) / den, (ai * br - ar * bi) / den)


def re_z(RL, G, D):
    # Z = R_L / (G - i D)
    return cdiv((RL, Fr(0)), (G, -D))[0]


def D_pi(x, dr, sc, Ki, Ts):
    # reduced model, phi = 0: D(x) = (x + dr)/sc - Ki/(x Ts)
    # dr = omega_rf - omega_r (> 0 for the negatively detuned cavity of Table I)
    return (x + dr) / sc - Ki / (x * Ts)


# ---------- Part A ----------
pts = []
for RL in (Fr(1), Fr(4950000), Fr(7, 3)):
    for Kp in (Fr(0), Fr(2), Fr(16), Fr(42)):
        for dr in (Fr(43982), Fr(-3, 2), Fr(5)):
            for (ws, sc, Ts, Ki) in ((Fr(9770), Fr(14275), Fr(4, 10**7), Fr(7, 100)),
                                     (Fr(3, 2), Fr(2), Fr(1, 3), Fr(5, 7)),
                                     (Fr(1), Fr(1), Fr(1), Fr(1, 9))):
                pts.append((RL, Kp, dr, ws, sc, Ts, Ki))

okA1 = True
for (RL, Kp, dr, ws, sc, Ts, Ki) in pts:
    G = 1 + Kp
    Dp = D_pi(ws, dr, sc, Ki, Ts)
    Dm = D_pi(-ws, dr, sc, Ki, Ts)
    lhs = re_z(RL, G, Dp) - re_z(RL, G, Dm)
    num = 4 * RL * G * dr * (Ki * sc - ws * ws * Ts)
    if MUT == 1:
        num = -num
    rhs = num / (sc * sc * ws * Ts * (G * G + Dp * Dp) * (G * G + Dm * Dm))
    if lhs != rhs:
        okA1 = False
check("A1 sideband difference closed form", okA1, "points=" + str(len(pts)))

okA2 = True
for (RL, Kp, dr, ws, sc, Ts, Ki) in pts:
    kc = ws * ws * Ts / sc
    G = 1 + Kp
    d = re_z(RL, G, D_pi(ws, dr, sc, kc, Ts)) - re_z(RL, G, D_pi(-ws, dr, sc, kc, Ts))
    kr = ws * (ws + dr) * Ts / sc
    if d != 0 or D_pi(ws, dr, sc, kr, Ts) != 0:
        okA2 = False
check("A2 K_i,crit zeroes the difference for every K_p, R_L; K_i,res zeroes D(+w_s)", okA2)


def P(G, a, b):
    k = 3 if MUT != 2 else 2
    return a * a * b * b - (a * a + b * b) * G * G - k * G ** 4


okA3 = True
for G in (Fr(1), Fr(3, 2), Fr(10), Fr(7, 3)):
    for a in (Fr(14), Fr(1, 10), Fr(2)):
        for b in (Fr(20), Fr(6), Fr(5, 3)):
            u = (G * G + a * a) * (G * G + b * b)
            du = 2 * G * (G * G + b * b) + 2 * G * (G * G + a * a)
            # derivative of G/u is (u - G du)/u^2
            if u - G * du != P(G, a, b):
                okA3 = False
check("A3 quartic derivative numerator", okA3 and P(1, 14, 20) == 77801 and P(10, 1, 60) == -386500,
      "P(1,14,20)=" + str(P(1, 14, 20)) + " P(10,1,60)=" + str(P(10, 1, 60)))

okA4 = True
for (c, s) in ((Fr(12, 13), Fr(-5, 13)), (Fr(99, 101), Fr(-20, 101)), (Fr(3, 5), Fr(4, 5)), (Fr(1), Fr(0))):
    for (RL, Kp, dr, ws, sc, Ts, Ki) in pts[:12]:
        # K_i = 0 with e^{-i phi} = c - i s: R_L/Z = (1 + c Kp) - i[(x+dr)/sc + s Kp]
        Gp = 1 + c * Kp
        if MUT == 4:
            Gp = 1 + Kp
        Dp = (ws + dr) / sc + s * Kp
        Dm = (-ws + dr) / sc + s * Kp
        lhs = re_z(RL, 1 + c * Kp, Dp) - re_z(RL, 1 + c * Kp, Dm)
        rhs = -4 * RL * Gp * ws * (dr + s * Kp * sc) / (sc * sc * (Gp * Gp + Dp * Dp) * (Gp * Gp + Dm * Dm))
        if lhs != rhs:
            okA4 = False
s_crit = -Fr(1100, 357) / 10
check("A4 residual-phase difference at K_i = 0", okA4 and Fr(-5, 13) < s_crit < Fr(-20, 101),
      "s_crit(Kp=10)=" + str(s_crit))

# ---------- Part B ----------
f_rf = Fr(499800000)
QLsc, QLnc = Fr(110000), Fr(6700)
dfsc, dfnc = Fr(7000), Fr(76900)        # |Delta f_r,mc|, Table I lists -7 and -76.9 kHz
if MUT == 3:
    dfsc = Fr(7000) / 2
tau = Fr(2, 10**6)                      # text p. 5: total loop delay approximately 2 us
cos2 = 1 - (Fr(380000) / Fr(1200000)) ** 2
rsc = 2 * QLsc * dfsc / f_rf
rnc = 2 * QLnc * dfnc / f_rf
RLsc = 45 * QLsc
RLnc = 4 * 120 * QLnc
okB = (cos2 == Fr(3239, 3600) and Fr(5691, 6000) ** 2 < cos2 < Fr(5692, 6000) ** 2
       and rsc == Fr(1100, 357) and rnc == Fr(51523, 24990)
       and QLsc / QLnc == Fr(1100, 67) and RLsc / RLnc == Fr(825, 536))
check("B1 Table I ratios", okB, "dr/sc SC=" + str(rsc) + " NC=" + str(rnc))
k0sc, k0nc = QLsc / (2 * f_rf * tau), QLnc / (2 * f_rf * tau)
k4sc, k4nc = QLsc / (4 * f_rf * tau), QLnc / (4 * f_rf * tau)
check("B2 delay-limited K_p estimates", k0nc == Fr(8375, 2499) and k0sc == Fr(137500, 2499),
      "zero-margin NC=%.3f SC=%.2f ; pi/4-margin NC=%.3f SC=%.2f" % (k0nc, k0sc, k4nc, k4sc))

# ---------- Part C ----------
fr = 499.8e6
wrf = 2 * math.pi * fr
Tb = 1 / fr
Navg = 200
Ts = Navg * Tb
sig = wrf / (2 * 110000)                 # loaded half-bandwidth (SC), = omega_1/2
wr = wrf - 2 * math.pi * 7000            # Table I detuning -7 kHz
alpha, h, V, E0 = 9.4e-5, 800, 1.2e6, 2.2e9
cphi = math.sqrt(3239 / 3600)
ws = (wrf / h) * math.sqrt(h * alpha * V * cphi / (2 * math.pi * E0))
check("C0 omega_1/2 * T_s matches paper p. 13 (5.712e-3)", abs(sig * Ts - 5.712e-3) < 1e-6,
      "%.6e ; f_s=%.1f Hz" % (sig * Ts, ws / (2 * math.pi)))


def z_full(w, Kp, Ki, phi, ndel):
    zol = 1 / (1 + 1j * 110000 * (wr / w - w / wr))           # Eq. (7), R_L = 1
    hav = sum(_cexp(1j * w * j * Tb) for j in range(Navg)) / Navg   # Eq. (9)
    gpi = Kp + Ki / (1 - _cexp(1j * w * Ts))               # Eq. (10)
    teff = hav * hav * gpi * _cexp(1j * w * ndel * Tb) * _cexp(-1j * phi)  # Eq. (12)
    return zol / (1 + teff * zol)                              # Eq. (13)


def asym_full(Kp, Ki, phi, ndel):
    return (z_full(wrf + ws, Kp, Ki, phi, ndel).real - z_full(wrf - ws, Kp, Ki, phi, ndel).real)


def root(f, lo, hi):
    flo = f(lo)
    for _ in range(80):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
    return (lo + hi) / 2


kc_red = ws * ws * Ts / sig
kr_red = ws * (ws + (wrf - wr)) * Ts / sig
sys.stdout.write("INFO reduced K_i,crit=%.5e K_i,res=%.5e (paper Fig. 6 uses K_i=0.015)\n" % (kc_red, kr_red))
okC1 = True
okC2 = True
okC3 = True
for ndel in (1000, 800):
    tau_eff = (ndel + Navg - 1) * Tb        # delay phase of Eq. (12) incl. the two averaging factors
    kp_cut = 1 / (sig * tau_eff)
    vals = {}
    for Kp in (0.0, 2.0, 10.0, 42.0):
        f = lambda k, Kp=Kp: asym_full(Kp, k, 0.0, ndel)
        vals[Kp] = root(f, 1e-6, 0.05) if (f(1e-6) > 0) != (f(0.05) > 0) else None
    corr = {Kp: kc_red * (1 - Kp * sig * tau_eff) for Kp in (2.0, 10.0)}
    sys.stdout.write("INFO delay %d Tb (tau_eff=%.3f us, K_p cut %.1f): full K_i,crit Kp=0 %.5e, Kp=2 %.5e (corr %.5e), "
                     "Kp=10 %.5e (corr %.5e), Kp=42 %s\n"
                     % (ndel, tau_eff * 1e6, kp_cut, vals[0.0], vals[2.0], corr[2.0], vals[10.0], corr[10.0],
                        "no sign change" if vals[42.0] is None else "%.5e" % vals[42.0]))
    if abs(vals[0.0] - kc_red) / kc_red > 0.01:
        okC1 = False
    for Kp in (2.0, 10.0):
        if vals[Kp] is None or abs(vals[Kp] - corr[Kp]) / corr[Kp] > 0.03:
            okC2 = False
    if not (vals[42.0] is None and kp_cut < 42):
        okC2 = False
    sc_full = root(lambda s: asym_full(10.0, 0.0, math.asin(s), ndel), -0.9, -0.01)
    sys.stdout.write("INFO full-model s_crit(Kp=10, Ki=0, delay %d Tb) = %.4f (reduced %.4f)\n"
                     % (ndel, sc_full, float(s_crit)))
    if not (-5 / 13 < sc_full < -20 / 101):
        okC3 = False
check("C1 at K_p = 0 the reduced K_i,crit matches the full model within 1%", okC1)
check("C2 with the loop delay, K_i,crit(K_p) ~ K_i,crit(0)(1 - K_p w_1/2 tau_eff) within 3%, "
      "no sign change at K_p = 42 (reduced-model K_p invariance does not carry over)", okC2)
check("C3 full-model s_crit(K_p = 10) stays inside (-5/13, -20/101)", okC3)

sys.stdout.write("RESULT " + ("ALL PASS" if not FAILS else "FAILED: " + ",".join(FAILS)) + "\n")
sys.exit(0 if not FAILS else 1)
