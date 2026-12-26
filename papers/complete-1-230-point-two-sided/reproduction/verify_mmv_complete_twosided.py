"""Exact rational verifier for the complete 1,230-point two-sided skewness
ledger on [0, 1], closing all 626 upper-band mirror lower bounds via the
kink-contact right-anchored three-point law {-a*, 0, +R} and its global
piecewise-quadratic dual certificate.

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero radicals.
"""

from fractions import Fraction
from math import isqrt
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d, "CS"
    if d > L:
        return L * L * d / (2 * L - d), "V2L"
    return R * R * d / (2 * R - d), "V2R"


def upper_wall_law(L, d):
    R = Fraction(1) - L
    pL = d / (2 * L)
    pR = d / (2 * R)
    p0 = Fraction(1) - pL - pR
    v = pL * L * L + pR * R * R
    mu3_atoms = -pL * L * L * L + pR * R * R * R
    mu3_closed = d * (R - L) / 2
    return {
        "pL": pL, "pR": pR, "p0": p0, "v": v,
        "moments_ok": (pL + p0 + pR == 1 and -pL * L + pR * R == 0 and pL * L + pR * R == d and v == d / 2),
        "p0_ok": (p0 >= 0),
        "mu3_ok": (mu3_atoms == mu3_closed),
        "mu3": mu3_closed,
    }


def kink_contact_right(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    a = 2 * v / d - R
    p_neg = d / (2 * a)
    p_R = d / (2 * R)
    p_0 = Fraction(1) - p_neg - p_R
    # Moments
    m0 = p_neg + p_0 + p_R
    m1 = -p_neg * a + p_R * R
    md = p_neg * a + p_R * R
    m2 = p_neg * a * a + p_R * R * R
    mu3_atoms = -p_neg * a * a * a + p_R * R * R * R
    mu3_closed = v * (2 * v / d - 2 * R) if sign_bug else v * (2 * R - 2 * v / d)
    # Dual coefficients: phi(y) = c1*y + c2*|y| + c3*y^2
    c1 = (R * (2 * a + R) - a * a) / 2
    c2 = (R * (2 * a + R) + a * a) / 2
    c3 = -2 * a
    dual_val = c2 * d + c3 * v
    # Check exact factorizations on sample grid in [-L, 0] and [0, R]
    slack_ok = True
    for k in range(5):
        yn = -L * Fraction(k, 4)
        phi_n = c1 * yn + c2 * (-yn) + c3 * yn * yn
        if phi_n - yn * yn * yn != -yn * (yn + a) * (yn + a) or phi_n - yn * yn * yn < 0:
            slack_ok = False
        yp = R * Fraction(k, 4)
        phi_p = c1 * yp + c2 * yp + c3 * yp * yp
        if phi_p - yp * yp * yp != yp * (R - yp) * (yp + 2 * a + R) or phi_p - yp * yp * yp < 0:
            slack_ok = False
    # Exact contacts and tangency at -a
    phi_at_neg_a = c1 * (-a) + c2 * a + c3 * a * a
    phi_at_0 = Fraction(0)
    phi_at_R = c1 * R + c2 * R + c3 * R * R
    deriv_at_neg_a = c1 - c2 + 2 * c3 * (-a)
    contacts_ok = (
        phi_at_neg_a == -a * a * a
        and phi_at_0 == 0
        and phi_at_R == R * R * R
        and deriv_at_neg_a == 3 * a * a
    )
    return {
        "a": a, "p_neg": p_neg, "p_0": p_0, "p_R": p_R,
        "feasible_ok": (a > 0 and a <= L and p_neg >= 0 and p_0 >= 0 and p_R >= 0),
        "moments_ok": (m0 == 1 and m1 == 0 and md == d and m2 == v),
        "mu3_ok": (mu3_atoms == mu3_closed and dual_val == mu3_closed),
        "slack_ok": slack_ok,
        "contacts_ok": contacts_ok,
        "mu3": mu3_closed,
    }


def classify_upper(L, d, v, sign_bug=False):
    R = Fraction(1) - L
    vmin, kind = v_feas_min(L, d)
    vmax = d / 2
    v2ptR = R * R * d / (2 * R - d)
    if v < vmin or v > vmax:
        return "INFEASIBLE", None
    if v == vmax:
        return "EXACT_UPPER_WALL", d * (R - L) / 2
    if v == vmin and kind == "CS":
        return "EXACT_CAUCHY_SCHWARZ", Fraction(0)
    if v == v2ptR:
        return "EXACT_RIGHT_2PT", 2 * R * R * R * d * (R - d) / ((2 * R - d) * (2 * R - d))
    if v == vmin and kind == "V2L":
        p1 = d / (2 * L)
        y2 = d / (2 * (Fraction(1) - p1))
        return "EXACT_LEFT_2PT", -p1 * L * L * L + (Fraction(1) - p1) * y2 * y2 * y2
    if v > v2ptR:
        kc = kink_contact_right(L, d, v, sign_bug=sign_bug)
        if kc["feasible_ok"] and kc["moments_ok"] and kc["mu3_ok"] and kc["slack_ok"] and kc["contacts_ok"]:
            return "KINK_CONTACT_RIGHT_3PT", kc["mu3"]
        return "KINK_CONTACT_FAILED", None
    K = 4 * R * (2 * R - d)
    C0 = R**4 + 4 * R**3 * d
    S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
    D = C0 - K * v
    if S_L <= 0 or D > S_L * S_L:
        p1 = d / (2 * L)
        MR = Fraction(1) - p1
        m1R = d / 2
        m2R = v - d * L / 2
        alpha1 = R * MR - m1R
        alpha2 = R * R * MR - 2 * R * m1R + m2R
        y2 = R - alpha2 / alpha1
        p3 = (m2R - y2 * m1R) / (R * (R - y2))
        p2 = (R * m1R - m2R) / (y2 * (R - y2))
        return "LEFT_CLIPPED_3PT", -p1 * L**3 + p2 * y2**3 + p3 * R**3
    B = d * (d * d + 4 * R * d - R * R)
    C = R * R * d**3
    Pv = -4 * R * v * v + B * v + C
    if Pv < 0:
        return "CERTIFIED_RIGHT_INTERIOR", None
    return "BELOW_EDGE_INTERIOR_2PT", None


def run_checks(negative_mode=False):
    passed = 0
    failed = 0

    def check(name, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
        else:
            failed += 1
            print(f"FAIL: {name} {detail}")

    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(1, 2), Fraction(3, 5)]
    ratios = [Fraction(1, 6), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6), Fraction(11, 12)]

    # Check 1: Upper wall v = d/2 continuity with kink-contact formula at v = d/2
    uw_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            wl = upper_wall_law(L, d)
            kc = kink_contact_right(L, d, d / 2, sign_bug=negative_mode)
            if (
                wl["moments_ok"] and wl["p0_ok"] and wl["mu3_ok"]
                and kc["feasible_ok"] and kc["moments_ok"] and kc["mu3_ok"]
                and kc["slack_ok"] and kc["contacts_ok"]
                and kc["a"] == L and kc["mu3"] == wl["mu3"]
            ):
                uw_ok += 1
    check("upper_wall_kink_continuity_30", uw_ok == 30, f"got {uw_ok}/30")

    # Check 2: Complete two-sided classification across all 1,230 feasible points
    zero_width = 0
    sym_bei = 0
    closed_both = 0
    open_count = 0
    kc_lower_closed = 0
    kc_upper_closed = 0
    kc_failed = 0
    upper_counts = {}
    lower_counts = {}

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            vmin, _ = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                tu, mu_u = classify_upper(L, d, v, sign_bug=negative_mode)
                tl, mu_l = classify_upper(R, d, v, sign_bug=negative_mode)
                upper_counts[tu] = upper_counts.get(tu, 0) + 1
                lower_counts[tl] = lower_counts.get(tl, 0) + 1
                if tu == "KINK_CONTACT_FAILED" or tl == "KINK_CONTACT_FAILED":
                    kc_failed += 1
                    open_count += 1
                else:
                    closed_both += 1
                if tl == "KINK_CONTACT_RIGHT_3PT":
                    kc_lower_closed += 1
                if tu == "KINK_CONTACT_RIGHT_3PT":
                    kc_upper_closed += 1
                if mu_u is not None and mu_l is not None and mu_u == -mu_l:
                    zero_width += 1
                if tu == "BELOW_EDGE_INTERIOR_2PT" and tl == "BELOW_EDGE_INTERIOR_2PT":
                    sym_bei += 1

    total = sum(upper_counts.values())
    check("grid_total_1230", total == 1230, f"got {total}")
    check("all_1230_closed_both", closed_both == 1230 and open_count == 0 and kc_failed == 0,
          f"closed={closed_both} open={open_count} failed={kc_failed}")
    check("kc_lower_closed_626", kc_lower_closed == 626 and kc_upper_closed == 0,
          f"kc_l={kc_lower_closed} kc_u={kc_upper_closed}")
    check("zero_width_110_sym_bei_194", zero_width == 110 and sym_bei == 194,
          f"zw={zero_width} sym_bei={sym_bei}")

    # Check 3: Boundary d = 2LR collapses v_feas_min = v_feas_max = LR and p0 = 0
    bern_ok = 0
    for L in means:
        R = Fraction(1) - L
        d_max = 2 * L * R
        vm, _ = v_feas_min(L, d_max)
        kc = kink_contact_right(L, d_max, L * R, sign_bug=negative_mode)
        if vm == L * R and kc["p_0"] == 0 and kc["a"] == L and kc["mu3_ok"]:
            bern_ok += 1
    check("bernoulli_collapse_5", bern_ok == 5, f"got {bern_ok}/5")

    # Check 4: Concrete kink-contact witness (L=1/5, d=4/15, v=1/10)
    # Mirror side R=4/5, L'=4/5, R'=1/5; b* = 2(1/10)/(4/15) - 4/5 = 3/4 - 4/5 < 0? Pick v=1/8!
    # At L=1/5, R=4/5, d=4/15: v_2pt^L = (1/25)(4/15)/(2/5 - 4/15) = 4/50 = 2/25 = 0.08; d/2 = 2/15 ~ 0.1333.
    # Choose v = 1/10? 2v/d = 3/4 = 0.75 < L' = 0.8! Wait: L' = R = 4/5 = 0.8!
    # Mirror of (L=1/5, R=4/5) has (L'=4/5, R'=1/5), so b* = 2v/d - R' = 3/4 - 1/5 = 11/20!
    Lw, Rw, dw, vw = Fraction(1, 5), Fraction(4, 5), Fraction(4, 15), Fraction(1, 10)
    kc_w = kink_contact_right(Rw, dw, vw, sign_bug=negative_mode)
    check(
        "mirror_kc_witness_1_5_4_15_1_10",
        kc_w["feasible_ok"] and kc_w["moments_ok"] and kc_w["mu3_ok"] and kc_w["slack_ok"] and kc_w["contacts_ok"]
        and kc_w["a"] == Fraction(11, 20) and kc_w["mu3"] == Fraction(-7, 200),
        f"kc_w={kc_w}",
    )

    # Check 5: Verify v2ptR continuity for kink_contact_right (p_0 == 0 at v = v2ptR)
    v2r_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = R * R * d / (2 * R - d)
            kc = kink_contact_right(L, d, v2ptR, sign_bug=negative_mode)
            mu_2pt = 2 * R * R * R * d * (R - d) / ((2 * R - d) * (2 * R - d))
            if kc["p_0"] == 0 and kc["mu3"] == mu_2pt and kc["slack_ok"] and kc["contacts_ok"]:
                v2r_ok += 1
    check("v2ptR_kink_continuity_30", v2r_ok == 30, f"got {v2r_ok}/30")

    print(f"UPPER_WALL_KC_OK={uw_ok}/30 V2R_KC_OK={v2r_ok}/30 BERN_OK={bern_ok}/5")
    print(f"GRID_TOTAL={total} CLOSED_BOTH={closed_both} OPEN={open_count}")
    print(f"KC_LOWER_CLOSED={kc_lower_closed} KC_UPPER_CLOSED={kc_upper_closed}")
    print(f"ZERO_WIDTH={zero_width} SYMMETRIC_BEI={sym_bei}")
    print(f"UPPER_COUNTS={dict(sorted(upper_counts.items()))}")
    print(f"LOWER_COUNTS={dict(sorted(lower_counts.items()))}")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    sys.exit(run_checks(negative_mode=neg))
