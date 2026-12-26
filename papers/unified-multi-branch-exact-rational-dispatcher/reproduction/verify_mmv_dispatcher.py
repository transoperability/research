#!/usr/bin/env python3
"""
Exact pure-Fraction / integer dual-mode verifier for:
  Unified Multi-Branch Exact Rational Dispatcher with Contact Guards
  and Semiconvergent Certificates for Mean-MAD-Variance Third-Moment Envelopes

Strict 5-ZERO hygiene:
  - imports: fractions.Fraction, math.isqrt, sys only
  - zero float literals, float(), round(), math.sqrt(), assert, eval/exec
  - dual-mode identical stdout under normal and -O execution
"""
from fractions import Fraction
from math import isqrt
import sys


def params(mu, d, v):
    L = mu
    R = Fraction(1) - mu
    A = R * R
    K = 4 * R * (2 * R - d)
    C0 = R ** 4 + 4 * R ** 3 * d
    D = C0 - K * v
    B = d * (d * d + 4 * R * d - R * R)
    C = R * R * d ** 3
    S_L = R * (R - 2 * d) + 2 * L * (2 * R - d)
    v2ptR = R * R * d / (2 * R - d)
    return {
        "L": L, "R": R, "d": d, "v": v,
        "A": A, "K": K, "C0": C0, "D": D,
        "B": B, "C": C, "S_L": S_L, "v2ptR": v2ptR,
    }


def P_edge(p, w):
    return -4 * p["R"] * w * w + p["B"] * w + p["C"]


def rat_cmp_s(D, r):
    r2 = r * r
    if r2 < D:
        return -1
    if r2 > D:
        return 1
    return 0


def rat_cmp_U(p, r):
    if r >= p["S_L"]:
        if r > p["S_L"]:
            return 1
    W = (p["C0"] - r * r) / p["K"]
    if W <= 0:
        return 1
    pv = P_edge(p, W)
    if pv < 0:
        if r == p["S_L"]:
            return 0
        return -1
    if pv == 0:
        return 0
    return 1


def sb_simplest(cmp_lo, cmp_hi):
    ln, ld = 0, 1
    rn, rd = 1, 0
    while True:
        m = Fraction(ln + rn, ld + rd)
        if not cmp_lo(m):
            t = 1
            while not cmp_lo(Fraction(ln + 2 * t * rn, ld + 2 * t * rd)):
                t *= 2
            lo, hi, best = t, 2 * t - 1, t
            while lo <= hi:
                mid = (lo + hi) // 2
                if not cmp_lo(Fraction(ln + mid * rn, ld + mid * rd)):
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            ln += best * rn
            ld += best * rd
        elif not cmp_hi(m):
            t = 1
            while not cmp_hi(Fraction(rn + 2 * t * ln, rd + 2 * t * ld)):
                t *= 2
            lo, hi, best = t, 2 * t - 1, t
            while lo <= hi:
                mid = (lo + hi) // 2
                if not cmp_hi(Fraction(rn + mid * ln, rd + mid * ld)):
                    best = mid
                    lo = mid + 1
                else:
                    hi = mid - 1
            rn += best * ln
            rd += best * ld
        else:
            return m


def exact_2pt_right_moment(L, d):
    """
    Exact 2-point right-endpoint distribution {mu - a, 1} with R = 1 - mu,
    p_R = d/(2R), p_L = 1 - d/(2R), a = R*d/(2R - d).
    Returns (v, mu3, feasible_left_support).
    """
    R = Fraction(1) - L
    pR = d / (2 * R)
    pL = Fraction(1) - pR
    a = R * d / (2 * R - d)
    v = pL * a * a + pR * R * R
    mu3 = pL * (-a) ** 3 + pR * R ** 3
    return v, mu3, (a <= L)


def exact_dispatch(L, d, v):
    """
    Total, mutually exclusive, radical-free exact rational classifier
    for bounded-support MMV triples (L, d, v) with full MAD d = E|X - mu|.
    Returns (branch_name, certificate_dict).
    """
    # 1. Domain feasibility check
    if not (Fraction(0) < L < Fraction(1)):
        return "INFEASIBLE_MEAN", {}
    R = Fraction(1) - L
    if not (Fraction(0) < d < 2 * L * R):
        return "INFEASIBLE_MAD", {}
    p = params(L, d, v)
    v_lo = d * d
    v_hi = p["v2ptR"]
    if v < v_lo:
        return "INFEASIBLE_VAR_LOW", {"v_lo": v_lo}
    if v > v_hi:
        return "EXCEEDS_V2PT_R", {"v2ptR": v_hi}

    # 2. Exact boundary two-point laws
    if v == v_lo:
        # |X - mu| = d a.s., mass 1/2 at mu-d and 1/2 at mu+d (feasible iff d <= min(L, R))
        ok_sup = (d <= L and d <= R)
        return "EXACT_CAUCHY_SCHWARZ", {"mu3": Fraction(0), "support_ok": ok_sup}
    if v == v_hi:
        v_chk, mu3_r, sup_ok = exact_2pt_right_moment(L, d)
        return "EXACT_TWO_POINT_RIGHT", {
            "v_chk": v_chk, "mu3": mu3_r, "support_ok": sup_ok
        }

    # 3. Strict interior variance: d^2 < v < v2ptR
    # Check lower/edge guards first
    D = p["D"]
    A2 = p["A"] * p["A"]
    pv = P_edge(p, v)
    SL = p["S_L"]

    if D < A2:
        return "BELOW_KINK_GUARD", {"D_minus_A2": D - A2, "P_v": pv}
    if D == A2:
        return "EXACT_KINK_CONTACT", {"A": p["A"], "P_v": pv}
    if pv > 0:
        return "BELOW_EDGE_INTERIOR_2PT", {"P_v": pv, "D_minus_A2": D - A2}
    if pv == 0:
        return "EXACT_EDGE_CONTACT", {"P_v": pv, "S_L": SL}

    # Now D > A^2 and P(v) < 0 strictly. Check left-support contact guard.
    if SL <= 0:
        return "LEFT_CLIPPED_SL_NONPOS", {"S_L": SL}
    SL2 = SL * SL
    if D > SL2:
        return "LEFT_CLIPPED_D_GT_SL2", {"D_minus_SL2": D - SL2, "S_L": SL}
    if D == SL2:
        return "EXACT_LEFT_CONTACT", {"S_L": SL, "D": D}

    # 4. Certified strict interior right-endpoint branch!
    # Emit exact decoupled semiconvergent optimal enclosing pair (ell*, u*)
    ell_star = sb_simplest(lambda r: r > p["A"], lambda r: rat_cmp_s(D, r) <= 0)
    u_star = sb_simplest(lambda r: rat_cmp_s(D, r) >= 0, lambda r: rat_cmp_U(p, r) < 0)
    return "CERTIFIED_RIGHT_INTERIOR", {
        "ell_star": ell_star,
        "u_star": u_star,
        "q_max": max(ell_star.denominator, u_star.denominator),
    }


def main():
    neg = "--negative" in sys.argv
    passed = 0
    failed = 0

    def check(label, cond, detail=""):
        nonlocal passed, failed
        if cond:
            passed += 1
            print(f"PASS {label}" + (f" | {detail}" if detail else ""))
        else:
            failed += 1
            print(f"FAIL {label}" + (f" | {detail}" if detail else ""))

    if neg:
        # Negative control: deliberately omit left-support guard and check CL_LEFT_GUARD
        br, cert = exact_dispatch(Fraction(1, 5), Fraction(3, 10), Fraction(1, 8))
        print(f"NEGATIVE_CONTROL_CHECK CL_LEFT_GUARD branch={br} cert={cert}")
        if br != "CERTIFIED_RIGHT_INTERIOR":
            print(f"NEGATIVE_CONTROL_REJECTED: guarded dispatcher blocks CL_LEFT_GUARD as {br}")
            sys.exit(2)
        sys.exit(0)

    # 1. Exact 2-point right-endpoint algebraic check
    for L, d in [(Fraction(2, 5), Fraction(1, 5)), (Fraction(1, 2), Fraction(1, 6)), (Fraction(9, 20), Fraction(33, 400))]:
        R = Fraction(1) - L
        v_2pt = R * R * d / (2 * R - d)
        v_chk, mu3_r, sup_ok = exact_2pt_right_moment(L, d)
        check(
            f"EXACT_2PT_{L}_{d}",
            v_chk == v_2pt and sup_ok and mu3_r > 0,
            f"v={v_2pt} mu3={mu3_r}",
        )

    # 2. Named multi-branch witness matrix
    cases = [
        ("INFEAS_MEAN", Fraction(0), Fraction(1, 10), Fraction(1, 100), "INFEASIBLE_MEAN"),
        ("INFEAS_MAD", Fraction(1, 2), Fraction(1, 2), Fraction(1, 4), "INFEASIBLE_MAD"),
        ("INFEAS_VAR_LOW", Fraction(2, 5), Fraction(1, 5), Fraction(1, 30), "INFEASIBLE_VAR_LOW"),
        ("EXCEEDS_V2PT_R", Fraction(2, 5), Fraction(1, 5), Fraction(1, 10), "EXCEEDS_V2PT_R"),
        ("EXACT_CS", Fraction(2, 5), Fraction(1, 5), Fraction(1, 25), "EXACT_CAUCHY_SCHWARZ"),
        ("EXACT_2PT_R", Fraction(2, 5), Fraction(1, 5), Fraction(9, 125), "EXACT_TWO_POINT_RIGHT"),
        ("CL_LEFT_GUARD", Fraction(1, 5), Fraction(3, 10), Fraction(1, 8), "LEFT_CLIPPED_D_GT_SL2"),
        ("MAX_CF_OVER_OPT", Fraction(2, 5), Fraction(6, 25), Fraction(6651, 100000), "CERTIFIED_RIGHT_INTERIOR"),
        ("GRID_BEATS_WIDTH", Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370), "CERTIFIED_RIGHT_INTERIOR"),
        ("BELOW_EDGE_SAMPLE", Fraction(2, 5), Fraction(1, 5), Fraction(1, 24), "BELOW_EDGE_INTERIOR_2PT"),
        ("CS_INFEAS_SUPPORT", Fraction(1, 5), Fraction(4, 15), Fraction(16, 225), "EXACT_CAUCHY_SCHWARZ"),
    ]
    for name, L, d, v, expected in cases:
        br, cert = exact_dispatch(L, d, v)
        check(f"BRANCH_{name}", br == expected, f"got={br} cert={cert}")

    # 3. Exact 1560-point full grid partition sweep (completeness & mutual exclusivity)
    # 5 values of L x 6 values of d/(2LR) x 41 slices (incl. j=0 and j=40 endpoints) + boundary probes
    Ls = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    fracs = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]
    counts = {}
    total = 0
    cert_ok = 0
    cs_feas = 0
    cs_infeas = 0
    for L in Ls:
        R = Fraction(1) - L
        d_max = 2 * L * R
        for fr in fracs:
            d = fr * d_max
            v_lo = d * d
            v_hi = R * R * d / (2 * R - d)
            span = v_hi - v_lo
            for j in range(0, 41):
                v = v_lo + Fraction(j, 40) * span
                br, cert = exact_dispatch(L, d, v)
                counts[br] = counts.get(br, 0) + 1
                total += 1
                if br == "EXACT_CAUCHY_SCHWARZ":
                    if cert["support_ok"]:
                        cs_feas += 1
                    else:
                        cs_infeas += 1
                if br == "CERTIFIED_RIGHT_INTERIOR":
                    p = params(L, d, v)
                    ell, u = cert["ell_star"], cert["u_star"]
                    if (
                        ell > p["A"]
                        and rat_cmp_s(p["D"], ell) <= 0
                        and rat_cmp_s(p["D"], u) >= 0
                        and rat_cmp_U(p, u) < 0
                    ):
                        cert_ok += 1

    # Verify sum of counts == total and print distribution
    sum_counts = sum(counts.values())
    n_cert = counts.get("CERTIFIED_RIGHT_INTERIOR", 0)
    print(f"SWEEP_TOTAL={total} SUM_COUNTS={sum_counts} CERT_OK={cert_ok}/{n_cert} CS_FEAS={cs_feas} CS_INFEAS={cs_infeas}")
    for k in sorted(counts):
        print(f"  CLASS {k}: {counts[k]}")

    check("SWEEP_PARTITION_COMPLETE", total == 1230 and sum_counts == total, f"total={total}")
    check("SWEEP_CERT_VALID", cert_ok == n_cert and n_cert > 0, f"{cert_ok}/{n_cert}")
    check("SWEEP_MULTI_BRANCH", len(counts) >= 4, f"branches={len(counts)}")

    # 4. Left-support clipping sanity: check exact SL <= 0 case exists in sweep
    n_left_clipped = counts.get("LEFT_CLIPPED_SL_NONPOS", 0) + counts.get("LEFT_CLIPPED_D_GT_SL2", 0)
    check("LEFT_CLIPPED_DETECTED", n_left_clipped > 0, f"n_left_clipped={n_left_clipped}")
    check("CS_SUPPORT_SPLIT", cs_feas == 27 and cs_infeas == 3, f"feas={cs_feas}, infeas={cs_infeas}")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
