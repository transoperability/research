"""Exact rational verifier for H71 v1.0.1 (DOI 10.5281/zenodo.25423357):
Global upper variance ceiling v = d/2, mirror-symmetry duality,
exact upper-band envelope closing all 626 open mirrored lower endpoints,
duplicate-grid audit (1,150 distinct in legacy sweep vs 1,230 distinct in full band),
and exact two-sided width 2*v*(1 - 2*v/d) on all 516 both-above nodes.

Uses strictly fractions.Fraction, math.isqrt, and sys. Zero floating-point
literals, zero assert statements, zero radicals.
"""

from collections import Counter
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


def upper_wall_law(L, d, sign_bug=False):
    R = Fraction(1) - L
    pL = d / (2 * L)
    pR = d / (2 * R)
    p0 = Fraction(1) - pL - pR
    v = pL * L * L + pR * R * R
    mu3_atoms = -pL * L * L * L + pR * R * R * R
    mu3_closed = d * (R - L) if sign_bug else d * (R - L) / 2
    return {
        "pL": pL, "pR": pR, "p0": p0, "v": v,
        "moments_ok": (pL + p0 + pR == 1 and -pL * L + pR * R == 0 and pL * L + pR * R == d and v == d / 2),
        "p0_ok": (p0 >= 0),
        "mu3_ok": (mu3_atoms == mu3_closed),
        "mu3": mu3_closed,
    }


def upper_band_law(L, d, v):
    """Exact upper-envelope law on v_R <= v <= d/2: support {-a, 0, R}, masses (h/a, 1-h/a-h/R, h/R)."""
    R = Fraction(1) - L
    h = d / 2
    vR = h * R * R / (R - h)
    if v < vR or v > h:
        raise ValueError("outside upper band")
    a = (v - h * R) / h
    p_neg = h / a
    p_pos = h / R
    p_zero = Fraction(1) - p_neg - p_pos
    law = ((-a, p_neg), (Fraction(0), p_zero), (R, p_pos))
    mu3 = h * (R * R - a * a)
    ok = (
        all(-L <= x <= R and p >= 0 for x, p in law)
        and sum((p for _, p in law), Fraction(0)) == 1
        and sum((p * x for x, p in law), Fraction(0)) == 0
        and sum((p * abs(x) for x, p in law), Fraction(0)) == d
        and sum((p * x * x for x, p in law), Fraction(0)) == v
        and sum((p * x * x * x for x, p in law), Fraction(0)) == mu3
    )
    return law, mu3, ok


def classify_upper(L, d, v):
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
        return "ABOVE_V2R_UPPER", None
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

    # 1. Upper wall v = d/2 exact on 30 (L, d) pairs and mirror equality
    uw_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            wl = upper_wall_law(L, d, sign_bug=negative_mode)
            wr = upper_wall_law(R, d, sign_bug=False)
            if wl["moments_ok"] and wl["p0_ok"] and wl["mu3_ok"] and wl["mu3"] == -wr["mu3"]:
                uw_ok += 1
    check("upper_wall_exact_30", uw_ok == 30, f"got {uw_ok}/30")

    # 2. Upper wall witness (L=1/5, d=4/15, v=2/15) -> mu3 = 2/25
    w0 = upper_wall_law(Fraction(1, 5), Fraction(4, 15), sign_bug=negative_mode)
    check(
        "upper_wall_witness_1_5_4_15",
        w0["v"] == Fraction(2, 15) and w0["pL"] == Fraction(2, 3) and w0["pR"] == Fraction(1, 6) and w0["p0"] == Fraction(1, 6) and w0["mu3"] == Fraction(2, 25),
        f"w0={w0}",
    )

    # 3. Bernoulli collapse at d = 2LR (5/5)
    bern_ok = 0
    for L in means:
        R = Fraction(1) - L
        d_max = 2 * L * R
        vm, _ = v_feas_min(L, d_max)
        wm = upper_wall_law(L, d_max)
        if vm == L * R and wm["v"] == L * R and wm["p0"] == 0:
            bern_ok += 1
    check("bernoulli_collapse_5", bern_ok == 5, f"got {bern_ok}/5")

    # 4. Legacy 1,230-index sweep + 626 upper-band closures + 60 endpoint contacts + duplicate-node audit
    zero_width = 0
    sym_bei = 0
    closed_both = 0
    mirror_above = 0
    mirrored_ok = 0
    contacts_ok = 0
    old_nodes = []
    pair_counts = {}

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            h = d / 2
            vmin, _ = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            v2ptL = L * L * d / (2 * L - d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (v2ptR - vmin)
                old_nodes.append((L, d, v))
                tu, mu_u = classify_upper(L, d, v)
                tl, mu_l = classify_upper(R, d, v)
                pair_counts[(tu, tl)] = pair_counts.get((tu, tl), 0) + 1
                if mu_u is not None and mu_l is not None and mu_u == -mu_l:
                    zero_width += 1
                if tu == "BELOW_EDGE_INTERIOR_2PT" and tl == "BELOW_EDGE_INTERIOR_2PT":
                    sym_bei += 1
                if tl == "ABOVE_V2R_UPPER":
                    mirror_above += 1
                    _, mu3_ref, ok_ref = upper_band_law(R, d, v)
                    lower_closed = (v - h * L) * (v - h * L) / h - h * L * L
                    if ok_ref and -mu3_ref == lower_closed:
                        mirrored_ok += 1
                else:
                    closed_both += 1
            law_lo, _, ok_lo = upper_band_law(L, d, v2ptR)
            law_hi, _, ok_hi = upper_band_law(L, d, h)
            if ok_lo and law_lo[1][1] == 0:
                contacts_ok += 1
            if ok_hi and law_hi[0][0] == -L:
                contacts_ok += 1

    old_distinct = len(set(old_nodes))
    old_zero_distinct = len({(L, d, v) for (L, d, v) in old_nodes if v in (v_feas_min(L, d)[0], d / 2)})
    old_open_dups = sum(1 for (L, d, v), cnt in Counter(old_nodes).items() if cnt > 1 and v > L * L * d / (2 * L - d))
    check("legacy_grid_total_1230", sum(pair_counts.values()) == 1230)
    check("legacy_distinct_1150_zw_30", old_distinct == 1150 and old_zero_distinct == 30 and old_open_dups == 0,
          f"dist={old_distinct} zw={old_zero_distinct} open_dups={old_open_dups}")
    check("both_sides_closed_604_above_626", closed_both == 604 and mirror_above == 626)
    check("mirrored_626_exact_closed", mirrored_ok == 626, f"got {mirrored_ok}/626")
    check("upper_band_contacts_60", contacts_ok == 60, f"got {contacts_ok}/60")
    check("legacy_zero_width_110_sym_bei_194", zero_width == 110 and sym_bei == 194)

    # 5. Full-band replacement grid [v_feas_min, d/2]: 1,230 distinct, 60 zero-width, 516 both-above
    new_nodes = []
    branches = Counter()
    both_above_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            h = d / 2
            vmin, _ = v_feas_min(L, d)
            v2ptR = R * R * d / (2 * R - d)
            v2ptL = L * L * d / (2 * L - d)
            for j in range(41):
                v = vmin + Fraction(j, 40) * (h - vmin)
                new_nodes.append((L, d, v))
                k = (v > v2ptR, v > v2ptL)
                branches[k] += 1
                if k == (True, True):
                    _, mu_u, ok_u = upper_band_law(L, d, v)
                    _, mu_r, ok_r = upper_band_law(R, d, v)
                    width = mu_u + mu_r
                    if ok_u and ok_r and width == 2 * v * (1 - 2 * v / d):
                        both_above_ok += 1
    new_distinct = len(set(new_nodes))
    new_zero = len({(L, d, v) for (L, d, v) in new_nodes if v in (v_feas_min(L, d)[0], d / 2)})
    check("full_band_distinct_1230_zw_60", len(new_nodes) == 1230 and new_distinct == 1230 and new_zero == 60)
    check("full_band_branches", branches == {(False, False): 184, (False, True): 439, (True, False): 91, (True, True): 516},
          f"branches={dict(branches)}")
    check("both_above_width_516", both_above_ok == 516, f"got {both_above_ok}/516")

    # 6. Symmetric interior witness (1/2, 1/4, 1/15) -> [-2/225, +2/225], width 4/225
    ds, vs = Fraction(1, 4), Fraction(1, 15)
    M3 = 4 * vs * vs * vs * (vs - ds * ds) / (ds * ds)
    rt = isqrt(M3.numerator)
    rd = isqrt(M3.denominator)
    val = Fraction(rt, rd)
    check("symmetric_witness", rt * rt == M3.numerator and rd * rd == M3.denominator and val == Fraction(2, 225) and 2 * val == Fraction(4, 225))

    # 7. Strict concavity control: endpoint mixture in upper band is strictly suboptimal
    L, R, h = Fraction(1, 5), Fraction(4, 5), Fraction(1, 20)
    d = 2 * h
    vR = h * R * R / (R - h)
    vm = (vR + h) / 2
    _, s_lo, _ = upper_band_law(L, d, vR)
    _, s_hi, _ = upper_band_law(L, d, h)
    _, s_mid, ok_mid = upper_band_law(L, d, vm)
    check("upper_band_strict_concavity", ok_mid and (s_lo + s_hi) / 2 < s_mid)

    print(f"UPPER_WALL_OK={uw_ok}/30 BERN_OK={bern_ok}/5 CONTACTS_OK={contacts_ok}/60")
    print(f"LEGACY_GRID total=1230 distinct={old_distinct} zw_distinct={old_zero_distinct} mirrored_closed={mirrored_ok}/626")
    print(f"FULL_BAND total={len(new_nodes)} distinct={new_distinct} zw={new_zero} branches={dict(branches)} width_ok={both_above_ok}/516")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = ("--negative" in sys.argv)
    sys.exit(run_checks(negative_mode=neg))
