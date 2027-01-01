"""Exact rational verifier for SELF-24961794-H100 (v1.0.3-rc1).

Pure stdlib: fractions, sys. Zero floats, zero asserts.
Dual-mode identical under `python3 -I -B` and `python3 -O`.
Pass `--negative` to execute the negative control (exits 1).
"""
from fractions import Fraction
import sys


def moments_bmax(a, M, th):
    b = a + 2 * a * a / M
    p2 = th * a / (a + b)
    p3 = (1 - th) * a / (a + M)
    p1 = 1 - p2 - p3
    d = a * p1 + b * p2 + M * p3
    v = a * a * p1 + b * b * p2 + M * M * p3
    g = -a * a * a * p1 + b * b * b * p2 + M * M * M * p3
    return p1, p2, p3, d, v, g


def r_poly(a, d, v, g, M):
    return (
        -M * d * a ** 3
        + d * (2 * v - M * M) * a * a
        + (2 * M * M * v + M * d * v - 2 * v * v - (2 * M - d) * g) * a
        - M * d * (M * v - g)
    )


def dr_dg(a, d, M):
    return M * d - (2 * M - d) * a




def disc_cubic(a3, a2, a1, a0):
    return (
        a2 * a2 * a1 * a1
        - 4 * a3 * a1 ** 3
        - 4 * a2 ** 3 * a0
        - 27 * a3 * a3 * a0 * a0
        + 18 * a3 * a2 * a1 * a0
    )


def check_all(negative=False):
    bmax_cases = [
        (Fraction(1), Fraction(4), Fraction(1, 2)),
        (Fraction(1), Fraction(5), Fraction(1, 3)),
        (Fraction(1), Fraction(6), Fraction(2, 3)),
        (Fraction(2), Fraction(8), Fraction(1, 4)),
        (Fraction(1), Fraction(3), Fraction(3, 5)),
        (Fraction(3), Fraction(10), Fraction(1, 2)),
    ]

    pivot_ok = 0
    vieta_ok = 0
    ivt_ok = 0
    above_ok = 0

    deltas = [Fraction(1, 100), Fraction(1, 10), Fraction(1, 2)]

    for a_max, M, th in bmax_cases:
        p1, p2, p3, d, v, g_max = moments_bmax(a_max, M, th)
        a_star = M * d / (2 * M - d)
        a1_wall = 2 * v / M - M - 2 * a_max
        a1_formula = -M - 2 * a_max * th * (M - 2 * a_max) * (M + a_max) / (M * M)
        dR_dg_val = dr_dg(a_max, d, M)
        dR_dg_formula = -a_max * th * (M - 2 * a_max)

        # 1. Exact pivot independence and ordering 0 < a_* < a_max < M/2
        #    plus pivot uniqueness check at a_* + 1/100
        r_star_wall = r_poly(a_star, d, v, g_max, M)
        r_star_shift = r_poly(a_star, d, v, g_max - Fraction(1, 3), M)
        off_shift = (
            r_poly(a_star + Fraction(1, 100), d, v, g_max - Fraction(1), M)
            - r_poly(a_star + Fraction(1, 100), d, v, g_max, M)
        )
        if (
            0 < a_star < a_max < M / 2
            and r_star_wall == r_star_shift
            and r_star_wall < 0
            and off_shift == (2 * M - d) / 100
            and off_shift != 0
            and dR_dg_val == dR_dg_formula
            and dR_dg_val < 0
        ):
            pivot_ok += 1

        # 2. Exact Vieta negative root a_1(g_max) < -M < 0 and exact factorization
        r_fact_ok = True
        for x in (Fraction(-12), Fraction(-2), Fraction(0), a_star, a_max, M):
            rhs = -M * d * (x - a1_wall) * (x - a_max) ** 2
            if r_poly(x, d, v, g_max, M) != rhs:
                r_fact_ok = False
        if a1_wall == a1_formula and a1_wall < -M < 0 and r_fact_ok:
            vieta_ok += 1

        # 3. Exact IVT sign brackets for all gamma < gamma_max (multiple deltas)
        all_deltas_ok = True
        for dl in deltas:
            g = g_max - dl
            r_a1 = r_poly(a1_wall, d, v, g, M)
            r_as = r_poly(a_star, d, v, g, M)
            r_am = r_poly(a_max, d, v, g, M)
            r_lin = r_poly(a_max, d, v, g_max, M) + dl * ((2 * M - d) * a_max - M * d)
            if not (r_a1 < 0 and r_as < 0 and r_am > 0 and r_am == r_lin):
                all_deltas_ok = False
        if all_deltas_ok:
            ivt_ok += 1

        # 4. Exact signs above gamma_max: R(a1_wall) > 0, and R < 0 at a_*, a_max, M, 10M, 100M
        g_hi = g_max + Fraction(1, 10)
        if (
            r_poly(a1_wall, d, v, g_hi, M) > 0
            and r_poly(a_star, d, v, g_hi, M) < 0
            and r_poly(a_max, d, v, g_hi, M) < 0
            and r_poly(M, d, v, g_hi, M) < 0
            and r_poly(10 * M, d, v, g_hi, M) < 0
            and r_poly(100 * M, d, v, g_hi, M) < 0
        ):
            above_ok += 1

    if negative:
        a_max, M, th = Fraction(1), Fraction(4), Fraction(1, 2)
        _, _, _, d, v, g_max = moments_bmax(a_max, M, th)
        bad_pivot = a_max
        d_shift = r_poly(bad_pivot, d, v, g_max - Fraction(1), M) - r_poly(bad_pivot, d, v, g_max, M)
        print(f"NEGATIVE_TEST_PIVOT shift_at_a_max={d_shift} == 0? {d_shift == 0}")
        return 1 if d_shift != 0 else 0

    # 5. Exact above-wall discriminant converse counterexample:
    #    (M, d, v) = (4, 7/5, 11/4), gamma_max = 51/8, gamma = 83/8
    ce_M, ce_d, ce_v = Fraction(4), Fraction(7, 5), Fraction(11, 4)
    _, _, _, d_chk, v_chk, gmax_ce = moments_bmax(Fraction(1), ce_M, Fraction(1, 2))
    ce_g = Fraction(83, 8)
    ce_a3 = -ce_M * ce_d
    ce_a2 = ce_d * (2 * ce_v - ce_M * ce_M)
    ce_a1_hi = 2 * ce_M * ce_M * ce_v + ce_M * ce_d * ce_v - 2 * ce_v * ce_v - (2 * ce_M - ce_d) * ce_g
    ce_a0_hi = -ce_M * ce_d * (ce_M * ce_v - ce_g)
    ce_a1_w = 2 * ce_M * ce_M * ce_v + ce_M * ce_d * ce_v - 2 * ce_v * ce_v - (2 * ce_M - ce_d) * gmax_ce
    ce_a0_w = -ce_M * ce_d * (ce_M * ce_v - gmax_ce)
    ce_ok = (
        d_chk == ce_d
        and v_chk == ce_v
        and gmax_ce == Fraction(51, 8)
        and disc_cubic(ce_a3, ce_a2, ce_a1_w, ce_a0_w) == 0
        and disc_cubic(ce_a3, ce_a2, ce_a1_hi, ce_a0_hi) == Fraction(63164934, 625)
        and r_poly(Fraction(-4), ce_d, ce_v, ce_g, ce_M) == Fraction(81, 2)
        and r_poly(Fraction(0), ce_d, ce_v, ce_g, ce_M) == Fraction(-7, 2)
        and r_poly(Fraction(1, 2), ce_d, ce_v, ce_g, ce_M) == Fraction(81, 40)
        and r_poly(Fraction(83, 100), ce_d, ce_v, ce_g, ce_M) == Fraction(-987093, 2500000)
    )
    ce_pass = 1 if ce_ok else 0

    n = len(bmax_cases)
    print(f"PIVOT_INDEPENDENCE_CHECKS={pivot_ok}/{n}")
    print(f"VIETA_FACTORIZATION_CHECKS={vieta_ok}/{n}")
    print(f"IVT_BRACKET_CHECKS={ivt_ok}/{n}")
    print(f"ABOVE_WALL_SIGN_CHECKS={above_ok}/{n}")
    print(f"ABOVE_WALL_DISCRIMINANT_COUNTEREXAMPLE={ce_pass}/1")
    total_pass = (
        int(pivot_ok == n)
        + int(vieta_ok == n)
        + int(ivt_ok == n)
        + int(above_ok == n)
        + ce_pass
    )
    print(f"SUMMARY={total_pass}/5")
    return 0 if total_pass == 5 else 1


def main():
    args = sys.argv[1:]
    if args == []:
        return check_all(negative=False)
    if args == ["--negative"]:
        return check_all(negative=True)
    print("USAGE_ERROR: expected no arguments or '--negative'", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
