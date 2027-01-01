"""Exact rational verifier proving the universal algebraic equivalence
between the left-clipped dual handoff Q(-L) = 0 and the contact guard
D = S_L^2 for bounded-support mean-MAD-variance third-moment envelopes,
together with the closed-form identities, the L = 1/3 barrier, the
y_2 = -L counterexample, and Table 1 verification.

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
    id_full = (
        (gap * (y2 + L) == 4 * L * (2 * R - d) * alpha1 * Q_mL)
        if scale_override is None
        else (gap * (y2 + L) == factor_lin * L * Q_mL)
    )

    v_handoff = (C0 - S_L * S_L) / K
    v_handoff_cf = d / R - L * (1 + L)
    y2_cf = L * (d - 2 * v) / (2 * L * R - d)
    y2_plus_L_cf = 2 * L * (L * R - v) / (2 * L * R - d)
    S_L_cf = R * (1 + 3 * L) - 2 * d
    Q_mL_cf = (4 * L * R * (L * R - v) * (v_handoff_cf - v)) / ((2 * L * R - d) ** 2)
    gap_cf = K * (v_handoff_cf - v)

    closed_forms_ok = (
        v_handoff == v_handoff_cf
        and y2 == y2_cf
        and (y2 + L) == y2_plus_L_cf
        and S_L == S_L_cf
        and S_L > R * R
        and S_L > 0
        and Q_mL == Q_mL_cf
        and gap == gap_cf
    )

    # Exact equivalence of sign whenever y2 + L > 0 and alpha1 > 0
    sign_ok = (y2 + L > 0) and (
        ((Q_mL > 0) == (gap > 0))
        and ((Q_mL == 0) == (gap == 0))
        and ((Q_mL < 0) == (gap < 0))
    )
    return dict(
        id_lin=id_lin,
        id_fac=id_fac,
        id_full=id_full,
        closed_forms_ok=closed_forms_ok,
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
        r_h0 is not None
        and r_h0["id_lin"]
        and r_h0["id_fac"]
        and r_h0["id_full"]
        and r_h0["closed_forms_ok"]
        and r_h0["Q_mL"] == 0
        and r_h0["gap"] == 0
        and r_h0["y2"] == y2_star0,
        f"v_handoff={v_h0} y2*={y2_star0} Q(-L)={r_h0['Q_mL'] if r_h0 else None} gap={r_h0['gap'] if r_h0 else None}",
    )

    # 2. Check exact polynomial identity across all 1,230 sweep points with alpha1 > 0
    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    ratios = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]

    tested = 0
    id_lin_ok = 0
    id_fac_ok = 0
    id_full_ok = 0
    cf_ok_cnt = 0
    sign_ok_cnt = 0
    v_handoff_tested = 0
    v_handoff_exact_zero = 0
    v_handoff_in_0_LR = 0
    dcrit_order_ok = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptL = (L * L * d) / (2 * L - d)
            v2ptR = (R * R * d) / (2 * R - d)
            K = 4 * R * (2 * R - d)
            C0 = R**4 + 4 * R**3 * d
            SL = R * (R - 2 * d) + 2 * L * (2 * R - d)
            vh = (C0 - SL * SL) / K
            rh = verify_point_identity(L, d, vh, scale_override=Fraction(1) if negative_mode else None)
            if rh is not None:
                v_handoff_tested += 1
                if rh["Q_mL"] == 0 and rh["gap"] == 0 and rh["id_full"] and rh["y2"] == L * (1 + L) / R:
                    v_handoff_exact_zero += 1
                if Fraction(0) < vh < L * R:
                    v_handoff_in_0_LR += 1
                if (vh > v2ptL) == (d > L * (1 + L)) and (vh < v2ptR < L * R):
                    dcrit_order_ok += 1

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
                if res["closed_forms_ok"]:
                    cf_ok_cnt += 1
                if res["sign_ok"]:
                    sign_ok_cnt += 1

    print(
        f"SWEEP_TESTED={tested} ID_LIN={id_lin_ok}/{tested} ID_FAC={id_fac_ok}/{tested} "
        f"ID_FULL={id_full_ok}/{tested} CF_OK={cf_ok_cnt}/{tested} SIGN_OK={sign_ok_cnt}/{tested} "
        f"HANDOFF_PAIRS={v_handoff_exact_zero}/{v_handoff_tested} IN_0_LR={v_handoff_in_0_LR}/{v_handoff_tested} "
        f"DCRIT_ORDER={dcrit_order_ok}/{v_handoff_tested}"
    )

    check("SWEEP_ALL_TESTED", tested > 1000, f"tested={tested}")
    check("SWEEP_ID_LIN_EXACT", id_lin_ok == tested, f"{id_lin_ok}/{tested}")
    check("SWEEP_ID_FAC_EXACT", id_fac_ok == tested, f"{id_fac_ok}/{tested}")
    check("SWEEP_ID_FULL_EXACT", id_full_ok == tested, f"{id_full_ok}/{tested}")
    check("SWEEP_SIGN_EQUIV", sign_ok_cnt == tested, f"{sign_ok_cnt}/{tested}")
    check(
        "HANDOFF_LOCUS_EXACT",
        v_handoff_exact_zero == v_handoff_tested and v_handoff_tested > 0,
        f"{v_handoff_exact_zero}/{v_handoff_tested} in_(0,LR)={v_handoff_in_0_LR}",
    )
    check(
        "CLOSED_FORMS_AND_DCRIT",
        cf_ok_cnt == tested and dcrit_order_ok == v_handoff_tested,
        f"cf={cf_ok_cnt}/{tested} dcrit_order={dcrit_order_ok}/{v_handoff_tested}",
    )

    # 3. L = 1/3 boundary check: y2*(1/3) = R = 2/3, and L >= 1/3 barrier
    Lb = Fraction(1, 3)
    Rb = Fraction(1) - Lb
    y2_b = Lb * (1 + Lb) / Rb
    check(
        "BARRIER_L_ONE_THIRD",
        y2_b == Rb and Rb == Fraction(2, 3),
        f"L={Lb} R={Rb} y2*(1/3)={y2_b}",
    )

    # 4. Counterexample showing y2 + L > 0 (i.e., v < LR) is strictly necessary
    Lc, dc, vc = Fraction(1, 5), Fraction(4, 15), Fraction(4, 25)
    rc = verify_point_identity(Lc, dc, vc)
    check(
        "COUNTEREXAMPLE_Y2_MINUS_L",
        rc is not None
        and vc == Lc * (Fraction(1) - Lc)
        and rc["y2"] == -Lc
        and rc["Q_mL"] == 0
        and rc["gap"] == Fraction(-64, 225),
        f"y2={rc['y2']} Q(-L)={rc['Q_mL']} gap={rc['gap']}",
    )

    # 5. Table 1 exact row checks
    table1_rows = [
        (Fraction(1, 5), Fraction(4, 15), Fraction(2, 15), Fraction(7, 75), Fraction(2, 25), Fraction(16, 125), Fraction(3, 10)),
        (Fraction(1, 5), Fraction(1, 10), Fraction(11, 20), Fraction(-23, 200), Fraction(1, 75), Fraction(16, 375), Fraction(3, 10)),
        (Fraction(3, 10), Fraction(7, 20), Fraction(7, 60), Fraction(11, 100), Fraction(63, 500), Fraction(49, 300), Fraction(39, 70)),
        (Fraction(2, 5), Fraction(1, 5), Fraction(7, 20), Fraction(-17, 75), Fraction(4, 75), Fraction(9, 125), Fraction(14, 15)),
        (Fraction(1, 2), Fraction(1, 4), Fraction(1, 4), Fraction(-1, 4), Fraction(1, 12), Fraction(1, 12), Fraction(3, 2)),
    ]
    t1_ok = True
    for L, d, a1_exp, vh_exp, vL_exp, vR_exp, y2_exp in table1_rows:
        R = Fraction(1) - L
        a1 = (2 * L * R - d) / (2 * L)
        vh = d / R - L * (1 + L)
        vL = (L * L * d) / (2 * L - d)
        vR = (R * R * d) / (2 * R - d)
        y2s = L * (1 + L) / R
        if (a1, vh, vL, vR, y2s) != (a1_exp, vh_exp, vL_exp, vR_exp, y2_exp):
            t1_ok = False
    check("TABLE1_EXACT_ROWS", t1_ok, f"rows={len(table1_rows)}/5")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == []:
        sys.exit(run_checks(negative_mode=False))
    elif args == ["--negative"]:
        sys.exit(run_checks(negative_mode=True))
    else:
        print(f"ERROR unexpected arguments: {args}", file=sys.stderr)
        sys.exit(2)
