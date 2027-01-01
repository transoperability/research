#!/usr/bin/env python3
"""
Exact pure-Fraction dual-mode verifier for:
  Unified Multi-Branch Exact Rational Dispatcher with Contact Guards
  and Minimum-Denominator Brackets for Mean-MAD-Variance Third-Moment Envelopes

Strict hygiene:
  - imports: fractions.Fraction, sys only (unused math.isqrt removed)
  - zero float literals, float(), round(), math.sqrt(), assert, eval/exec
  - fail-closed CLI parsing (only [] or ["--negative"]; exit 2 otherwise)
  - dual-mode identical stdout under -I -B and -I -B -O execution
"""
from fractions import Fraction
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
    """Exact right-endpoint 2-point law {L - a, 1}."""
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
    for the right-branch domain L in (0, 1/2], d in (0, 2LR).
    (For L > 1/2, reflect X -> 1 - X, exchanging endpoints and negating mu3.)
    Returns (branch_name, certificate_dict).
    """
    # 1. Domain guards
    if not (Fraction(0) < L < Fraction(1)):
        return "INFEASIBLE_MEAN", {}
    if L > Fraction(1, 2):
        return "REFLECT_TO_RIGHT_BRANCH", {"reflected_L": Fraction(1) - L}
    R = Fraction(1) - L
    if not (Fraction(0) < d < 2 * L * R):
        return "OUTSIDE_OPEN_MAD_DOMAIN", {}
    p = params(L, d, v)
    v_lo = d * d
    v_hi = p["v2ptR"]
    if v < v_lo:
        return "INFEASIBLE_VAR_LOW", {"v_lo": v_lo}
    if v > v_hi:
        return "EXCEEDS_V2PT_R", {"v2ptR": v_hi}

    # 2. Exact boundary two-point laws
    if v == v_lo:
        ok_sup = (d <= L and d <= R)
        cert = {"support_ok": ok_sup}
        if ok_sup:
            cert["mu3"] = Fraction(0)
        return "EXACT_CAUCHY_SCHWARZ", cert
    if v == v_hi:
        v_chk, mu3_r, sup_ok = exact_2pt_right_moment(L, d)
        return "EXACT_TWO_POINT_RIGHT", {
            "v_chk": v_chk, "mu3": mu3_r, "support_ok": sup_ok
        }

    # 3. Strict interior variance: d^2 < v < v2ptR
    D = p["D"]
    A2 = p["A"] * p["A"]
    pv = P_edge(p, v)
    SL = p["S_L"]

    # Defensive guards (provably unreachable on d in (0, 2LR), v < v2ptR)
    if D < A2:
        return "BELOW_KINK_GUARD", {"D_minus_A2": D - A2, "P_v": pv}
    if D == A2:
        return "EXACT_KINK_CONTACT", {"A": p["A"], "P_v": pv}

    if pv > 0:
        return "BELOW_EDGE_INTERIOR_2PT", {"P_v": pv, "D_minus_A2": D - A2}
    if pv == 0:
        return "EXACT_EDGE_CONTACT", {"P_v": pv, "S_L": SL}

    # Defensive guard (provably unreachable since S_L = R^2 + 4LR - 2d > R^2 > 0)
    if SL <= 0:
        return "LEFT_CLIPPED_SL_NONPOS", {"S_L": SL}
    SL2 = SL * SL
    if D > SL2:
        return "LEFT_CLIPPED_D_GT_SL2", {"D_minus_SL2": D - SL2, "S_L": SL}
    if D == SL2:
        return "EXACT_LEFT_CONTACT", {"S_L": SL, "D": D}

    # 4. Certified strict interior right-endpoint branch
    ell_star = sb_simplest(lambda r: r > p["A"], lambda r: rat_cmp_s(D, r) <= 0)
    u_star = sb_simplest(lambda r: rat_cmp_s(D, r) >= 0, lambda r: rat_cmp_U(p, r) < 0)
    return "CERTIFIED_RIGHT_INTERIOR", {
        "ell_star": ell_star,
        "u_star": u_star,
        "q_max": max(ell_star.denominator, u_star.denominator),
    }


def is_minimal_lower(p, ell):
    """Exhaustive check that no rational with smaller denominator lies in (A, sqrt(D)]."""
    A, D = p["A"], p["D"]
    for q in range(1, ell.denominator):
        # smallest integer n with n/q > A
        n = (A.numerator * q) // A.denominator + 1
        while Fraction(n, q) * Fraction(n, q) <= D:
            return False
    return True


def is_minimal_upper(p, u):
    """Exhaustive check that no rational with smaller denominator lies in [sqrt(D), U)."""
    D = p["D"]
    for q in range(1, u.denominator):
        # largest integer n with n/q < S_L (quick upper bound)
        SL = p["S_L"]
        n_hi = (SL.numerator * q - 1) // SL.denominator
        n = n_hi
        while n >= 0 and Fraction(n, q) * Fraction(n, q) >= D:
            if rat_cmp_U(p, Fraction(n, q)) < 0:
                return False
            n -= 1
    return True


def run_negative_control():
    """Bypass the left-support guard on CL_LEFT_GUARD and show no valid u < U exists."""
    p = params(Fraction(1, 5), Fraction(3, 10), Fraction(1, 8))
    D = p["D"]
    SL = p["S_L"]
    SL2 = SL * SL
    # Without the guard, D > S_L^2 implies s = sqrt(D) > S_L >= U, so [s, U) is empty.
    empty_upper = (D > SL2)
    print(f"NEGATIVE_CONTROL_UNGUARDED CL_LEFT_GUARD D={D} SL={SL} SL2={SL2} D_gt_SL2={empty_upper}")
    if empty_upper:
        print("NEGATIVE_CONTROL_NO_VALID_BRACKET: bypassing left-support guard yields empty [sqrt(D), U)")
        return 2
    return 0


def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        sys.exit(run_negative_control())
    elif args != []:
        print(f"ERROR unexpected arguments: {args}", file=sys.stderr)
        sys.exit(2)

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

    # 1. Exact 2-point right-endpoint algebraic check against closed form
    for L, d in [(Fraction(2, 5), Fraction(1, 5)), (Fraction(1, 2), Fraction(1, 6)), (Fraction(9, 20), Fraction(33, 400))]:
        R = Fraction(1) - L
        v_2pt = R * R * d / (2 * R - d)
        mu3_cf = 2 * R ** 3 * d * (R - d) / ((2 * R - d) ** 2)
        v_chk, mu3_r, sup_ok = exact_2pt_right_moment(L, d)
        check(
            f"EXACT_2PT_{L}_{d}",
            v_chk == v_2pt and mu3_r == mu3_cf and sup_ok and mu3_r > 0,
            f"v={v_2pt} mu3={mu3_r}",
        )

    # 2. Named multi-branch witness matrix (incl. contact witnesses and L > 1/2 reflection)
    cases = [
        ("INFEAS_MEAN", Fraction(0), Fraction(1, 10), Fraction(1, 100), "INFEASIBLE_MEAN", lambda c: True),
        ("REFLECT_GT_HALF", Fraction(4, 5), Fraction(1, 5), Fraction(16, 175), "REFLECT_TO_RIGHT_BRANCH", lambda c: c.get("reflected_L") == Fraction(1, 5)),
        ("OPEN_MAD_BOUNDARY", Fraction(1, 2), Fraction(1, 2), Fraction(1, 4), "OUTSIDE_OPEN_MAD_DOMAIN", lambda c: True),
        ("INFEAS_VAR_LOW", Fraction(2, 5), Fraction(1, 5), Fraction(1, 30), "INFEASIBLE_VAR_LOW", lambda c: True),
        ("EXCEEDS_V2PT_R", Fraction(2, 5), Fraction(1, 5), Fraction(1, 10), "EXCEEDS_V2PT_R", lambda c: c.get("v2ptR") == Fraction(9, 125)),
        ("EXACT_CS", Fraction(2, 5), Fraction(1, 5), Fraction(1, 25), "EXACT_CAUCHY_SCHWARZ", lambda c: c.get("support_ok") is True and c.get("mu3") == 0),
        ("EXACT_2PT_R", Fraction(2, 5), Fraction(1, 5), Fraction(9, 125), "EXACT_TWO_POINT_RIGHT", lambda c: c.get("mu3") == Fraction(108, 3125)),
        ("CL_LEFT_GUARD", Fraction(1, 5), Fraction(3, 10), Fraction(1, 8), "LEFT_CLIPPED_D_GT_SL2", lambda c: c.get("D_minus_SL2") == Fraction(26, 625)),
        ("EXACT_LEFT_CONTACT", Fraction(1, 5), Fraction(3, 10), Fraction(27, 200), "EXACT_LEFT_CONTACT", lambda c: c.get("S_L") == Fraction(17, 25) and c.get("D") == Fraction(289, 625)),
        ("EXACT_EDGE_CONTACT", Fraction(1, 5), Fraction(6, 25), Fraction(3, 50), "EXACT_EDGE_CONTACT", lambda c: c.get("P_v") == 0 and c.get("S_L") == Fraction(4, 5)),
        ("MAX_CF_OVER_OPT", Fraction(2, 5), Fraction(6, 25), Fraction(6651, 100000), "CERTIFIED_RIGHT_INTERIOR", lambda c: c.get("ell_star") == Fraction(2, 5) and c.get("u_star") == Fraction(7, 16)),
        ("GRID_BEATS_WIDTH", Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370), "CERTIFIED_RIGHT_INTERIOR", lambda c: c.get("ell_star") == Fraction(5, 19) and c.get("u_star") == Fraction(21, 79)),
        ("BELOW_EDGE_SAMPLE", Fraction(2, 5), Fraction(1, 5), Fraction(1, 24), "BELOW_EDGE_INTERIOR_2PT", lambda c: c.get("P_v") == Fraction(7, 150000)),
        ("CS_INFEAS_SUPPORT", Fraction(1, 5), Fraction(4, 15), Fraction(16, 225), "EXACT_CAUCHY_SCHWARZ", lambda c: c.get("support_ok") is False and "mu3" not in c),
    ]
    for name, L, d, v, expected, pred in cases:
        br, cert = exact_dispatch(L, d, v)
        check(f"BRANCH_{name}", br == expected and pred(cert), f"got={br} cert={cert}")

    # 3. 1,230-point sweep (L <= 1/2) + Gift-A identities + Gift-C minimality
    Ls = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    fracs = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]
    counts = {}
    total = 0
    cert_ok = 0
    min_ok = 0
    gift_a_ok = 0
    cs_feas = 0
    cs_infeas = 0
    for L in Ls:
        R = Fraction(1) - L
        d_max = 2 * L * R
        for fr in fracs:
            d = fr * d_max
            p0 = params(L, d, d * d)
            v_hi = p0["v2ptR"]
            p_hi = params(L, d, v_hi)
            if (
                p0["S_L"] == R * R + 4 * L * R - 2 * d
                and p0["S_L"] > R * R
                and p_hi["D"] == p0["A"] * p0["A"]
                and (R * d / (2 * R - d)) <= L
            ):
                gift_a_ok += 1

            v_lo = d * d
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
                        if is_minimal_lower(p, ell) and is_minimal_upper(p, u):
                            min_ok += 1

    sum_counts = sum(counts.values())
    n_cert = counts.get("CERTIFIED_RIGHT_INTERIOR", 0)
    print(f"SWEEP_TOTAL={total} SUM_COUNTS={sum_counts} CERT_OK={cert_ok}/{n_cert} MIN_OK={min_ok}/{n_cert} GIFT_A={gift_a_ok}/30 CS_FEAS={cs_feas} CS_INFEAS={cs_infeas}")
    for k in sorted(counts):
        print(f"  CLASS {k}: {counts[k]}")

    check("SWEEP_PARTITION_COMPLETE", total == 1230 and sum_counts == total, f"total={total}")
    check("SWEEP_CERT_VALID", cert_ok == n_cert and n_cert > 0, f"{cert_ok}/{n_cert}")
    check("SWEEP_BRACKET_MINIMAL", min_ok == n_cert and n_cert > 0, f"{min_ok}/{n_cert}")
    check("GIFT_A_IDENTITIES", gift_a_ok == 30, f"{gift_a_ok}/30")
    check("LEFT_CLIPPED_DETECTED", counts.get("LEFT_CLIPPED_D_GT_SL2", 0) == 13, f"n={counts.get('LEFT_CLIPPED_D_GT_SL2', 0)}")
    check("CS_SUPPORT_SPLIT", cs_feas == 27 and cs_infeas == 3, f"feas={cs_feas}, infeas={cs_infeas}")

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
