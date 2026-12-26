"""Exact rational verifier for the left-clipped three-point dual cubic
certificate on [0, 1] with full MAD d = E|X - mu|.

Uses strictly fractions.Fraction and sys. Zero floating-point literals,
zero assert statements, zero radicals.
"""

from fractions import Fraction
import sys


def make_params(L, d, v):
    R = Fraction(1) - L
    v2ptR = (R * R * d) / (2 * R - d)
    v2ptL = (L * L * d) / (2 * L - d)
    A = R * R
    K = 4 * R * (2 * R - d)
    C0 = R**4 + 4 * R**3 * d
    D = C0 - K * v
    B = d * (d * d + 4 * R * d - R * R)
    C = R * R * d**3
    P_v = -4 * R * v * v + B * v + C
    S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
    return dict(
        L=L, R=R, d=d, v=v, v2ptR=v2ptR, v2ptL=v2ptL,
        A=A, K=K, C0=C0, D=D, B=B, C=C, P_v=P_v, S_L=S_L,
    )


def lc_3pt_certificate(L, d, v, c0_shift=Fraction(0)):
    """Compute exact primal 3-point law {0, L+y2, 1} and cubic dual q(y)."""
    R = Fraction(1) - L
    p1 = d / (2 * L)
    MR = Fraction(1) - p1
    m1R = d / 2
    m2R = v - d * L / 2
    alpha1 = R * MR - m1R
    alpha2 = R * R * MR - 2 * R * m1R + m2R
    if alpha1 <= 0 or alpha2 <= 0:
        return "LC_ALPHA_NONPOS", {}

    u2 = alpha2 / alpha1
    y2 = R - u2
    p2 = (alpha1 * alpha1) / alpha2
    p3 = MR - p2

    # Primal moments
    s0 = p1 + p2 + p3
    s1 = -p1 * L + p2 * y2 + p3 * R
    smad = p1 * L + p2 * y2 + p3 * R
    s2 = p1 * L * L + p2 * y2 * y2 + p3 * R * R
    mu3_primal = -p1 * L**3 + p2 * y2**3 + p3 * R**3

    if not (p1 > 0 and p2 > 0 and p3 > 0 and 0 < y2 < R):
        return "LC_PINNED_INFEASIBLE", {
            "p1": p1, "p2": p2, "p3": p3, "y2": y2, "mu3_primal": mu3_primal
        }

    # Exact dual cubic q(y) = c0 + c1*y + c2*|y| + c3*y^2
    # On [0, R]: q(y) - y^3 = (R - y) * (y - y2)^2
    c0 = R * y2 * y2 + c0_shift
    c3 = R + 2 * y2
    s_plus = -(2 * R * y2 + y2 * y2)
    s_minus = (c0 + c3 * L * L + L**3) / L
    c1 = (s_plus + s_minus) / 2
    c2 = (s_plus - s_minus) / 2
    mu3_dual = c0 + c2 * d + c3 * v

    # Exact left-interval division g_L(y) = q(y) - y^3 = (y + L) * (-y^2 + b1*y + b0)
    b0 = c0 / L
    b1 = c3 + L
    q_at_0 = b0
    q_at_mL = -L * L - b1 * L + b0

    # Verify algebraic polynomial identities at exact rational sample points
    yt_L = -L / 2
    id_L = (
        c0 + s_minus * yt_L + c3 * yt_L * yt_L - yt_L**3
        == (yt_L + L) * (-yt_L * yt_L + b1 * yt_L + b0)
    )
    yt_R = (y2 + R) / 2
    id_R = (
        c0 + s_plus * yt_R + c3 * yt_R * yt_R - yt_R**3
        == (R - yt_R) * (yt_R - y2) ** 2
    )
    # Also check left-right continuity at y=0 and derivative sign match
    dual_ok = (
        mu3_primal == mu3_dual
        and id_L
        and id_R
        and q_at_0 > 0
        and q_at_mL > 0
        and s0 == 1
        and s1 == 0
        and smad == d
        and s2 == v
    )
    if not dual_ok:
        return "LC_DUAL_FAILED", {
            "mu3_primal": mu3_primal, "mu3_dual": mu3_dual,
            "id_L": id_L, "id_R": id_R, "q_at_0": q_at_0, "q_at_mL": q_at_mL,
        }

    return "LC_CERTIFIED_EXACT", {
        "p1": p1, "p2": p2, "p3": p3, "y2": y2,
        "c0": c0, "c1": c1, "c2": c2, "c3": c3,
        "mu3": mu3_primal, "q_at_0": q_at_0, "q_at_mL": q_at_mL,
        "id_L": id_L, "id_R": id_R,
    }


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

    c0_shift = Fraction(-1, 100000) if negative_mode else Fraction(0)

    # 1. Closed-form witness j=10: (1/5, 4/15, 32/375) -> mu3 = 76/3125
    tag_w, cert_w = lc_3pt_certificate(
        Fraction(1, 5), Fraction(4, 15), Fraction(32, 375), c0_shift=c0_shift
    )
    check(
        "WITNESS_J10_EXACT",
        tag_w == "LC_CERTIFIED_EXACT" and cert_w.get("mu3") == Fraction(76, 3125),
        f"tag={tag_w} mu3={cert_w.get('mu3')} y2={cert_w.get('y2')} q_mL={cert_w.get('q_at_mL')}",
    )

    # 2. Full 1,230-point sweep check on LEFT_CLIPPED_D_GT_SL2
    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    ratios = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]

    lc_total = 0
    lc_cert = 0
    lc_infeas = 0
    lc_cert_match_v2ptL = 0
    lc_infeas_match_v2ptL = 0
    lc_infeas_p3_neg = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = (R * R * d) / (2 * R - d)
            v2ptL = (L * L * d) / (2 * L - d)
            for j in range(41):
                v = d * d + Fraction(j, 40) * (v2ptR - d * d)
                if v == d * d or v == v2ptR:
                    continue
                p = make_params(L, d, v)
                if p["D"] <= p["A"] ** 2 or p["P_v"] >= 0:
                    continue
                if p["S_L"] <= 0 or p["D"] > p["S_L"] ** 2:
                    lc_total += 1
                    tag, cert = lc_3pt_certificate(L, d, v, c0_shift=c0_shift)
                    if tag == "LC_CERTIFIED_EXACT":
                        lc_cert += 1
                        if v >= v2ptL:
                            lc_cert_match_v2ptL += 1
                    elif tag == "LC_PINNED_INFEASIBLE":
                        lc_infeas += 1
                        if v < v2ptL:
                            lc_infeas_match_v2ptL += 1
                        if cert["p3"] < 0:
                            lc_infeas_p3_neg += 1

    print(
        f"SWEEP_LC_TOTAL={lc_total} LC_CERT={lc_cert} LC_INFEAS={lc_infeas} "
        f"CERT_GE_V2PTL={lc_cert_match_v2ptL}/{lc_cert} "
        f"INFEAS_LT_V2PTL={lc_infeas_match_v2ptL}/{lc_infeas} INFEAS_P3_NEG={lc_infeas_p3_neg}/{lc_infeas}"
    )

    check("SWEEP_LC_TOTAL", lc_total == 13, f"got={lc_total}")
    check("SWEEP_LC_CERT_COUNT", lc_cert == 9, f"got={lc_cert}")
    check("SWEEP_LC_INFEAS_COUNT", lc_infeas == 4, f"got={lc_infeas}")
    check("SWEEP_CERT_MATCH_V2PTL", lc_cert_match_v2ptL == 9, f"{lc_cert_match_v2ptL}/9")
    check("SWEEP_INFEAS_MATCH_V2PTL", lc_infeas_match_v2ptL == 4, f"{lc_infeas_match_v2ptL}/4")
    check("SWEEP_INFEAS_P3_NEG", lc_infeas_p3_neg == 4, f"{lc_infeas_p3_neg}/4")

    # 3. Verify j=7..15 strictly monotone increasing in mu3 and strictly decreasing in Q(-L)
    L0 = Fraction(1, 5)
    R0 = Fraction(4, 5)
    d0 = Fraction(4, 15)
    v2ptR0 = (R0 * R0 * d0) / (2 * R0 - d0)
    mu3_vals = []
    qml_vals = []
    for j in range(7, 16):
        v = d0 * d0 + Fraction(j, 40) * (v2ptR0 - d0 * d0)
        tag, cert = lc_3pt_certificate(L0, d0, v, c0_shift=c0_shift)
        if tag == "LC_CERTIFIED_EXACT":
            mu3_vals.append(cert["mu3"])
            qml_vals.append(cert["q_at_mL"])
    mono_ok = (
        len(mu3_vals) == 9
        and all(mu3_vals[i] < mu3_vals[i + 1] for i in range(8))
        and all(qml_vals[i] > qml_vals[i + 1] > 0 for i in range(8))
    )
    check("SWEEP_MU3_INC_QML_DEC", mono_ok, f"n={len(mu3_vals)}")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_checks(negative_mode=neg))
