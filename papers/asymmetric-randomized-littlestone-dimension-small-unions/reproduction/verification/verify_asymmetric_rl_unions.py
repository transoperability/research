#!/usr/bin/env python3
"""
Exact rational read-only verifier for SELF-24760124-H2 (1.0.0):
Asymmetric randomized Littlestone dimension RL_p(U_j(m)) (max recurrence) for p in {1/3, 1/2, 2/3}.

Pure exact integer and Fraction arithmetic:
- 0 float literals/calls, 0 assert statements, 0 / or // operators,
  0 augmented division/modulo assignments, 0 eval/exec, 0 os imports, 0 file writes.
"""

from fractions import Fraction
from functools import lru_cache


def is_uj(mask, m, j):
    runs = 0
    prev = 0
    for i in range(m):
        bit = (mask >> i) & 1
        if bit == 1 and prev == 0:
            runs += 1
            if runs > j:
                return False
        prev = bit
    return True


def gen_uj(m, j):
    return tuple(mask for mask in range(1 << m) if is_uj(mask, m, j))


def solve_rl_p(H_tuple, m, p):
    cost = 2 * p * (1 - p)
    one_minus_p = 1 - p

    @lru_cache(maxsize=None)
    def dp(H):
        if len(H) <= 1:
            return Fraction(0, 1)
        best = None
        for x in range(m):
            h0 = tuple(h for h in H if ((h >> x) & 1) == 0)
            h1 = tuple(h for h in H if ((h >> x) & 1) == 1)
            if not h0 or not h1:
                continue
            val = cost + one_minus_p * dp(h0) + p * dp(h1)
            if best is None or val > best:
                best = val
        return best

    val = dp(H_tuple)
    opt_roots = []
    for x in range(m):
        h0 = tuple(h for h in H_tuple if ((h >> x) & 1) == 0)
        h1 = tuple(h for h in H_tuple if ((h >> x) & 1) == 1)
        if not h0 or not h1:
            continue
        v = cost + one_minus_p * dp(h0) + p * dp(h1)
        if v == val:
            opt_roots.append(x + 1)
    return val, opt_roots


def expected_puncture_delta(n, k, p):
    if k == 0:
        return 2 * p * ((1 - p) ** n)
    if k == n:
        return 2 * (p ** n) * (1 - p)
    m_factor = p if p <= (1 - p) else (1 - p)
    return 2 * (p ** k) * ((1 - p) ** (n - k)) * m_factor


def check_info_bound_exact(val, H_size, a, b):
    p = Fraction(a, b)
    cost = 2 * p * (1 - p)
    ratio = Fraction(val.numerator * cost.denominator, val.denominator * cost.numerator)
    N = ratio.numerator
    D = ratio.denominator
    lhs = b ** (b * N)
    rhs = (H_size ** (b * D)) * (a ** (a * N)) * ((b - a) ** ((b - a) * N))
    return lhs <= rhs


def main():
    p_params = [(1, 3), (1, 2), (2, 3)]
    checks = 0
    failures = []

    # 1. Verify Proposition 1 (single-puncture law under max) exhaustively for 1 <= n <= 5
    for a, b in p_params:
        p = Fraction(a, b)
        cost = 2 * p * (1 - p)
        for n in range(1, 6):
            full = tuple(range(1 << n))
            for w in range(1 << n):
                H_punc = tuple(h for h in full if h != w)
                k = w.bit_count()
                val, opt_roots = solve_rl_p(H_punc, n, p)
                exp_val = cost * n - expected_puncture_delta(n, k, p)
                checks += 1
                if val != exp_val:
                    failures.append(f"Puncture mismatch n={n}, w={w}, p={p}: {val} != {exp_val}")
                if n >= 2 and 1 <= k <= n - 1:
                    if 2 * a > b and k == 1:
                        exp_roots = [i + 1 for i in range(n) if ((w >> i) & 1) == 0]
                    elif 2 * a < b and k == n - 1:
                        exp_roots = [i + 1 for i in range(n) if ((w >> i) & 1) == 1]
                    else:
                        exp_roots = list(range(1, n + 1))
                    checks += 1
                    if opt_roots != exp_roots:
                        failures.append(f"Puncture roots mismatch n={n}, w={w}, p={p}: {opt_roots} != {exp_roots}")

    # 2. Verify monotonicity counterexample from min-vs-max correction (now holds under max)
    h_sub = tuple(h for h in range(16) if (h & 1) == 1)  # {1} x {0,1}^3
    h_sup = h_sub + (0,)                                # plus 0000
    for a, b in p_params:
        p = Fraction(a, b)
        v_sub, _ = solve_rl_p(h_sub, 4, p)
        v_sup, _ = solve_rl_p(h_sup, 4, p)
        checks += 1
        if v_sub > v_sup:
            failures.append(f"Monotonicity failed p={p}: {v_sub} > {v_sup}")

    # 3. Verify U_1(m), U_2(m) for 0 <= m <= 8 and U_3(m) for 0 <= m <= 6
    for a, b in p_params:
        p = Fraction(a, b)
        u1_vals = {}
        for m in range(0, 9):
            u1 = gen_uj(m, 1)
            u2 = gen_uj(m, 2)
            v1, r1 = solve_rl_p(u1, m, p)
            v2, r2 = solve_rl_p(u2, m, p)
            u1_vals[m] = v1

            # Check Proposition 2 (exact integer information-theoretic bound)
            checks += 1
            if not check_info_bound_exact(v1, len(u1), a, b):
                failures.append(f"Info bound failed U1 m={m}, p={p}")
            checks += 1
            if not check_info_bound_exact(v2, len(u2), a, b):
                failures.append(f"Info bound failed U2 m={m}, p={p}")

            # Check Proposition 3 (block-product lower bound)
            l2 = max(u1_vals[k1] + u1_vals[m - k1] for k1 in range(m + 1))
            checks += 1
            if v2 < l2:
                failures.append(f"Lower bound failed U2 m={m}, p={p}: {v2} < {l2}")

            print(
                f"ROW p={a}/{b} m={m} u1_sz={len(u1)} u2_sz={len(u2)} "
                f"RL_U1={v1} r1={r1} RL_U2={v2} r2={r2} L2={l2} gap={v2 - l2}"
            )

        # Verify U_3(m) saturation for 0 <= m <= 6
        cost = 2 * p * (1 - p)
        for m in range(0, 7):
            u3 = gen_uj(m, 3)
            v3, r3 = solve_rl_p(u3, m, p)
            checks += 1
            if v3 != cost * m:
                failures.append(f"U3 saturation failed m={m}, p={p}: {v3} != {cost * m}")

    # 4. Direct product additivity check on U_1(2) x U_1(3)
    for a, b in p_params:
        p = Fraction(a, b)
        u1_2 = gen_uj(2, 1)
        u1_3 = gen_uj(3, 1)
        v_2, _ = solve_rl_p(u1_2, 2, p)
        v_3, _ = solve_rl_p(u1_3, 3, p)
        prod = tuple((h1 | (h2 << 2)) for h1 in u1_2 for h2 in u1_3)
        v_prod, _ = solve_rl_p(prod, 5, p)
        checks += 1
        if v_prod != v_2 + v_3:
            failures.append(f"Product additivity failed p={p}: {v_prod} != {v_2 + v_3}")

    print(f"CHECKS={checks} FAILURES={len(failures)}")
    if failures:
        for err in failures:
            print("FAIL:", err)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
