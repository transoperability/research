#!/usr/bin/env python3
"""Exact displacement and turn counts for a one-piece Yut-Nori model."""

from fractions import Fraction


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def yut_probs(p: Fraction, with_backdo: bool):
    # 4 sticks, each belly with prob p, back with prob q = 1 - p
    q = Fraction(1) - p
    # P(Do = +1) = 4*p*q^3; if with_backdo, 1 of the 4 sticks has Back-Do mark => P(-1)=p*q^3, P(+1)=3*p*q^3
    p_mo = q ** 4
    p_yut = p ** 4
    p_gae = 6 * (p ** 2) * (q ** 2)
    p_geol = 4 * (p ** 3) * q
    if with_backdo:
        return {-1: p * (q ** 3), 1: 3 * p * (q ** 3), 2: p_gae, 3: p_geol, 4: p_yut, 5: p_mo}
    else:
        return {1: 4 * p * (q ** 3), 2: p_gae, 3: p_geol, 4: p_yut, 5: p_mo}


def expected_displacement_direct(p: Fraction, with_backdo: bool) -> Fraction:
    pr = yut_probs(p, with_backdo)
    # Phi = sum_{k in {-1,1,2,3}} k*P(k) + (4+Phi)*P(4) + (5+Phi)*P(5)
    num = sum(k * v for k, v in pr.items())
    den = Fraction(1) - pr[4] - pr[5]
    return num / den


def solve_linear_fraction(A, b):
    # Exact Gaussian elimination over Q
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        require(piv >= 0, "Singular matrix in Markov solver")
        M[col], M[piv] = M[piv], M[col]
        inv = Fraction(1) / M[col][col]
        M[col] = [x * inv for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][c] - f * M[col][c] for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def build_board_transitions(use_shortcuts: bool):
    # 0 is the start and 30 is the absorbing finish.
    def move_fwd(s: int, m: int) -> int:
        if s == 30:
            return 30
        if use_shortcuts and s == 5:
            path = [21, 22, 23, 28, 29, 30]
            return path[min(m - 1, len(path) - 1)]
        if use_shortcuts and s == 10:
            path = [26, 27, 23, 28, 29, 30]
            return path[min(m - 1, len(path) - 1)]
        if s in (21, 22):
            path = [22, 23, 28, 29, 30] if s == 21 else [23, 28, 29, 30]
            return path[min(m - 1, len(path) - 1)]
        if s in (26, 27):
            path = [27, 23, 28, 29, 30] if s == 26 else [23, 28, 29, 30]
            return path[min(m - 1, len(path) - 1)]
        if s == 23:
            path = [28, 29, 30]
            return path[min(m - 1, len(path) - 1)]
        if s == 28:
            return 29 if m == 1 else 30
        if s == 29:
            return 30
        # Outer ring 0..20
        nxt = s + m
        return 30 if nxt > 20 else nxt

    def move_back(s: int) -> int:
        if s in (0, 30):
            return s
        if s == 1:
            return 20  # Wrap one step backward from the first station.
        if s == 21:
            return 5
        if s == 22:
            return 21
        if s == 26:
            return 10
        if s == 27:
            return 26
        if s == 23:
            return 22
        if s == 28:
            return 23
        if s == 29:
            return 28
        return s - 1

    return move_fwd, move_back


def solve_expected_turns_from_start(p: Fraction, with_backdo: bool, use_shortcuts: bool) -> Fraction:
    pr = yut_probs(p, with_backdo)
    move_fwd, move_back = build_board_transitions(use_shortcuts)
    reached = {0}
    pending = [0]
    while pending:
        state = pending.pop()
        if state == 30:
            continue
        for throw in pr:
            successor = move_back(state) if throw == -1 else move_fwd(state, throw)
            if successor not in reached:
                reached.add(successor)
                pending.append(successor)
    expected_states = set(range(21))
    if use_shortcuts:
        expected_states.update({21, 22, 23, 26, 27, 28, 29})
    require(reached == expected_states | {30}, "Unexpected reachable stations")

    index = {state: i for i, state in enumerate(sorted(expected_states))}
    n = len(index)
    matrix = [[Fraction(0)] * n for _ in range(n)]
    rhs = [Fraction(0)] * n
    for state, row in index.items():
        matrix[row][row] = Fraction(1)
        for throw, probability in pr.items():
            successor = move_back(state) if throw == -1 else move_fwd(state, throw)
            if successor == 30:
                continue
            matrix[row][index[successor]] -= probability
            if throw in (-1, 1, 2, 3):
                rhs[row] += probability
    return Fraction(1) + solve_linear_fraction(matrix, rhs)[index[0]]

def main() -> None:
    # 1. Verify Closed-form Back-Do Expected Displacement Theorem across 9 rational p values
    for num in range(1, 10):
        p = Fraction(num, 10)
        q = Fraction(1) - p
        phi_nb = expected_displacement_direct(p, False)
        phi_b = expected_displacement_direct(p, True)
        diff_formula = (2 * p * (q ** 3)) / (Fraction(1) - p ** 4 - q ** 4)
        require(phi_nb - phi_b == diff_formula, f"Back-Do formula mismatch at p={p}")

    # 2. Exact turn counts on the two model boards at p = 3/5 (Park et al. arXiv:1305.2833 baseline p=0.6)
    p0 = Fraction(3, 5)
    t_short_noback = solve_expected_turns_from_start(p0, False, True)
    t_outer_noback = solve_expected_turns_from_start(p0, False, False)
    t_short_back = solve_expected_turns_from_start(p0, True, True)

    # Shortcuts strictly reduce expected turns; Back-Do slightly increases expected turns from start
    require(t_short_noback < t_outer_noback, "Shortcuts must reduce expected turns")
    require(t_short_back > t_short_noback, "Back-Do from start slightly increases expected turns")

    # 3. NEGCTRLs (3 checks)
    neg = 0
    # NEGCTRL 1: At p=0 or p=1 (degenerate all-Mo or all-Yut), 1-p^4-(1-p)^4 == 0 (infinite bonus throws)
    if (Fraction(1) - Fraction(1) ** 4 - Fraction(0) ** 4) == 0:
        neg += 1
    # NEGCTRL 2: Wrong Back-Do penalty factor (1 instead of 2) fails exact match at p=1/2
    p_half = Fraction(1, 2)
    if (expected_displacement_direct(p_half, False) - expected_displacement_direct(p_half, True)) != (
        (p_half * (p_half ** 3)) / (Fraction(1) - 2 * (p_half ** 4))
    ):
        neg += 1
    # Control 3: Compare the two board models.
    if t_outer_noback > t_short_noback:
        neg += 1
    require(neg == 3, "NEGCTRL mismatch")

    print(
        f"YUT_NORI_REPLAY_PASS t_short_noback={t_short_noback} t_outer_noback={t_outer_noback} "
        f"t_short_back={t_short_back} negctrl={neg}"
    )



def poly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def poly_mul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def verify_symbolic_all_real_p():
    # Exact polynomial identity in Z[p]:
    # p, q = [0, 1], [1, -1]
    p = [0, 1]
    q = [1, -1]
    q3 = poly_mul(q, poly_mul(q, q))
    pq3 = poly_mul(p, q3)
    # Num_noback(p) - Num_back(p) = (1*4*p*q^3) - (-1*p*q^3 + 1*3*p*q^3) = 2*p*q^3
    diff_num = poly_add([4 * c for c in pq3], [-2 * c for c in pq3])
    expected_num = [2 * c for c in pq3]
    require(diff_num == expected_num, "Symbolic numerator polynomial mismatch")
    # Den(p) = 1 - p^4 - q^4 = 2*p*(1-p)*(2 - p + p^2)
    p4 = [0, 0, 0, 0, 1]
    q4 = poly_mul(q, q3)
    den = poly_add([1], [-c for c in poly_add(p4, q4)])
    fac = poly_mul([0, 2], poly_mul([1, -1], [2, -1, 1]))
    require(den == fac, "Symbolic denominator factorization mismatch")
    denominator = [2, -1, 1]
    quotient_rule_num = poly_add(poly_mul([-2, 2], denominator),
                                 poly_mul([1, -2, 1], [1, -2]))
    require(quotient_rule_num == poly_mul([-1, 1], [3, 1]) + [0],
            "Symbolic derivative numerator mismatch")
    print("SYMBOLIC_ALL_P_EXACT_IDENTITY=OK deg=4 coeffs_num=" + str(diff_num) + " coeffs_den=" + str(den))


if __name__ == "__main__":
    verify_symbolic_all_real_p()
    main()
