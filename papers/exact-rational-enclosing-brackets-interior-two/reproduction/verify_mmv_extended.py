"""Exact rational verifier for interior two-point and left-clipped
third-moment brackets on [0, 1] with full MAD d = E|X - mu|.

Uses strictly exact integer and Fraction arithmetic (fractions.Fraction,
math.isqrt, sys). No floating-point operations, no assert statements.
"""

from fractions import Fraction
from math import isqrt
import sys


def ceil_div(a, b):
    return -((-a) // b)


def is_exact_square(q):
    """Return rational sqrt(q) if q >= 0 is a perfect rational square, else None."""
    if q < 0:
        return None
    n, d = q.numerator, q.denominator
    rn = isqrt(n)
    rd = isqrt(d)
    if rn * rn == n and rd * rd == d:
        return Fraction(rn, rd)
    return None


def cmp_rat_sqrt(r, D):
    """Return -1 if r < sqrt(D), 0 if r == sqrt(D), +1 if r > sqrt(D) for D >= 0."""
    if r < 0:
        return -1
    diff = r * r - D
    if diff < 0:
        return -1
    if diff > 0:
        return 1
    return 0


def exact_sqrt_bracket_open(D, A, U):
    """Return unique minimum-denominator rational pair (ell, u) such that
    0 <= A < ell <= sqrt(D) <= u < U, using accelerated Stern-Brocot search.
    Caller guarantees 0 <= A < sqrt(D) < U.
    """
    sq = is_exact_square(D)
    if sq is not None:
        return sq, sq

    def search_left(lo, hi):
        # Find simplest rational in (A, sqrt(D))
        a, b = lo.numerator, lo.denominator
        c, d = hi.numerator, hi.denominator
        # Seed unimodular bounds [0/1, 1/0] containing (A, sqrt(D))
        a, b, c, d = 0, 1, 1, 0
        while True:
            m = Fraction(a + c, b + d)
            if m <= A:
                # Jump rightward: find largest t >= 1 with (a + t*c)/(b + t*d) <= A
                num = A.numerator * b - a * A.denominator
                den = c * A.denominator - A.numerator * d
                t = num // den
                if t < 1:
                    t = 1
                a += t * c
                b += t * d
            elif cmp_rat_sqrt(m, D) > 0:
                # Jump leftward while m > sqrt(D)
                c += a
                d += b
            else:
                return m

    def search_right(lo, hi):
        # Find simplest rational in (sqrt(D), U)
        a, b, c, d = 0, 1, 1, 0
        while True:
            m = Fraction(a + c, b + d)
            if m >= U:
                # Jump leftward while m >= U
                num = a * U.denominator - U.numerator * b
                den = U.numerator * d - c * U.denominator
                t = num // den
                if t < 1:
                    t = 1
                c += t * a
                d += t * b
            elif cmp_rat_sqrt(m, D) < 0:
                # Jump rightward while m < sqrt(D)
                a += c
                b += d
            else:
                return m

    ell = search_left(A, U)
    u = search_right(A, U)
    return ell, u


def make_params(L, d, v):
    R = Fraction(1) - L
    v2ptR = (R * R * d) / (2 * R - d)
    v2ptL = (L * L * d) / (2 * L - d) if 2 * L > d else None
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


def interior_2pt_certificate(L, d, v, require_support_guard=True):
    """Certify the BELOW_EDGE_INTERIOR_2PT branch with exact rational bracket."""
    p = make_params(L, d, v)
    R = p["R"]
    v2ptL = p["v2ptL"]
    W = v * (v - d * d) / (d * d)
    if W <= 0:
        return "NOT_INTERIOR_2PT", {}

    rhs_b = R - v / d
    ok_R = (rhs_b >= 0) and (W <= rhs_b * rhs_b)
    lhs_a = v / d - L
    ok_L = (lhs_a <= 0) or (lhs_a * lhs_a <= W)

    # Check equivalence with radical-free v2ptL condition
    if v2ptL is not None:
        ok_L_radfree = (v / d <= L) or (v >= v2ptL)
    else:
        ok_L_radfree = True

    if require_support_guard and not (ok_L and ok_R):
        return "INTERIOR_2PT_LEFT_INFEASIBLE", {
            "ok_L": ok_L,
            "ok_R": ok_R,
            "ok_L_radfree": ok_L_radfree,
            "W": W,
        }

    # Strict open lower bound A_rho and upper bound U_rho for rho = sqrt(W)
    A_rho = lhs_a if lhs_a > 0 else Fraction(0)
    U_rho = rhs_b
    if not (U_rho > 0 and A_rho < U_rho and A_rho * A_rho < W and W < U_rho * U_rho):
        # Boundary equality fallback (exact)
        sq = is_exact_square(W)
        if sq is not None:
            return "INTERIOR_2PT_EXACT", {"ell": sq, "u": sq, "mu3_lo": 2 * v * sq, "mu3_hi": 2 * v * sq}
        return "INTERIOR_2PT_BOUNDARY", {"ok_L": ok_L, "ok_R": ok_R}

    ell, u = exact_sqrt_bracket_open(W, A_rho, U_rho)
    return "INTERIOR_2PT_CERTIFIED", {
        "W": W,
        "A_rho": A_rho,
        "U_rho": U_rho,
        "ell": ell,
        "u": u,
        "mu3_lo": 2 * v * ell,
        "mu3_hi": 2 * v * u,
        "q_max": max(ell.denominator, u.denominator),
        "ok_L_radfree": ok_L_radfree,
    }


def left_clipped_audit(L, d, v):
    """Classify a LEFT_CLIPPED_D_GT_SL2 point via (L, R)-reflection and global cap."""
    p = make_params(L, d, v)
    R = p["R"]
    v_max_global = d / 2
    q = make_params(R, d, v)  # reflected Y = 1 - X
    v2ptL = q["v2ptR"]
    if v > v2ptL:
        ref_branch = "EXCEEDS_V2PT_L"
    elif v == v2ptL:
        ref_branch = "EXACT_V2PT_L"
    elif q["D"] < q["A"] ** 2:
        ref_branch = "REF_BELOW_KINK"
    elif q["P_v"] > 0:
        ref_branch = "REF_BELOW_EDGE"
    else:
        ref_branch = "REF_OTHER"
    v_ge_v2ptL = (v >= v2ptL) if (d > L and v2ptL is not None) else True
    return {
        "cap_ok": (v <= v_max_global),
        "v_ge_v2ptL": v_ge_v2ptL,
        "globally_feasible": (v <= v_max_global) and v_ge_v2ptL,
        "v_max_global": v_max_global,
        "v2ptL": v2ptL,
        "ref_branch": ref_branch,
    }


def run_checks(disable_support_guard=False):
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

    # 1. Closed-form exact perfect-square witness for interior 2pt law
    # Choose L=1/2, d=1/4, v=5/32 -> W = v(v-d^2)/d^2 = (5/32)*(3/32)/(1/16) = 15/64 (not square)
    # Choose L=1/2, d=1/4, v=1/15 -> a=1/5, b=1/3, W=(1/15)^2, mu3=2/225
    tag_sq, cert_sq = interior_2pt_certificate(
        Fraction(1, 2), Fraction(1, 4), Fraction(1, 15),
        require_support_guard=not disable_support_guard,
    )
    check(
        "EXACT_SQUARE_WITNESS",
        tag_sq == "INTERIOR_2PT_CERTIFIED" and cert_sq.get("ell") == Fraction(1, 15) and cert_sq.get("u") == Fraction(1, 15) and cert_sq.get("mu3_lo") == Fraction(2, 225),
        f"tag={tag_sq} ell={cert_sq.get('ell')} u={cert_sq.get('u')} mu3={cert_sq.get('mu3_lo')}",
    )

    # 2. Witness for left-support-infeasible interior 2pt point
    tag_inf, cert_inf = interior_2pt_certificate(
        Fraction(1, 5), Fraction(4, 15), Fraction(136, 1875),
        require_support_guard=not disable_support_guard,
    )
    check(
        "BE_LEFT_INFEAS_WITNESS",
        tag_inf == "INTERIOR_2PT_LEFT_INFEASIBLE" and cert_inf.get("ok_L") is False and cert_inf.get("ok_L_radfree") is False,
        f"tag={tag_inf} ok_L={cert_inf.get('ok_L')} ok_L_radfree={cert_inf.get('ok_L_radfree')}",
    )

    # 2b. Witness showing d > R breaks (v/d <= L) sufficiency in Theorem 1(1)
    L_cx, d_cx, v_cx = Fraction(9, 10), Fraction(3, 20), Fraction(27, 1000)
    R_cx = Fraction(1) - L_cx
    tag_cx, cert_cx = interior_2pt_certificate(
        L_cx, d_cx, v_cx, require_support_guard=not disable_support_guard
    )
    check(
        "THM1_D_GT_R_WITNESS",
        d_cx > R_cx and (v_cx / d_cx <= L_cx) and cert_cx.get("ok_R") is False and tag_cx == "INTERIOR_2PT_LEFT_INFEASIBLE",
        f"d>R={d_cx > R_cx} v/d<=L={v_cx / d_cx <= L_cx} ok_R={cert_cx.get('ok_R')} tag={tag_cx}",
    )

    # 2c. Witness showing LC_REF_BE point satisfies v <= d/2 yet fails v >= v_2pt^L
    lc_cx = left_clipped_audit(Fraction(1, 5), Fraction(4, 15), Fraction(424, 5625))
    check(
        "LC_REF_BE_INFEASIBLE_WITNESS",
        lc_cx["cap_ok"] is True and lc_cx["v_ge_v2ptL"] is False and lc_cx["globally_feasible"] is False and lc_cx["ref_branch"] == "REF_BELOW_EDGE",
        f"cap_ok={lc_cx['cap_ok']} v>=v2ptL={lc_cx['v_ge_v2ptL']} glob={lc_cx['globally_feasible']} ref={lc_cx['ref_branch']}",
    )

    # 3. Full 1,230-point sweep from H65
    means = [Fraction(1, 5), Fraction(3, 10), Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    ratios = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3), Fraction(5, 6)]

    be_total = 0
    be_cert = 0
    be_infeas = 0
    be_bracket_ok = 0
    be_radfree_match = 0
    lc_total = 0
    lc_cap_ok = 0
    lc_glob_feas = 0
    lc_glob_infeas = 0
    lc_ref_counts = {}
    max_q = 0

    for L in means:
        R = Fraction(1) - L
        for r in ratios:
            d = r * 2 * L * R
            v2ptR = (R * R * d) / (2 * R - d)
            for j in range(41):
                v = d * d + Fraction(j, 40) * (v2ptR - d * d)
                if v == d * d or v == v2ptR:
                    continue
                p = make_params(L, d, v)
                if p["D"] <= p["A"] ** 2:
                    continue
                if p["P_v"] > 0:
                    be_total += 1
                    tag, cert = interior_2pt_certificate(
                        L, d, v, require_support_guard=not disable_support_guard
                    )
                    if tag == "INTERIOR_2PT_LEFT_INFEASIBLE":
                        be_infeas += 1
                        if cert["ok_L"] == cert["ok_L_radfree"]:
                            be_radfree_match += 1
                    elif tag == "INTERIOR_2PT_CERTIFIED":
                        be_cert += 1
                        W = cert["W"]
                        ell, u = cert["ell"], cert["u"]
                        A_r, U_r = cert["A_rho"], cert["U_rho"]
                        ok = (
                            A_r < ell
                            and ell * ell <= W
                            and W <= u * u
                            and u < U_r
                            and cert["mu3_lo"] == 2 * v * ell
                            and cert["mu3_hi"] == 2 * v * u
                        )
                        if ok:
                            be_bracket_ok += 1
                        if cert["ok_L_radfree"]:
                            be_radfree_match += 1
                        if cert["q_max"] > max_q:
                            max_q = cert["q_max"]
                elif p["P_v"] < 0 and (p["S_L"] <= 0 or p["D"] > p["S_L"] ** 2):
                    lc_total += 1
                    lc = left_clipped_audit(L, d, v)
                    if lc["cap_ok"]:
                        lc_cap_ok += 1
                    if lc["globally_feasible"]:
                        lc_glob_feas += 1
                    else:
                        lc_glob_infeas += 1
                    rb = lc["ref_branch"]
                    lc_ref_counts[rb] = lc_ref_counts.get(rb, 0) + 1

    print(
        f"SWEEP_BE_TOTAL={be_total} BE_CERT={be_cert} BE_INFEAS={be_infeas} "
        f"BE_BRACKET_OK={be_bracket_ok}/{be_cert} RADFREE_MATCH={be_radfree_match}/{be_total} MAX_Q={max_q}"
    )
    print(f"SWEEP_LC_TOTAL={lc_total} LC_CAP_OK={lc_cap_ok}/{lc_total} LC_GLOB_FEAS={lc_glob_feas} LC_GLOB_INFEAS={lc_glob_infeas} LC_REF={sorted(lc_ref_counts.items())}")

    check("SWEEP_BE_COUNT", be_total == 233, f"got={be_total}")
    check("SWEEP_BE_SPLIT", be_cert == 228 and be_infeas == 5, f"cert={be_cert} infeas={be_infeas}")
    check("SWEEP_BE_BRACKETS_VALID", be_bracket_ok == 228, f"{be_bracket_ok}/228")
    check("SWEEP_RADFREE_EXACT_MATCH", be_radfree_match == 233, f"{be_radfree_match}/233")
    check("SWEEP_LC_COUNT", lc_total == 13, f"got={lc_total}")
    check("SWEEP_LC_FEASIBILITY_SPLIT", lc_cap_ok == 13 and lc_glob_feas == 9 and lc_glob_infeas == 4, f"cap_ok={lc_cap_ok}/13 feas={lc_glob_feas} infeas={lc_glob_infeas}")
    check(
        "SWEEP_LC_REF_SPLIT",
        lc_ref_counts.get("EXCEEDS_V2PT_L") == 9 and lc_ref_counts.get("REF_BELOW_EDGE") == 4,
        f"counts={sorted(lc_ref_counts.items())}",
    )

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    neg = "--negative" in sys.argv
    sys.exit(run_checks(disable_support_guard=neg))
