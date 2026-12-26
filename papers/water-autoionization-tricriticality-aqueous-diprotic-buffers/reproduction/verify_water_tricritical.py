"""Pure-rational verifier for aqueous diprotic buffer tricritical bifurcation theorems.

Strict pure-rational arithmetic via fractions.Fraction:
- Zero floating-point literals or float() calls
- Zero '/', '//', '%', '|', AugAssign, assert, eval, exec, compile, getattr, __import__
- Byte-identical stdout under `python3 -I -S -B -W error` and `python3 -I -S -B -O -W error`
- Strict CLI handling: `--negative` and unknown flags exit with status 2
"""

from fractions import Fraction
import sys


def frac(num, den=1):
    return Fraction(num, den)


def inv_frac(x):
    if x == 0:
        sys.stdout.write("FAIL zero reciprocal\n")
        sys.exit(1)
    return Fraction(x.denominator, x.numerator)


def div_frac(a, b):
    return a * inv_frac(b)


def check(cond, msg):
    if not cond:
        sys.stdout.write("FAIL " + msg + "\n")
        sys.exit(1)


def B_val(s, a, g):
    """B(s; a, g) = g*(a*s + 4)/(s + a)^2 + s."""
    den = (s + a) * (s + a)
    return g * div_frac(a * s + frac(4), den) + s


def Bp_val(s, a, g):
    """B'(s; a, g) = 1 - g*(a*s + 8 - a^2)/(s + a)^3."""
    den = (s + a) * (s + a) * (s + a)
    return frac(1) - g * div_frac(a * s + frac(8) - a * a, den)


def Bpp_val(s, a, g):
    """B''(s; a, g) = 2*g*(a*s - 2*a^2 + 12)/(s + a)^4."""
    den = (s + a) * (s + a) * (s + a) * (s + a)
    return frac(2) * g * div_frac(a * s - frac(2) * a * a + frac(12), den)


def gamma_c(a):
    """Critical dilution curve gamma_c(a) = (a + 2)^2 / (4 - a) on (0, 4)."""
    return div_frac((a + frac(2)) * (a + frac(2)), frac(4) - a)


def gamma_fold(a):
    """Saddle-node fold curve gamma_fold(a) = 27*(a^2 - 4)^2 / a^3 on [3, inf)."""
    t = a * a - frac(4)
    return div_frac(frac(27) * t * t, a * a * a)


def s_fold(a):
    """Fold location s_fold(a) = 2*a - 12/a."""
    return frac(2) * a - div_frac(frac(12), a)


def gate1_pitchfork_and_floor():
    """Theorem 1: Exact s-reduction, midpoint pitchfork gamma_c(a), universal dilution floor."""
    checks = 0
    # 1a. Verify exact s = u + 1/u reduction on rational u > 0
    for a in [frac(1, 2), frac(1), frac(2), frac(3), frac(7, 2), frac(5)]:
        for u in [frac(1, 3), frac(1, 2), frac(1), frac(2), frac(4)]:
            s = u + inv_frac(u)
            num_u = a * u * (u * u + div_frac(frac(4), a) * u + frac(1))
            den_u = (u * u + a * u + frac(1)) * (u * u + a * u + frac(1))
            phi_u = div_frac(num_u, den_u)
            phi_s = div_frac(a * s + frac(4), (s + a) * (s + a))
            check(phi_u == phi_s, "exact s-reduction of Phi_2")
            checks = checks + 1

    # 1b. Midpoint derivative B'(2) = 1 - g*(4-a)/(a+2)^2 and pitchfork curve gamma_c(a)
    for num in range(1, 20):
        a = frac(num, 5)  # 0.2 to 3.8
        gc = gamma_c(a)
        check(Bp_val(frac(2), a, gc) == 0, "B'(2) = 0 on gamma_c")
        check(Bp_val(frac(2), a, gc - frac(1, 10)) > 0, "midpoint min below gamma_c")
        check(Bp_val(frac(2), a, gc + frac(1, 10)) < 0, "midpoint max above gamma_c")
        check(gc > frac(1), "strictly above universal floor 1")
        dgc = div_frac((a + frac(2)) * (frac(10) - a), (frac(4) - a) * (frac(4) - a))
        check(dgc > 0, "gamma_c strictly increasing")
        checks = checks + 5

    # 1c. Exact monoprotic benchmark at a = 2 (r = 4): Phi_2(s) = 2/(s+2), gamma_c(2) = 8
    check(gamma_c(frac(2)) == frac(8), "a=2 gives gamma_c = 8 (16 per proton)")
    checks = checks + 1
    for s in [frac(2), frac(5, 2), frac(4), frac(10)]:
        check(
            div_frac(frac(2) * s + frac(4), (s + frac(2)) * (s + frac(2)))
            == div_frac(frac(2), s + frac(2)),
            "a=2 monoprotic collapse",
        )
        checks = checks + 1

    # 1d. Cooperative limit a = 0: B(s) = 4g/s^2 + s, B'(2) = 1 - g = 0 at g = 1
    check(Bp_val(frac(2), frac(0), frac(1)) == 0, "universal floor g=1 at a=0")
    checks = checks + 1
    # Negative control: a >= 4 always has B'(2) >= 1 > 0 for all g > 0
    for a in [frac(4), frac(9, 2), frac(6), frac(10)]:
        for g in [frac(1), frac(50), frac(1000)]:
            check(Bp_val(frac(2), a, g) >= frac(1), "midpoint always min for a >= 4")
            checks = checks + 1
    return checks


def gate2_fold_perfect_square():
    """Theorem 2: Exact saddle-node fold curve gamma_fold(a) and global perfect-square certificate."""
    checks = 0
    a_grid = [
        frac(3), frac(13, 4), frac(7, 2), frac(15, 4), frac(4),
        frac(9, 2), frac(5), frac(6), frac(8), frac(12),
    ]
    s_grid = [frac(2), frac(5, 2), frac(3), frac(4), frac(5), frac(7), frac(10), frac(20)]

    for a in a_grid:
        sf = s_fold(a)
        gf = gamma_fold(a)
        check(sf >= frac(2), "s_fold >= 2 for a >= 3")
        check(Bp_val(sf, a, gf) == 0, "B'(s_fold) = 0 on fold")
        check(Bpp_val(sf, a, gf) == 0, "B''(s_fold) = 0 on fold")
        dgf = div_frac(
            frac(27) * (a * a - frac(4)) * (a * a + frac(12)),
            a * a * a * a,
        )
        check(dgf > 0, "gamma_fold strictly increasing")
        checks = checks + 4

        for s in s_grid:
            lhs = Bp_val(s, a, gf)
            sq = a * s - frac(2) * a * a + frac(12)
            lin = a * s + frac(7) * a * a - frac(24)
            rhs = div_frac(sq * sq * lin, a * a * a * (a + s) * (a + s) * (a + s))
            check(lhs == rhs, "exact fold perfect-square identity")
            check(lin > 0 and lhs >= 0, "global non-negativity on fold")
            checks = checks + 2

    check(s_fold(frac(4)) == frac(5) and gamma_fold(frac(4)) == frac(243, 4), "a=4 witness")
    check(s_fold(frac(6)) == frac(10) and gamma_fold(frac(6)) == frac(128), "a=6 witness")
    checks = checks + 2
    return checks


def gate3_tricritical_and_c1_jump():
    """Theorem 3: Exact rational tricritical point (a=3, g=25), sextic minimum, C1 smoothness & C2 jump."""
    checks = 0
    a3 = frac(3)
    g25 = frac(25)
    check(gamma_c(a3) == g25 and gamma_fold(a3) == g25, "tricritical intersection (3, 25)")
    check(s_fold(a3) == frac(2), "s_fold(3) = 2")
    check(Bp_val(frac(2), a3, g25) == 0, "B'(2) = 0 at tricritical")
    check(Bpp_val(frac(2), a3, g25) == 0, "B''(2) = 0 at tricritical")
    check(B_val(frac(2), a3, g25) == frac(12), "B(2; 3, 25) = 12")

    bppp_tri = div_frac(frac(2) * g25 * a3, frac(5) * frac(5) * frac(5) * frac(5))
    check(bppp_tri == frac(6, 25), "B'''(2; 3, 25) = 6/25")
    check(div_frac(bppp_tri, frac(6)) == frac(1, 25), "sextic coefficient 1/25")
    checks = checks + 7

    for num in range(20, 100, 4):
        s = frac(num, 10)
        lhs = Bp_val(s, a3, g25)
        rhs = div_frac(
            (s - frac(2)) * (s - frac(2)) * (s + frac(13)),
            (s + frac(3)) * (s + frac(3)) * (s + frac(3)),
        )
        check(lhs == rhs and lhs >= 0, "tricritical global SOS certificate")
        checks = checks + 1

    dgc3 = div_frac((a3 + frac(2)) * (frac(10) - a3), (frac(4) - a3) * (frac(4) - a3))
    dgf3 = div_frac(frac(27) * (a3 * a3 - frac(4)) * (a3 * a3 + frac(12)), a3 * a3 * a3 * a3)
    check(dgc3 == frac(35) and dgf3 == frac(35), "C1 smoothness slope 35 at a=3")

    ddgc3 = div_frac(frac(72), (frac(4) - a3) * (frac(4) - a3) * (frac(4) - a3))
    ddgf3 = div_frac(frac(432) * (frac(12) - a3 * a3), a3 * a3 * a3 * a3 * a3)
    check(ddgc3 == frac(72) and ddgf3 == frac(16, 3), "exact second derivatives at a=3")
    check(ddgc3 - ddgf3 == frac(200, 3), "exact curvature jump 200/3")
    checks = checks + 3

    for a in [frac(1), frac(2), frac(5, 2)]:
        check(Bpp_val(frac(2), a, gamma_c(a)) > 0, "supercritical quartic min for a < 3")
        checks = checks + 1
    for a in [frac(13, 4), frac(7, 2), frac(15, 4)]:
        check(Bpp_val(frac(2), a, gamma_c(a)) < 0, "subcritical quartic max for 3 < a < 4")
        checks = checks + 1

    return checks


def gate4_water_induced_twin_peaks():
    """Theorem 4: Exact separation identity, Phase III witnesses, and Phase I/II boundary partition."""
    checks = 0
    # 4a. Exact factored separation gamma_c(a) - gamma_fold(a) = 4*(a-3)^2*(a+2)^2*(7a-12)/(a^3*(4-a))
    for num in range(31, 40):
        a = frac(num, 10)  # 3.1 to 3.9
        diff_direct = gamma_c(a) - gamma_fold(a)
        diff_fact = div_frac(
            frac(4) * (a - frac(3)) * (a - frac(3)) * (a + frac(2)) * (a + frac(2)) * (frac(7) * a - frac(12)),
            a * a * a * (frac(4) - a),
        )
        check(diff_direct == diff_fact and diff_direct > 0, "exact Phase III window separation")
        g_mid = div_frac(gamma_fold(a) + gamma_c(a), frac(2))
        check(Bp_val(frac(2), a, g_mid) > 0, "Phase III midpoint local min")
        check(Bp_val(s_fold(a), a, g_mid) < 0, "Phase III twin peak bracket")
        check(Bp_val(frac(50), a, g_mid) > 0, "Phase III outer water wall")
        checks = checks + 4

    # 4b. Explicit Table 1 rational witnesses
    a1 = frac(7, 2)
    check(gamma_fold(a1) == frac(29403, 686) and gamma_c(a1) == frac(121, 2), "a=7/2 thresholds")
    check(Bp_val(frac(2), a1, frac(50)) == frac(21, 121), "a=7/2 g=50 B'(2) = 21/121 > 0")
    check(Bp_val(s_fold(a1), a1, frac(50)) == frac(-4897, 29403), "a=7/2 g=50 B'(25/7) < 0")
    check(Bp_val(frac(10), a1, frac(50)) == frac(2461, 6561), "a=7/2 g=50 outer water wall > 0")

    a2 = frac(15, 4)
    check(s_fold(a2) == frac(43, 10), "a=15/4 s_fold = 43/10")
    check(gamma_fold(a2) == frac(25921, 500) and gamma_c(a2) == frac(529, 4), "a=15/4 thresholds")
    check(Bp_val(frac(2), a2, frac(65)) > 0, "a=15/4 g=65 midpoint min")
    check(Bp_val(s_fold(a2), a2, frac(65)) < 0, "a=15/4 g=65 twin peak bracket")
    check(Bp_val(frac(12), a2, frac(65)) > 0, "a=15/4 g=65 outer water wall")

    # Witness 3: Phase I negative control at a = 15/4, g = 40 < gamma_fold
    for s in [frac(2), frac(3), frac(43, 10), frac(6), frac(10)]:
        check(Bp_val(s, a2, frac(40)) > 0, "Phase I strictly U-shaped")
        checks = checks + 1

    # Witness 4: Phase II single-peak + water-wall at a = 15/4, g = 145 > gamma_c
    check(Bp_val(frac(2), a2, frac(145)) < 0, "Phase II central max")
    check(Bp_val(frac(20), a2, frac(145)) > 0, "Phase II outer water wall")
    checks = checks + 11

    # 4c. Exact Phase I / Phase II boundary partition along gamma = gamma_c(a):
    # (i) At a = 2, gamma = gamma_c(2) = 8: B'(s) = (s-2)(s+6)/(s+2)^2 >= 0, B(2) = 6 < 31/5 = B(3) -> Phase I
    check(B_val(frac(2), frac(2), frac(8)) == frac(6), "a=2 g=8 B(2) = 6")
    check(B_val(frac(3), frac(2), frac(8)) == frac(31, 5), "a=2 g=8 B(3) = 31/5")
    check(B_val(frac(2), frac(2), frac(8)) < B_val(frac(3), frac(2), frac(8)), "a=2 g=8 midpoint is global min")
    checks = checks + 3
    for s in [frac(2), frac(5, 2), frac(3), frac(4), frac(6), frac(10)]:
        lhs = Bp_val(s, frac(2), frac(8))
        rhs = div_frac((s - frac(2)) * (s + frac(6)), (s + frac(2)) * (s + frac(2)))
        check(lhs == rhs and lhs >= 0, "a=2 g=8 exact factored B'(s) >= 0")
        checks = checks + 1

    # (ii) For 0 < a <= 3 on gamma = gamma_c(a): B'(2) = 0 and B'(s) > 0 for all s > 2 (Phase I)
    for a in [frac(1, 2), frac(1), frac(3, 2), frac(2), frac(5, 2), frac(3)]:
        gc = gamma_c(a)
        check(Bp_val(frac(2), a, gc) == 0, "0<a<=3 gamma=gamma_c B'(2)=0")
        checks = checks + 1
        for s in [frac(21, 10), frac(3), frac(5)]:
            check(Bp_val(s, a, gc) > 0, "0<a<=3 gamma=gamma_c B'(s)>0 (Phase I)")
            checks = checks + 1

    # (iii) For 3 < a < 4 on gamma = gamma_c(a): B'(2)=0, B''(2)<0, B'(s_fold)<0, B'(50)>0 (Phase II)
    for a in [frac(13, 4), frac(7, 2), frac(15, 4)]:
        gc = gamma_c(a)
        check(Bp_val(frac(2), a, gc) == 0, "3<a<4 gamma=gamma_c B'(2)=0")
        check(Bpp_val(frac(2), a, gc) < 0, "3<a<4 gamma=gamma_c quartic central max")
        check(Bp_val(s_fold(a), a, gc) < 0, "3<a<4 gamma=gamma_c negative slope past midpoint")
        check(Bp_val(frac(50), a, gc) > 0, "3<a<4 gamma=gamma_c outer water wall")
        checks = checks + 4

    return checks


def run_negative_control():
    """Deliberate false-claim test: falsely asserting a=2, gamma=8 has a peak (B'(3) < 0)."""
    val = Bp_val(frac(3), frac(2), frac(8))
    if val < 0:
        sys.stdout.write("UNEXPECTED PASS\n")
        sys.exit(0)
    sys.stderr.write(
        "NEGATIVE_CONTROL_DETECTED: a=2, gamma=8 has B'(3)="
        + str(val)
        + " > 0 (Phase I, not Phase II)\n"
    )
    sys.exit(2)


def main():
    args = sys.argv[1:]
    if len(args) == 1 and args[0] == "--negative":
        run_negative_control()
    if len(args) > 0:
        sys.stderr.write("ERROR: unknown arguments: " + " ".join(args) + "\n")
        sys.exit(2)

    g1 = gate1_pitchfork_and_floor()
    g2 = gate2_fold_perfect_square()
    g3 = gate3_tricritical_and_c1_jump()
    g4 = gate4_water_induced_twin_peaks()
    total = g1 + g2 + g3 + g4
    sys.stdout.write("GATE1_PASSED " + str(g1) + "\n")
    sys.stdout.write("GATE2_PASSED " + str(g2) + "\n")
    sys.stdout.write("GATE3_PASSED " + str(g3) + "\n")
    sys.stdout.write("GATE4_PASSED " + str(g4) + "\n")
    sys.stdout.write("SUMMARY 4 4 TOTAL_CHECKS " + str(total) + "\n")
    sys.stdout.write("ALL GATES PASSED: 4/4 (pure-rational exact arithmetic)\n")


if __name__ == "__main__":
    main()
