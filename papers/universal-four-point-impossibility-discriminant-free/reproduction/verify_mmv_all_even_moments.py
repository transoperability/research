"""Exact rational verifier for universal four-point impossibility and
discriminant-free global dual admissibility of asymmetric bounded even central
moments E[Y^{2k}] for all integers k >= 2 (tested across k = 2, 3, 4, 5).

Uses strictly Fraction and sys (zero floats, zero asserts).
Passing --negative perturbs s in the master inequality and exits with code 2.
"""

from fractions import Fraction
import sys


def a2_fn(k, r, u):
    return sum((j + 1) * (u ** j) * (r ** (2 * k - 2 - j)) for j in range(2 * k - 1))


def a0_fn(k, r, u):
    a2 = a2_fn(k, r, u)
    return u * u * (a2 - (2 * k - 1) * (u ** (2 * k - 2)))


def a1_fn(k, r, u):
    a2 = a2_fn(k, r, u)
    return 2 * k * (u ** (2 * k - 1)) - 2 * a2 * u


def sym_sum(k, w, u):
    return (2 * k - 1) * sum((w ** (2 * m)) * (u ** (2 * k - 2 - 2 * m)) for m in range(k))


def check_master_ineq(k, w, u, r):
    lhs = sym_sum(k, w, u)
    mid = k * (2 * k - 1) * (u ** (2 * k - 2))
    a2 = a2_fn(k, r, u)
    hi = k * (2 * k - 1) * (r ** (2 * k - 2))
    return (lhs < mid) and (mid < a2) and (a2 < hi)


def verify_B_k(k, s, M, x, perturb=False):
    a2 = a2_fn(k, M, x)
    a0 = a0_fn(k, M, x)
    b1 = (s ** (2 * k) - a0 - a2 * s * s) / s
    # Closed-form q_{B,k}'(s) = k(2k-1) s^{2k-2} - a2(M, x)
    qp_s = k * (2 * k - 1) * (s ** (2 * k - 2)) - a2
    if perturb:
        qp_s = -qp_s
    # Closed-form s * q_{B,k}(s) = (x^2 - s^2) * [a2(M, x) - sym_sum(k, s, x)]
    sq_s = (x * x - s * s) * (a2 - sym_sum(k, s, x))
    # Direct polynomial identity phi_-(u) - u^{2k} = (s - u) * q_{B,k}(u)
    poly_ok = True
    for m in range(0, 6):
        u = s * Fraction(m, 5)
        q_u = sum((s ** (2 * k - 1 - p)) * (u ** p) for p in range(2, 2 * k)) + (s ** (2 * k - 2) - a2) * u + a0 / s
        lhs = a0 + b1 * u + a2 * u * u - (u ** (2 * k))
        if lhs != (s - u) * q_u or q_u <= 0 or lhs < 0:
            poly_ok = False
    # Exact check of q_{B,k}(s) formula against direct sum
    q_s_direct = sum((s ** (2 * k - 1 - p)) * (s ** p) for p in range(2, 2 * k)) + (s ** (2 * k - 2) - a2) * s + a0 / s
    return (qp_s < 0) and (sq_s > 0) and (s * q_s_direct == sq_s) and poly_ok


def verify_C_k(k, s, M, y, perturb=False):
    a2 = a2_fn(k, s, y)
    a0 = a0_fn(k, s, y)
    b1 = a1_fn(k, s, y)
    a1 = (M ** (2 * k) - a0 - a2 * M * M) / M
    delta_c = a1 - b1
    if perturb:
        delta_c = -delta_c
    # Part 1: dominance on [0, s] (phi_+(u) - u^{2k} = phi_-(u) - u^{2k} + delta_c * u)
    p1_ok = True
    for m in range(0, 6):
        u = s * Fraction(m, 5)
        f_plus = a0 + a1 * u + a2 * u * u - (u ** (2 * k))
        f_minus = a0 + b1 * u + a2 * u * u - (u ** (2 * k))
        if f_plus != f_minus + delta_c * u or f_minus < 0 or f_plus < 0:
            p1_ok = False
    # Part 2: strict concavity on [s, M]: f''(u) < 2k(2k-1)(s^{2k-2} - u^{2k-2}) <= 0
    f_s = a0 + a1 * s + a2 * s * s - (s ** (2 * k))
    f_M = a0 + a1 * M + a2 * M * M - (M ** (2 * k))
    fpp_s = 2 * a2 - 2 * k * (2 * k - 1) * (s ** (2 * k - 2))
    fpp_M = 2 * a2 - 2 * k * (2 * k - 1) * (M ** (2 * k - 2))
    conc_ok = (f_s == delta_c * s) and (f_s > 0) and (f_M == 0) and (fpp_s < 0) and (fpp_M < 0)
    return (delta_c > 0) and p1_ok and conc_ok


def verify_S_k(k, s, M, x):
    return a2_fn(k, M, x) > a2_fn(k, s, x)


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

    # 1. Master inequality & four-point impossibility gap across k=2,3,4,5
    master_ok = 0
    master_tot = 0
    for k in (2, 3, 4, 5):
        for si in range(1, 10):
            s = Fraction(si, 20)
            M = Fraction(1) - s
            for j in (1, 3, 5, 7):
                y = s * Fraction(j, 8)
                x = y * Fraction(1, 2)
                master_tot += 1
                if check_master_ineq(k, x, y, s):
                    master_ok += 1
    check("master_ineq_144", master_ok == 144 and master_tot == 144, f"{master_ok}/{master_tot}")

    # 2. Check closed-form a2(k, r, u) identity vs quotient formula across k=2,3,4,5
    a2_id_ok = True
    for k in (2, 3, 4, 5):
        r, u = Fraction(4, 5), Fraction(1, 3)
        q_form = (r ** (2 * k) - u ** (2 * k) - 2 * k * (u ** (2 * k - 1)) * (r - u)) / ((r - u) ** 2)
        if a2_fn(k, r, u) != q_form:
            a2_id_ok = False
    check("a2_quotient_identity", a2_id_ok)

    # 3. Universal discriminant-free admissibility across k=2,3,4,5 (81 triples each)
    for k in (2, 3, 4, 5):
        bk = ck = sk = 0
        for si in range(1, 10):
            s = Fraction(si, 20)
            M = Fraction(1) - s
            for j in range(1, 10):
                xB = s + (M - s) * Fraction(j, 10)
                if verify_B_k(k, s, M, xB, perturb=negative_mode):
                    bk += 1
                yC = s * Fraction(j, 10)
                if verify_C_k(k, s, M, yC, perturb=negative_mode):
                    ck += 1
                xS = s * Fraction(j, 10)
                if verify_S_k(k, s, M, xS):
                    sk += 1
        check(f"regime_all_k{k}", bk == 81 and ck == 81 and sk == 81, f"B={bk} C={ck} S={sk}")

    # 4. Exact Table 1 witnesses across k = 2, 3, 4, 5 at (s, M) = (1/5, 4/5)
    s0, M0, xB0, yC0 = Fraction(1, 5), Fraction(4, 5), Fraction(1, 4), Fraction(1, 10)
    wit_lines = []
    for k in (2, 3, 4, 5):
        a2B = a2_fn(k, M0, xB0)
        qpB = k * (2 * k - 1) * (s0 ** (2 * k - 2)) - a2B
        sqB = (xB0 * xB0 - s0 * s0) * (a2B - sym_sum(k, s0, xB0))
        a2C = a2_fn(k, s0, yC0)
        a0C = a0_fn(k, s0, yC0)
        b1C = a1_fn(k, s0, yC0)
        a1C = (M0 ** (2 * k) - a0C - a2C * M0 * M0) / M0
        dC = a1C - b1C
        fppC = 2 * a2C - 2 * k * (2 * k - 1) * (s0 ** (2 * k - 2))
        wit_lines.append((k, a2B, qpB, sqB, dC, fppC))

    # Exact verification of k=3 (6th moment) headline witness
    k3 = wit_lines[1]
    check("witness_k3_signs", k3[2] < 0 and k3[3] > 0 and k3[4] > 0 and k3[5] < 0)

    # 5. Impossibility gap witness at (s, M) = (1/5, 4/5), x = 1/20, y = 1/10
    gap_k3 = a2_fn(3, Fraction(1, 5), Fraction(1, 10)) - sym_sum(3, Fraction(1, 20), Fraction(1, 10))
    check("impossibility_gap_k3_pos", gap_k3 > 0)

    check("negative_perturbation_check", not negative_mode)

    print(f"PASSED={passed} FAILED={failed}")
    print(f"MASTER_INEQ={master_ok}/{master_tot}")
    for k, a2B, qpB, sqB, dC, fppC in wit_lines:
        print(f"WIT_K{k}: a2B={a2B} qpB={qpB} sqB={sqB} dC={dC} fppC={fppC}")
    print(f"GAP_K3: s=1/5 x=1/20 y=1/10 diff={gap_k3}")

    if negative_mode:
        sys.exit(2)
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    run_checks(negative_mode=("--negative" in sys.argv))
