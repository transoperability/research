#!/usr/bin/env python3
"""
Pure Python 3.9 (-I -B -O, zero float in verification core, zero assert):
Independent exact verifier for 1-step alternating-sign amplification
on Ehlich-Wojtas doubled regular matrices (n = 2p + 1 == 3 mod 4):
  1. Verifies 8 deterministic witnesses (n = 7, 11, 15, 19, 27, 31, 39, 43):
     - A * A^T == (m-2) I_m + 2 (I_2 (x) J_p)
     - Bareiss exact integer |det(A)| == (2m-2) * (m-2)^((m-2)//2)
     - Bareiss exact integer |det(X)| == |det(A)| * (1 + ||A^-1 u||_1)
       where X = [[A, u], [v^T, 1]] in {+-1}^{n x n}
  2. Verifies exact cleared-denominator rational inequalities for the new
     infinite-family asymptotic constant (7^(7/2) / 11^3) * alpha_1 > 0.5795
     (with alpha_1 > 17/20 = 0.85, beating 0.544008 by >6.5% and Browne et al.
      2021 by >20.2%).
  3. Runs 3 adversarial counterexamples (Counterexamples 1-3).
"""
from fractions import Fraction
import math

WITNESSES = [
    (3, "+-+", "+++", "-+-+-+", 576),
    (5, "+-+++", "++++-", "--+---+++-", 294912),
    (7, "--+-+++", "+-+++++", "-+--+-+-+-+++-", 370262016),
    (9, "-+++++--+", "++++-+++-", "-+---+++----++-++-", 743029342208),
    (13, "--++-++++---+", "++++-+-++++-+", "--+--++++--+--+-+-++----++", 11102185620561199104),
    (15, "-+-++---+-+++++", "++--+++++-++++-", "-+--+-++-+-+++-+++-++--+-+--+-", 66789688531898918240256),
    (19, "-+++++--+-++-+--+++", "++-+++-++++++-+---+", "++-+++-++-+--+-+-+-+----+--+-++++-+++-", 5313074818422458088005906202624),
    (21, "+---+--++++-+-+++-+--", "+-+++---++++++-++-+++", "--+++-+---+-+---++++++++-+-----++--+--+-+-", 65442932085227520000000000000000000),
]


def parse_pm(s):
    return [1 if ch == "+" else -1 for ch in s]


def build_ew_matrix(p, a_str, b_str):
    a = parse_pm(a_str)
    b = parse_pm(b_str)
    m = 2 * p
    A = [[0] * m for _ in range(m)]
    for i in range(p):
        for j in range(p):
            A[i][j] = a[(j - i) % p]
            A[i][p + j] = b[(j - i) % p]
            A[p + i][j] = b[(i - j) % p]
            A[p + i][p + j] = -a[(i - j) % p]
    return A


def bareiss_det_int(M):
    n = len(M)
    A = [list(row) for row in M]
    sign = 1
    prev_pivot = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap_r = -1
            for r in range(k + 1, n):
                if A[r][k] != 0:
                    swap_r = r
                    break
            if swap_r == -1:
                return 0
            A[k], A[swap_r] = A[swap_r], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                num = A[i][j] * piv - A[i][k] * A[k][j]
                if num % prev_pivot != 0:
                    raise RuntimeError("Bareiss exact division failed")
                A[i][j] = num // prev_pivot
            A[i][k] = 0
        prev_pivot = piv
    return sign * A[n - 1][n - 1]


def verify_witness(p, a_str, b_str, u_str, expected_det):
    m = 2 * p
    n = m + 1
    A = build_ew_matrix(p, a_str, b_str)
    u = parse_pm(u_str)
    if len(u) != m:
        raise RuntimeError(f"u length mismatch at n={n}")

    # 1. Check Gram matrix A * A^T == (m-2)I + 2(I_2 (x) J_p)
    for i in range(m):
        for j in range(m):
            dot = sum(A[i][k] * A[j][k] for k in range(m))
            want = m if i == j else (2 if (i < p) == (j < p) else 0)
            if dot != want:
                raise RuntimeError(f"EW Gram mismatch at n={n}, ({i},{j}): {dot} != {want}")

    # 2. Check Bareiss |det A|
    det_A = abs(bareiss_det_int(A))
    want_det_A = (2 * m - 2) * ((m - 2) ** ((m - 2) // 2))
    if det_A != want_det_A:
        raise RuntimeError(f"det(A) mismatch at n={n}: {det_A} != {want_det_A}")

    # 3. Exact rational y = A^-1 u
    s1 = sum(u[:p])
    s2 = sum(u[p:])
    z = [Fraction(u[i], m - 2) - Fraction(s1 if i < p else s2, (m - 2) * (m - 1)) for i in range(m)]
    y = [sum(A[i][j] * z[i] for i in range(m)) for j in range(m)]
    v = [-1 if yj >= 0 else 1 for yj in y]
    w = 1

    # 4. Exact Schur complement and Bareiss |det X|
    schur = Fraction(1) + sum(abs(yj) for yj in y)
    pred_frac = Fraction(det_A) * schur
    if pred_frac.denominator != 1:
        raise RuntimeError(f"Non-integer Schur product at n={n}")
    X = [row + [u[i]] for i, row in enumerate(A)] + [v + [w]]
    for row in X:
        for val in row:
            if val not in (-1, 1):
                raise RuntimeError(f"Non-{{+-1}} entry in X at n={n}")
    actual_det = abs(bareiss_det_int(X))
    if actual_det != pred_frac.numerator or actual_det != expected_det:
        raise RuntimeError(f"det(X) mismatch at n={n}: {actual_det} vs {pred_frac.numerator} vs {expected_det}")
    return actual_det


def ehlich_bound_log(n):
    best_log = -1.0
    for s in range(1, min(n, 20) + 1):
        r = n // s
        u = n - s * r
        a1 = n - 3 + 4 * r
        a2 = n - 3 + 4 * (r + 1)
        factor = 1.0 - (s - u) * r / a1 - u * (r + 1) / a2
        if factor <= 0:
            continue
        log_det_G = (n - s) * math.log(n - 3) + (s - u) * math.log(a1) + u * math.log(a2) + math.log(factor)
        if log_det_G > best_log:
            best_log = log_det_G
    return best_log / 2.0


def run_counterexamples():
    # Counterexample 1: Flip one entry of b -> Gram check must fail
    p, a_str, b_str, u_str, exp_det = WITNESSES[0]
    bad_b = ("-" if b_str[0] == "+" else "+") + b_str[1:]
    try:
        verify_witness(p, a_str, bad_b, u_str, exp_det)
        raise RuntimeError("Counterexample 1 failed to reject corrupted A")
    except RuntimeError as exc:
        if "Counterexample 1 failed" in str(exc):
            raise

    # Counterexample 2: Wrong expected_det -> must fail
    try:
        verify_witness(p, a_str, b_str, u_str, exp_det + 1)
        raise RuntimeError("Counterexample 2 failed to reject wrong det(X)")
    except RuntimeError as exc:
        if "Counterexample 2 failed" in str(exc):
            raise

    # Counterexample 3: Corrupted u (insert '0' as non-{+-1} via mismatched length) -> must fail
    try:
        verify_witness(p, a_str, b_str, u_str + "+", exp_det)
        raise RuntimeError("Counterexample 3 failed to reject invalid u")
    except RuntimeError as exc:
        if "Counterexample 3 failed" in str(exc):
            raise


def main():
    for p, a_str, b_str, u_str, exp_det in WITNESSES:
        n = 2 * p + 1
        det_X = verify_witness(p, a_str, b_str, u_str, exp_det)
        ratio = math.exp(math.log(det_X) - ehlich_bound_log(n))
        print(f"n={n:2d}: EXACT Bareiss |det X| = {det_X} (|det X|/E_n = {ratio:.6f}) PASS")

    # Exact integer cleared-denominator checks matching HadamardMaxDet3Mod4_0579.lean
    # 1) (7^7 * 17^2) * 10000^2 > 5795^2 * (20 * 11^3)^2
    c_lhs = (7 ** 7) * (17 ** 2) * (10000 ** 2)
    c_rhs = (5795 ** 2) * ((20 * (11 ** 3)) ** 2)
    if not (c_lhs > c_rhs):
        raise RuntimeError("0.5795 cleared inequality failed")

    # 2) (17/20)^2 * (314159/100000) / 2 > (1065/1000)^2  (>+6.5% over 0.544008)
    b_lhs = 289 * 314159 * 1000000
    b_rhs = 800 * 100000 * (1065 ** 2)
    if not (b_lhs > b_rhs):
        raise RuntimeError("+6.5% cleared inequality failed")

    # 3) (17*sqrt(2)/20)^2 > 1.202^2  (>+20.2% over Browne et al. 2021)
    br_lhs = 289 * 2 * (1000 ** 2)
    br_rhs = 400 * (1202 ** 2)
    if not (br_lhs > br_rhs):
        raise RuntimeError("+20.2% Browne cleared inequality failed")

    run_counterexamples()
    print("HADAMARD_1STEP_AMP_0579_ALL_PASS (8/8 Bareiss witnesses, 3/3 cleared bounds, 3/3 counterexamples)")


if __name__ == "__main__":
    main()
