#!/usr/bin/env python3
"""
Exact pure-Fraction dual-mode verifier for:
  Exact Quadratic-Surd Width-Optimal and Grid-Optimal Precision Certification
  for Mean-MAD-Variance Third-Moment Envelopes (v1.0.0)

Strict exact-arithmetic hygiene:
  - imports: fractions.Fraction, math.isqrt, sys only
  - zero float literals, float(), round(), math.sqrt(), assert, eval/exec
  - dual-mode identical stdout under normal and -O execution
"""
from fractions import Fraction
from math import isqrt
import sys


def frac_is_square_and_root(q):
    """Exact rational perfect-square check using integer isqrt."""
    if q < 0:
        return (False, Fraction(0))
    if q == 0:
        return (True, Fraction(0))
    sn = isqrt(q.numerator)
    sd = isqrt(q.denominator)
    if sn * sn == q.numerator and sd * sd == q.denominator:
        return (True, Fraction(sn, sd))
    return (False, Fraction(0))


def sqrt_floor_scaled(q, M):
    """Return exact integer floor(M * sqrt(q)) for rational q >= 0, int M >= 1."""
    num = q.numerator * M * M
    den = q.denominator
    val = num // den
    r = isqrt(val)
    while (r + 1) * (r + 1) * den <= num:
        r += 1
    while r * r * den > num:
        r -= 1
    return r


def sign_surd(x, y, D):
    """
    Exact sign of x + y * sqrt(D) in {-1, 0, +1}
    for rationals x, y and rational D >= 0.
    """
    if y == 0 or D == 0:
        if x > 0:
            return 1
        if x < 0:
            return -1
        return 0
    if x == 0:
        return 1 if y > 0 else -1
    if x > 0 and y > 0:
        return 1
    if x < 0 and y < 0:
        return -1
    # Opposite signs: compare x^2 and y^2 * D
    diff = x * x - y * y * D
    if diff == 0:
        return 0
    if x > 0:
        return 1 if diff > 0 else -1
    return -1 if diff > 0 else 1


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


def branch_guard_strict(p):
    """Return True iff a < L (strict interior left-support contact)."""
    return p["S_L"] > 0 and p["D"] < p["S_L"] * p["S_L"]


def branch_guard_weak(p):
    """Return True iff a <= L."""
    return p["S_L"] >= 0 and p["D"] <= p["S_L"] * p["S_L"]


def is_strict_interior(p):
    """Certified strict INT_RIGHT: v in [d^2, v2ptR), D > A^2, P(v) < 0, a < L."""
    return (
        p["d"] * p["d"] <= p["v"] < p["v2ptR"]
        and p["D"] > p["A"] * p["A"]
        and P_edge(p, p["v"]) < 0
        and branch_guard_strict(p)
    )


def width_optimal_ok(p, k):
    """
    Exact necessary-and-sufficient radical-free predicate:
      min(s - A, s_e - s) > 10^{-k}
    """
    h = Fraction(1, 10 ** k)
    A = p["A"]
    D = p["D"]
    K = p["K"]
    R = p["R"]
    B = p["B"]
    C = p["C"]
    v = p["v"]
    if D <= (A + h) * (A + h):
        return False
    a_h = v - h * h / K
    b_h = -2 * h / K
    # w = a_h + b_h * sqrt(D) > 0
    if sign_surd(a_h, b_h, D) <= 0:
        return False
    # P(w) = [-4R(a_h^2 + b_h^2 D) + B a_h + C] + b_h(B - 8R a_h) sqrt(D) < 0
    px = -4 * R * (a_h * a_h + b_h * b_h * D) + B * a_h + C
    py = b_h * (B - 8 * R * a_h)
    return sign_surd(px, py, D) < 0


def grid_bracket(D, k):
    M = 10 ** k
    n = sqrt_floor_scaled(D, M)
    ell = Fraction(n, M)
    if ell * ell == D:
        u = ell
    else:
        u = Fraction(n + 1, M)
    return (ell, u)


def grid_optimal_ok(p, k, require_support=False):
    """
    Exact necessary-and-sufficient decimal bracket predicate:
      A < ell <= sqrt(D) <= u < s_e
    If require_support=True, also enforces u <= S_L (contact closure).
    """
    ell, u = grid_bracket(p["D"], k)
    if ell <= p["A"]:
        return False
    W = (p["C0"] - u * u) / p["K"]
    if W <= 0:
        return False
    if P_edge(p, W) >= 0:
        return False
    if require_support and (p["S_L"] < 0 or u > p["S_L"]):
        return False
    return True


def first_k_width(p, k_max=20):
    for k in range(1, k_max + 1):
        if width_optimal_ok(p, k):
            return k
    return -1


def first_k_grid(p, k_max=20, require_support=False):
    for k in range(1, k_max + 1):
        if grid_optimal_ok(p, k, require_support=require_support):
            return k
    return -1


def S_lin_val(p, v):
    D = p["C0"] - p["K"] * v
    return (D + p["R"] ** 4) / (2 * p["R"] ** 2)


def S_her_val(p, v):
    D = p["C0"] - p["K"] * v
    R4 = p["R"] ** 4
    x = D / R4
    return p["R"] ** 2 * (x * x + 6 * x + 1) / (4 * (x + 1))


def first_k_heron(p, k_max=20):
    """Conservative H61 quartic Heron precision certificate k_her."""
    R = p["R"]
    B = p["B"]
    C = p["C"]
    K = p["K"]
    C0 = p["C0"]
    A = p["A"]
    v = p["v"]
    s_her = S_her_val(p, v)
    for k in range(1, k_max + 1):
        h = Fraction(1, 10 ** k)
        # Need sqrt(D) - A > h (use exact D > (A+h)^2)
        if p["D"] <= (A + h) * (A + h):
            continue
        # Conservative upper bound on s using S_her: w_lb = v - (2 h s_her + h^2)/K
        w_lb = v - (2 * h * s_her + h * h) / K
        if w_lb > 0 and P_edge(p, w_lb) < 0:
            return k
    return -1


def first_k_linear(p, k_max=20):
    """Conservative H59 tangent-secant linear precision certificate k_lin."""
    A = p["A"]
    K = p["K"]
    v = p["v"]
    s_lin = S_lin_val(p, v)
    for k in range(1, k_max + 1):
        h = Fraction(1, 10 ** k)
        if p["D"] <= (A + h) * (A + h):
            continue
        w_lb = v - (2 * h * s_lin + h * h) / K
        if w_lb > 0 and P_edge(p, w_lb) < 0:
            return k
    return -1


def verify_edge_algebraic_identity(mu, d, v):
    """
    Verify Theorem 1 algebraic identities directly in pure Fraction:
      1) alpha^2 - beta^2 * D == -4 R^3 (2R - d)^2 P_edge(v)
      2) s_edge rational check via exact discriminant identity:
         B^2 + 16 R C == d^2 (R + d)^2 (R^2 + 6 R d + d^2)
    """
    p = params(mu, d, v)
    R = p["R"]
    D = p["D"]
    alpha = R * (-R ** 3 * d + 5 * R ** 2 * d ** 2 - 8 * R ** 2 * v + 4 * R * d * v)
    beta = R * d * (R + d)
    lhs1 = alpha * alpha - beta * beta * D
    rhs1 = -4 * R ** 3 * (2 * R - d) ** 2 * P_edge(p, v)
    lhs2 = p["B"] * p["B"] + 16 * R * p["C"]
    rhs2 = d * d * (R + d) ** 2 * (R * R + 6 * R * d + d * d)
    return (lhs1 == rhs1) and (lhs2 == rhs2)


def verify_s_edge_scaled_3_1():
    """Verify exact s_edge = ((2R-d)*sqrt(R^2+6Rd+d^2) - d(R+d))/2 at scaled (R,d)=(3,1)."""
    R = Fraction(3)
    d = Fraction(1)
    # R^2+6Rd+d^2 = 9+18+1 = 28; 2R-d = 5; d(R+d) = 4
    # s_edge = (5*sqrt(28) - 4)/2
    # s_edge^2 = (25*28 + 16 - 40*sqrt(28))/4 = (716 - 40*sqrt(28))/4 = 179 - 10*sqrt(28)
    # Check v_edge = (B + sqrt(B^2+16RC))/(8R) where B = d(d^2+4Rd-R^2) = 1*(1+12-9) = 4
    # B^2+16RC = 16 + 16*3*9 = 16 + 432 = 448 = 16*28 => sqrt = 4*sqrt(28)
    # v_edge = (4 + 4*sqrt(28))/24 = (1 + sqrt(28))/6
    # D(v_edge) = R^4 + 4R^3 d - 4R(2R-d)*v_edge = 81 + 108 - 60*(1+sqrt(28))/6 = 189 - 10 - 10*sqrt(28) = 179 - 10*sqrt(28)
    rat_s_sq = Fraction(25 * 28 + 16, 4)
    rad_s_sq = Fraction(-40, 4)
    rat_D_edge = (R ** 4 + 4 * R ** 3 * d) - 4 * R * (2 * R - d) * Fraction(1, 6)
    rad_D_edge = -4 * R * (2 * R - d) * Fraction(1, 6)
    return (rat_s_sq == 179 and rat_D_edge == 179 and rad_s_sq == -10 and rad_D_edge == -10)


def run_all():
    passed = 0
    failed = 0

    def check(name, ok, detail=""):
        nonlocal passed, failed
        if ok:
            passed += 1
            print(f"PASS {name}" + (f": {detail}" if detail else ""))
        else:
            failed += 1
            print(f"FAIL {name}" + (f": {detail}" if detail else ""))

    # 1. Exact edge identity & scaled (3,1) verification
    ok1 = verify_edge_algebraic_identity(Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000))
    check("C01_edge_identity_WIR_HER_DROP_61", ok1, "alpha^2-beta^2*D == -4R^3(2R-d)^2 P(v)")

    ok2 = verify_edge_algebraic_identity(Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370))
    check("C02_edge_identity_GRID_BEATS_WIDTH", ok2)

    ok3 = verify_s_edge_scaled_3_1()
    check("C03_s_edge_scaled_3_1", ok3, "s_edge^2 = 179 - 10*sqrt(28) == D(v_edge)")

    # 2. H58 CL_LEFT counterexample for unguarded branch condition
    p_cl = params(Fraction(1, 5), Fraction(3, 10), Fraction(1, 8))
    unguarded_ok = (p_cl["v"] < p_cl["v2ptR"]) and (P_edge(p_cl, p_cl["v"]) < 0) and (p_cl["D"] > p_cl["A"] * p_cl["A"])
    guarded_ok = is_strict_interior(p_cl)
    check(
        "C04_CL_LEFT_branch_guard",
        unguarded_ok and (not guarded_ok) and p_cl["v2ptR"] == Fraction(48, 325) and p_cl["D"] == Fraction(63, 125) and p_cl["S_L"] ** 2 == Fraction(289, 625),
        f"v2ptR={p_cl['v2ptR']}, D={p_cl['D']} > S_L^2={p_cl['S_L']**2}",
    )

    # 3. GRID_BEATS_WIDTH canonical witness
    p_gw = params(Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370))
    kw_gw = first_k_width(p_gw)
    kg_gw = first_k_grid(p_gw, require_support=True)
    ell_gw, u_gw = grid_bracket(p_gw["D"], kg_gw)
    check(
        "C05_GRID_BEATS_WIDTH_separation",
        is_strict_interior(p_gw) and kw_gw == 4 and kg_gw == 3 and ell_gw == Fraction(53, 200) and u_gw == Fraction(133, 500),
        f"k_width={kw_gw}, k_grid={kg_gw}, bracket=[{ell_gw},{u_gw}]",
    )

    # 4. Canonical H60 / H61 witnesses comparison
    p_61 = params(Fraction(2, 5), Fraction(1, 5), Fraction(457, 10000))
    kl_61 = first_k_linear(p_61)
    kh_61 = first_k_heron(p_61)
    kw_61 = first_k_width(p_61)
    kg_61 = first_k_grid(p_61, require_support=True)
    check(
        "C06_WIR_HER_DROP_61_chain",
        is_strict_interior(p_61) and kg_61 <= kw_61 <= kh_61 <= kl_61,
        f"k_lin={kl_61}, k_her={kh_61}, k_width={kw_61}, k_grid={kg_61}",
    )

    p_60 = params(Fraction(2, 5), Fraction(1, 5), Fraction(229, 5000))
    kl_60 = first_k_linear(p_60)
    kh_60 = first_k_heron(p_60)
    kw_60 = first_k_width(p_60)
    kg_60 = first_k_grid(p_60, require_support=True)
    check(
        "C07_WIR_EDGE_DROP_60_chain",
        is_strict_interior(p_60) and kg_60 <= kw_60 <= kh_60 <= kl_60,
        f"k_lin={kl_60}, k_her={kh_60}, k_width={kw_60}, k_grid={kg_60}",
    )

    # 5. Monotonicity & strict dominance sweep across certified strict-interior cases
    mus = [Fraction(2, 5), Fraction(9, 20), Fraction(1, 2)]
    d_fracs = [Fraction(1, 6), Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(2, 3)]
    sweep_n = 0
    grid_strictly_better = 0
    width_beats_heron = 0
    order_ok = True
    surd_exact_ok = True
    for mu in mus:
        L = mu
        R = Fraction(1) - mu
        for df in d_fracs:
            d = df * (2 * mu * R)
            if d <= 0 or d >= 2 * mu * R or d >= 2 * R:
                continue
            v2 = R * R * d / (2 * R - d)
            for num in range(1, 20):
                v = d * d + (v2 - d * d) * Fraction(num, 20)
                p = params(mu, d, v)
                if not is_strict_interior(p):
                    continue
                sweep_n += 1
                kw = first_k_width(p, 12)
                kg = first_k_grid(p, 12, require_support=True)
                kh = first_k_heron(p, 12)
                kl = first_k_linear(p, 12)
                if not (1 <= kg <= kw <= kh <= kl):
                    order_ok = False
                if kg < kw:
                    grid_strictly_better += 1
                if kw < kh:
                    width_beats_heron += 1
                # Direct verification that kw-1 fails width_optimal_ok and kg-1 fails grid_optimal_ok
                if kw > 1 and width_optimal_ok(p, kw - 1):
                    surd_exact_ok = False
                if kg > 1 and grid_optimal_ok(p, kg - 1, require_support=True):
                    surd_exact_ok = False

    check(
        "C08_sweep_ordering_and_optimality",
        sweep_n >= 40 and order_ok and surd_exact_ok,
        f"cases={sweep_n}, grid_lt_width={grid_strictly_better}, width_lt_heron={width_beats_heron}",
    )

    # 6. Direct endpoint-mass check for grid bracket endpoints at GRID_BEATS_WIDTH
    ell_check = ell_gw > p_gw["A"]
    W_u = (p_gw["C0"] - u_gw * u_gw) / p_gw["K"]
    pR_pos_u = (W_u > 0) and (P_edge(p_gw, W_u) < 0) and (u_gw <= p_gw["S_L"])
    ell_prev, u_prev = grid_bracket(p_gw["D"], 2)
    W_prev = (p_gw["C0"] - u_prev * u_prev) / p_gw["K"]
    prev_fails = (ell_prev <= p_gw["A"]) or (W_prev <= 0) or (P_edge(p_gw, W_prev) >= 0)
    check(
        "C09_GRID_BEATS_WIDTH_direct_endpoints",
        ell_check and pR_pos_u and prev_fails,
        f"k=3 u={u_gw} P(W_u)<0; k=2 bracket=[{ell_prev},{u_prev}] fails",
    )

    # 7. Exact width-optimal negative check at k=3 for GRID_BEATS_WIDTH
    check(
        "C10_GRID_BEATS_WIDTH_width_k3_fails",
        (not width_optimal_ok(p_gw, 3)) and width_optimal_ok(p_gw, 4),
        "width(k=3)=False, width(k=4)=True",
    )

    # 8. Exact square handling in frac_is_square_and_root and grid_bracket
    is_sq, rt = frac_is_square_and_root(Fraction(121, 1600))
    ell_sq2, u_sq2 = grid_bracket(Fraction(121, 1600), 2)
    ell_sq3, u_sq3 = grid_bracket(Fraction(121, 1600), 3)
    check(
        "C11_exact_square_bracket",
        is_sq and rt == Fraction(11, 40)
        and ell_sq2 == Fraction(27, 100) and u_sq2 == Fraction(7, 25)
        and ell_sq3 == u_sq3 == Fraction(11, 40),
        f"sqrt(121/1600)={rt}, k=2:[{ell_sq2},{u_sq2}], k=3:[{ell_sq3},{u_sq3}]",
    )

    # 9. Quadratic-surd sign tester boundary checks
    check(
        "C12_sign_surd_exact_cases",
        sign_surd(Fraction(3), Fraction(-1), Fraction(9)) == 0
        and sign_surd(Fraction(3), Fraction(-1), Fraction(8)) == 1
        and sign_surd(Fraction(3), Fraction(-1), Fraction(10)) == -1
        and sign_surd(Fraction(-3), Fraction(1), Fraction(8)) == -1
        and sign_surd(Fraction(-3), Fraction(1), Fraction(10)) == 1,
        "5 boundary surd sign cases exact",
    )

    print(f"SUMMARY PASSED={passed} FAILED={failed}")
    return 0 if failed == 0 else 1


def run_negative_control():
    # Intentionally claim k=2 succeeds for GRID_BEATS_WIDTH and k=3 succeeds for width-opt
    p_gw = params(Fraction(1, 2), Fraction(1, 54), Fraction(217, 386370))
    bad_grid = grid_optimal_ok(p_gw, 2, require_support=True)
    bad_width = width_optimal_ok(p_gw, 3)
    if (not bad_grid) and (not bad_width):
        print("NEGATIVE_CONTROL_REJECTED: grid(k=2)=False width(k=3)=False")
        return 2
    return 0


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        sys.exit(run_negative_control())
    sys.exit(run_all())
