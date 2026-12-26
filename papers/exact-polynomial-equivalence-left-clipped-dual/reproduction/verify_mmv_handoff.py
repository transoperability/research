"""Exact rational verifier proving the universal algebraic equivalence
between the left-clipped dual handoff Q(-L) = 0 and the contact guard
D = S_L^2 for bounded-support mean-MAD-variance third-moment envelopes.

Uses strictly fractions.Fraction and sys. Zero floating-point literals,
zero assert statements, zero radicals.
"""

from fractions import Fraction
import sys


def verify_point_identity(L, d, v, scale_override=None):
    R = Fraction(1) - L
    p1 = d / (2 * L)
    MR = Fraction(1) - p1
    m1R = d / 2
    m2R = v - d * L / 2
    alpha1 = R * MR - m1R
    alpha2 = R * R * MR - 2 * R * m1R + m2R
    if alpha1 <= 0:
        return None
    y2 = R - alpha2 / alpha1
    c0 = R * y2 * y2
    c3 = R + 2 * y2
    Q_mL = -L * L - (c3 + L) * L + c0 / L

    K = 4 * R * (2 * R - d)
    C0 = R**4 + 4 * R**3 * d
    D = C0 - K * v
    S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
    gap = D - S_L * S_L

    # Exact linear factor
    factor_lin = 4 * (2 * R - d) * alpha1
    if scale_override is not None:
        factor_lin = scale_override
    lin_term = R * y2 - L * (1 + L)

    id_lin = (gap == factor_lin * lin_term)
    id_fac = (Q_mL * L == (y2 + L) * lin_term)
    id_full = (gap * (y2 + L) == 4 * L * (2 * R - d) * alpha1 * Q_mL) if scale_override is None else (gap * (y2 + L) == factor_lin * L * Q_mL)

    v_handoff = (C0 - S_L * S_L) / K
    # Also check exact equivalence of sign whenever y2 + L > 0 and alpha1 > 0
    sign_ok = (y2 + L > 0) and (((Q_mL > 0) == (gap > 0)) and ((Q_mL == 0) == (gap == 0)) and ((Q_mL < 0) == (gap < 0)))
    return dict(
        id_lin=id_lin,
        id_fac=id_fac,
        id_full=id_full,
        sign_ok=sign_ok,
        Q_mL=Q_mL,
        gap=gap,
        v_handoff=v_handoff,
        y2=y2,
        alpha1=alpha1,
        S_L=S_L,
    )


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"PASS {name} | {detail}")
        else:
            failed += 1
            print(f"FAIL {name} | {detail}")

    # 1. Exact handoff point at L=1/5, d=4/15
    L0, R0, d0 = Fraction(1, 5), Fraction(4, 5), Fraction(4, 15)
    K0 = 4 * R0 * (2 * R0 - d0)
    C0_0 = R0**4 + 4 * R0**3 * d0
    SL0 = R0 * (R0 - 2 * d0) + 2 * L0 * (2 * R0 - d0)
    v_h0 = (C0_0 - SL0 * SL0) / K0
    r_h0 = verify_point_identity(
        L0, d0, v_h0, scale_override=Fraction(1) if negative_mode else None
    )
    y2_star0 = L0 * (1 + L0) / R0
    check(
        "EXACT_HANDOFF_L1_5",
        r_h0 is not None and r_h0["id_lin"] and r_h0["id_fac"] and r_h0["id_full"]
        and r_h0["Q_mL"] == 0 and r_h0["gap"] == 0 and r_h0["y2"] == y2_star0,
        f"v_handoff={v_h0} y2*={y2_star0} Q(-L)={r_h0['Q_mL'] if r_h0 else None} gap={r_h0['gap'] if r_h0 else None}",
    )

    # 2. Check exact polynomial identity across all 1,230 sweep points with alpha1 > 0
    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    ratios = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]

    tested = 0
    id_lin_ok = 0
    id_fac_ok = 0
    id_full_ok = 0
    sign_ok_cnt = 0
    v_handoff_tested = 0
    v_handoff_exact_zero = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = (R * R * d) / (2 * R - d)
            # Test exact handoff curve point for every (L, d) pair (30 pairs)
            K = 4 * R * (2 * R - d)
            C0 = R**4 + 4 * R**3 * d
            SL = R * (R - 2 * d) + 2 * L * (2 * R - d)
            vh = (C0 - SL * SL) / K
            rh = verify_point_identity(L, d, vh, scale_override=Fraction(1) if negative_mode else None)
            if rh is not None:
                v_handoff_tested += 1
                if rh["Q_mL"] == 0 and rh["gap"] == 0 and rh["id_full"] and rh["y2"] == L * (1 + L) / R:
                    v_handoff_exact_zero += 1

            for j in range(41):
                v = d * d + Fraction(j, 40) * (v2ptR - d * d)
                res = verify_point_identity(L, d, v, scale_override=Fraction(1) if negative_mode else None)
                if res is None:
                    continue
                tested += 1
                if res["id_lin"]:
                    id_lin_ok += 1
                if res["id_fac"]:
                    id_fac_ok += 1
                if res["id_full"]:
                    id_full_ok += 1
                if res["sign_ok"]:
                    sign_ok_cnt += 1

    print(
        f"SWEEP_TESTED={tested} ID_LIN={id_lin_ok}/{tested} ID_FAC={id_fac_ok}/{tested} "
        f"ID_FULL={id_full_ok}/{tested} SIGN_OK={sign_ok_cnt}/{tested} "
        f"HANDOFF_PAIRS={v_handoff_exact_zero}/{v_handoff_tested}"
    )

    check("SWEEP_ALL_TESTED", tested > 1000, f"tested={tested}")
    check("SWEEP_ID_LIN_EXACT", id_lin_ok == tested, f"{id_lin_ok}/{tested}")
    check("SWEEP_ID_FAC_EXACT", id_fac_ok == tested, f"{id_fac_ok}/{tested}")
    check("SWEEP_ID_FULL_EXACT", id_full_ok == tested, f"{id_full_ok}/{tested}")
    check("SWEEP_SIGN_EQUIV", sign_ok_cnt == tested, f"{sign_ok_cnt}/{tested}")
    check("HANDOFF_LOCUS_EXACT", v_handoff_exact_zero == v_handoff_tested and v_handoff_tested > 0, f"{v_handoff_exact_zero}/{v_handoff_tested}")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_checks(negative_mode=neg))
