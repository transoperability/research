#!/usr/bin/env python3
"""Exact rational verification of skew lag contraction and mode-pair identities."""
import ast
from fractions import Fraction
import pathlib


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def terms_for_rate(r, gamma):
    if gamma is None:
        return [(Fraction(1), r, 0)]
    if gamma == r:
        return [(r * Fraction(1, 2), r, 1)]
    c = (gamma * gamma) / (gamma * gamma - r * r)
    return [(c, r, 0), (-c, gamma, 0)]


def compute_scalar_J_Omega(a, b, tau):
    gamma = None if tau == 0 else Fraction(1) / tau
    terms = terms_for_rate(a, gamma) + [(-c, r, p) for (c, r, p) in terms_for_rate(b, gamma)]
    J = Fraction(0)
    Om = Fraction(0)
    for c1, r1, p1 in terms:
        for c2, r2, p2 in terms:
            c = c1 * c2
            r = r1 + r2
            p = p1 + p2
            J += c * fact(p) / (r ** (p + 1))
            Om += 2 * c * fact(p + 1) / (r ** (p + 2))
    return J, Om


def check_scalar_contraction():
    rate_pairs = [
        (Fraction(1, 4), Fraction(1, 2)),
        (Fraction(1, 4), Fraction(1)),
        (Fraction(1, 4), Fraction(3, 2)),
        (Fraction(1, 4), Fraction(2)),
        (Fraction(1, 3), Fraction(2, 3)),
        (Fraction(1, 3), Fraction(1)),
        (Fraction(1, 3), Fraction(2)),
        (Fraction(1, 2), Fraction(1)),
        (Fraction(1, 2), Fraction(3, 2)),
        (Fraction(1, 2), Fraction(2)),
        (Fraction(1, 2), Fraction(3)),
        (Fraction(2, 3), Fraction(4, 3)),
        (Fraction(1), Fraction(2)),
        (Fraction(1), Fraction(3)),
        (Fraction(3, 2), Fraction(3)),
    ]
    # 10 correlation times including 0 and resonant values 1/r for r in {1/4, 1/3, 1/2, 2/3, 1, 3/2, 2, 3}
    taus = [
        Fraction(0),
        Fraction(1, 3),
        Fraction(1, 2),
        Fraction(2, 3),
        Fraction(1),
        Fraction(3, 2),
        Fraction(2),
        Fraction(3),
        Fraction(4),
        Fraction(8),
    ]
    require(len(rate_pairs) == 15 and len(taus) == 10, "unexpected grid size")

    adjacent_comparisons = 0
    for a, b in rate_pairs:
        prev_J = None
        prev_Om = None
        for tau in taus:
            J, Om = compute_scalar_J_Omega(a, b, tau)
            require(J > 0 and Om > 0, f"expected positive J, Om for ({a},{b}) at tau={tau}")
            if prev_J is not None:
                require(J < prev_J, f"J did not strictly decrease for ({a},{b}) at tau={tau}")
                require(Om < prev_Om, f"Omega did not strictly decrease for ({a},{b}) at tau={tau}")
                adjacent_comparisons += 1
            prev_J = J
            prev_Om = Om

    # Witness values for (a, b) = (1/2, 1) at tau in (0, 1, 2)
    j0, om0 = compute_scalar_J_Omega(Fraction(1, 2), Fraction(1), Fraction(0))
    j1, om1 = compute_scalar_J_Omega(Fraction(1, 2), Fraction(1), Fraction(1))
    j2, om2 = compute_scalar_J_Omega(Fraction(1, 2), Fraction(1), Fraction(2))
    require((j0, j1, j2) == (Fraction(1, 6), Fraction(43, 432), Fraction(11, 216)), "witness J mismatch")
    require((om0, om1, om2) == (Fraction(13, 18), Fraction(241, 432), Fraction(13, 36)), "witness Omega mismatch")

    # 60 zero-skew control cases (a == b across 6 rates and 10 correlation times)
    equal_rates = [Fraction(1, 4), Fraction(1, 3), Fraction(1, 2), Fraction(1), Fraction(3, 2), Fraction(2)]
    zero_controls = 0
    for r in equal_rates:
        for tau in taus:
            J, Om = compute_scalar_J_Omega(r, r, tau)
            require(J == 0 and Om == 0, f"expected zero skew for r={r}, tau={tau}")
            zero_controls += 1

    return adjacent_comparisons, zero_controls


def check_mode_pair_identities():
    pairs = [
        (Fraction(1, 2), Fraction(1)),
        (Fraction(1, 3), Fraction(3, 2)),
        (Fraction(2, 5), Fraction(7, 4)),
    ]
    taus = [Fraction(1, 5), Fraction(1, 2), Fraction(4), Fraction(8)]
    checked = 0
    for a, b in pairs:
        S = a + b
        K = a * a + 4 * a * b + b * b
        f0 = 2 * (b - a) / S
        j0 = 2 * (a - b) ** 2 / (a * b * S ** 3)
        o0 = 2 * (a - b) ** 2 * K / (a ** 2 * b ** 2 * S ** 4)
        prev_rj = Fraction(1)
        prev_ro = Fraction(1)
        for tau in taus:
            gamma = Fraction(1) / tau
            require(gamma != a and gamma != b, "non-resonant check grid violated")
            ua = gamma / (a + gamma)
            ub = gamma / (b + gamma)
            B = (ua + ub) / (a + b)
            ca = B + ub / (gamma - a)
            cb = -B - ua / (gamma - b)
            cg = -ub / (gamma - a) + ua / (gamma - b)
            require(ca + cb + cg == 0, "c_a + c_b + c_gamma != 0")

            terms = [(ca, a), (cb, b), (cg, gamma)]
            f = -sum(r * c for c, r in terms)
            j = sum(c1 * c2 / (r1 + r2) for c1, r1 in terms for c2, r2 in terms)
            o = sum(2 * c1 * c2 / ((r1 + r2) ** 2) for c1, r1 in terms for c2, r2 in terms)

            P = (1 + a * tau) * (1 + b * tau)
            N_J = 1 + 3 * S * tau + (3 * a * a + 7 * a * b + 3 * b * b) * tau ** 2 + S ** 3 * tau ** 3
            N_6 = (
                K
                + 4 * K * S * tau
                + 2 * (3 * a ** 4 + 20 * a ** 3 * b + 36 * a ** 2 * b ** 2 + 20 * a * b ** 3 + 3 * b ** 4) * tau ** 2
                + 4 * S * (a ** 4 + 9 * a ** 3 * b + 18 * a ** 2 * b ** 2 + 9 * a * b ** 3 + b ** 4) * tau ** 3
                + (a ** 6 + 20 * a ** 5 * b + 72 * a ** 4 * b ** 2 + 108 * a ** 3 * b ** 3 + 72 * a ** 2 * b ** 4 + 20 * a * b ** 5 + b ** 6) * tau ** 4
                + 4 * a * b * S ** 5 * tau ** 5
                + (a ** 2) * (b ** 2) * (S ** 4) * tau ** 6
            )
            require(f / f0 == Fraction(1) / P, "R_flux identity failed")
            require(j / j0 == N_J / (P ** 3), "R_J identity failed")
            require(o / o0 == N_6 / (K * P ** 4), "R_Omega identity failed")
            rj = j / j0
            ro = o / o0
            require(0 < rj < prev_rj and 0 < ro < prev_ro, "mode-pair ratio failed strict decrease")
            prev_rj = rj
            prev_ro = ro
            checked += 1
    return checked


def check_ast_hygiene():
    src = pathlib.Path(__file__).resolve().read_text(encoding="utf-8")
    tree = ast.parse(src)
    float_calls = 0
    float_consts = 0
    assert_nodes = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            assert_nodes += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_calls += 1
            elif node.func.id in ("eval", "exec"):
                eval_exec += 1
    require(float_calls == 0 and float_consts == 0 and assert_nodes == 0 and eval_exec == 0, "AST hygiene failed")
    return float_calls + float_consts, assert_nodes, eval_exec


def main():
    adj, zeros = check_scalar_contraction()
    mode_checks = check_mode_pair_identities()
    f_cnt, a_cnt, e_cnt = check_ast_hygiene()
    print(
        f"SKEW_CONTRACTION_PASS adjacent_comparisons={adj} zero_controls={zeros} "
        f"mode_pair_checks={mode_checks} ast={f_cnt}/{a_cnt}/{e_cnt}"
    )


if __name__ == "__main__":
    main()
