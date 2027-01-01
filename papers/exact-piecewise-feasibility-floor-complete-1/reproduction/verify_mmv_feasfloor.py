"""Exact rational verifier for the piecewise global feasibility floor
v_feas_min(L, d) and complete 1,230-point partition for bounded-support
mean-MAD-variance third-moment envelopes.

Uses strictly fractions.Fraction and sys. Zero floating-point literals,
zero assert statements, zero radicals.
"""

from fractions import Fraction
import sys


def v_feas_min(L, d):
    R = Fraction(1) - L
    if d <= min(L, R):
        return d * d, "CS"
    if d > L:
        pL = d / (2 * L)
        return d * d / (4 * pL * (Fraction(1) - pL)), "V2L"
    qR = d / (2 * R)
    return d * d / (4 * qR * (Fraction(1) - qR)), "V2R"


def left_clipped_data(L, d, v):
    R = Fraction(1) - L
    p1 = d / (2 * L)
    MR = Fraction(1) - p1
    m1R = d / 2
    m2R = v - d * L / 2
    alpha1 = R * MR - m1R
    alpha2 = R * R * MR - 2 * R * m1R + m2R
    y2 = R - alpha2 / alpha1
    p3 = (m2R - y2 * m1R) / (R * (R - y2))
    p2 = (R * m1R - m2R) / (y2 * (R - y2))
    c0 = R * y2 * y2
    c3 = R + 2 * y2
    Q_mL = -L * L - (c3 + L) * L + c0 / L
    # Verify exact moments of {-L, y2, R}
    sum_p = p1 + p2 + p3
    m1 = -L * p1 + y2 * p2 + R * p3
    mad = L * p1 + y2 * p2 + R * p3
    m2 = L * L * p1 + y2 * y2 * p2 + R * R * p3
    return {
        "p1": p1, "p2": p2, "p3": p3, "y2": y2, "Q_mL": Q_mL,
        "moments_ok": (sum_p == 1 and m1 == 0 and mad == d and m2 == v),
    }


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

    # Check 1: Algebraic identity for excess floor v_feas_min - d^2 across all 30 (L, d) pairs
    id_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            vmin, kind = v_feas_min(L, d)
            if kind == "CS":
                rhs = Fraction(0)
                alt = vmin
            elif kind == "V2L":
                alt = L * L * d / (2 * L - d)
                # Excess = L^2*d/(2L-d) - d^2 = d*(L^2 - 2Ld + d^2)/(2L-d) = d*(d-L)^2/(2L-d)
                rhs = d * (d - L) * (d - L) / (2 * L - d)
            else:
                alt = R * R * d / (2 * R - d)
                rhs = d * (d - R) * (d - R) / (2 * R - d)
            if vmin == alt and (vmin - d * d) == rhs:
                id_ok += 1
    check("excess_floor_identity_30", id_ok == 30, f"got {id_ok}/30")

    # Check 2: Exact equivalence v_2pt^L = L*d/2 + d^2/(4*(1 - d/(2L))) = d^2/(4*pL*(1-pL))
    v2l_ok = 0
    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            if d > L:
                pL = d / (2 * L)
                a = L * d / 2 + d * d / (4 * (Fraction(1) - pL))
                b = d * d / (4 * pL * (Fraction(1) - pL))
                c = L * L * d / (2 * L - d)
                if a == b == c and a > d * d:
                    v2l_ok += 1
    check("v2ptL_three_forms", v2l_ok == 6, f"got {v2l_ok}/6")

    # Check 3: Witness (L=1/5, d=4/15) has v_2pt^L = 2/25 > d^2 = 16/225, gap = 2/225
    L0, d0 = Fraction(1, 5), Fraction(4, 15)
    vm0, k0 = v_feas_min(L0, d0)
    check(
        "witness_1_5_4_15",
        k0 == "V2L" and vm0 == Fraction(2, 25) and d0 * d0 == Fraction(16, 225) and (vm0 - d0 * d0) == Fraction(2, 225),
        f"k0={k0} vm0={vm0}",
    )

    # Check 4: Negative control target — exact perturbation of floor threshold
    threshold_shift = Fraction(1, 100) if negative_mode else Fraction(0)

    # Full 1,230-point mutually exclusive classification
    counts = {
        "INFEASIBLE_V2L": 0,
        "INFEASIBLE_V2R": 0,
        "EXACT_CAUCHY_SCHWARZ": 0,
        "EXACT_RIGHT_2PT": 0,
        "LEFT_CLIPPED_3PT": 0,
        "CERTIFIED_RIGHT_INTERIOR": 0,
        "BELOW_EDGE_INTERIOR_2PT": 0,
    }
    lc_certified = 0
    lc_unpinned = 0
    witness_infeas = 0
    seen_triples = set()
    upper_bound_ok = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            vmin, kind = v_feas_min(L, d)
            vmin_eff = vmin - threshold_shift
            v2ptR = R * R * d / (2 * R - d)
            K = 4 * R * (2 * R - d)
            C0 = R**4 + 4 * R**3 * d
            S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
            B = d * (d * d + 4 * R * d - R * R)
            C = R * R * d**3
            for j in range(41):
                v = d * d + Fraction(j, 40) * (v2ptR - d * d)
                seen_triples.add((L, d, v))
                if v <= d / 2 and v2ptR <= d / 2:
                    upper_bound_ok += 1
                if v < vmin_eff:
                    tag = f"INFEASIBLE_{kind}"
                    if L == L0 and d == d0:
                        witness_infeas += 1
                elif v == vmin and kind == "CS":
                    tag = "EXACT_CAUCHY_SCHWARZ"
                elif v == v2ptR:
                    tag = "EXACT_RIGHT_2PT"
                else:
                    D = C0 - K * v
                    if S_L <= 0 or D > S_L * S_L:
                        tag = "LEFT_CLIPPED_3PT"
                        lc = left_clipped_data(L, d, v)
                        if (
                            lc["moments_ok"]
                            and lc["p1"] > 0
                            and lc["p2"] > 0
                            and lc["p3"] >= 0
                            and Fraction(0) < lc["y2"] < R
                            and lc["Q_mL"] >= 0
                        ):
                            lc_certified += 1
                        else:
                            lc_unpinned += 1
                    else:
                        Pv = -4 * R * v * v + B * v + C
                        if Pv < 0:
                            tag = "CERTIFIED_RIGHT_INTERIOR"
                        else:
                            tag = "BELOW_EDGE_INTERIOR_2PT"
                counts[tag] += 1

    total = sum(counts.values())
    check("grid_total_1230", total == 1230, f"got {total}")
    check("distinct_triples_1190", len(seen_triples) == 1190, f"got {len(seen_triples)}")
    check("all_grid_le_d_over_2", upper_bound_ok == 1230, f"got {upper_bound_ok}/1230")
    check("witness_infeasible_count_7", witness_infeas == 7, f"got {witness_infeas}")
    check("all_21_pocket_certified", lc_certified == 21 and lc_unpinned == 0, f"cert={lc_certified} unpin={lc_unpinned}")
    check(
        "exact_partition_counts",
        counts["INFEASIBLE_V2L"] == 49
        and counts["INFEASIBLE_V2R"] == 40
        and counts["EXACT_CAUCHY_SCHWARZ"] == 63
        and counts["EXACT_RIGHT_2PT"] == 29
        and counts["LEFT_CLIPPED_3PT"] == 21
        and counts["CERTIFIED_RIGHT_INTERIOR"] == 728
        and counts["BELOW_EDGE_INTERIOR_2PT"] == 300,
        f"counts={counts}",
    )

    # Check 5: Exact infeasibility proof check at j=0..6 for (1/5, 4/15) — no p in [d/(2L), 1-d/(2R)] reaches v
    pL0 = d0 / (2 * L0)
    cs_lb = d0 * d0 / (4 * pL0 * (Fraction(1) - pL0))
    check("lower_bound_blocks_j6", Fraction(448, 5625) < cs_lb, f"cs_lb={cs_lb}")

    print(
        f"GRID_TOTAL={total} DISTINCT_TRIPLES={len(seen_triples)} "
        f"FEASIBLE={total - counts['INFEASIBLE_V2L'] - counts['INFEASIBLE_V2R']} "
        f"INFEASIBLE={counts['INFEASIBLE_V2L'] + counts['INFEASIBLE_V2R']}"
    )
    print(f"COUNTS={counts}")
    print(f"LC_CERTIFIED={lc_certified} LC_UNPINNED={lc_unpinned} WITNESS_INFEAS={witness_infeas}")
    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == []:
        neg = False
    elif args == ["--negative"]:
        neg = True
    else:
        print("USAGE: verify_mmv_feasfloor.py [--negative]", file=sys.stderr)
        sys.exit(2)
    sys.exit(run_checks(negative_mode=neg))
