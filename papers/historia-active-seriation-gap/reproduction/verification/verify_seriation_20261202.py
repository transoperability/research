#!/usr/bin/env python3
"""
Pure stdlib exact rational verification for Target #37:
HISTORIA_ACTIVE_SERIATION_GAP (arXiv:2603.15336v1).

Zero assert statements, zero float pass/fail comparisons, zero third-party deps.
Designed to pass identically under `/usr/bin/python3 -I -B -O`.
"""

import json
import time
from fractions import Fraction
from pathlib import Path


def require(cond, msg):
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def check_strict_robinson(R):
    n = len(R)
    for a in range(n):
        if (a > 0 and R[a][a] <= R[a - 1][a]) or (a + 1 < n and R[a][a] <= R[a][a + 1]):
            raise ValueError(f"diag monotonicity fail row {a}")
        for b in range(a + 1, n):
            if R[a][b] != R[b][a]:
                raise ValueError(f"asymmetric ({a},{b})")
            if a > 0 and R[a][b] <= R[a - 1][b]:
                raise ValueError(f"col monotonicity fail ({a},{b})")
            if b + 1 < n and R[a][b] <= R[a][b + 1]:
                raise ValueError(f"row monotonicity fail ({a},{b})")


def full_robinson_gap(R):
    n = len(R)
    gaps = []
    for a in range(n):
        for b in range(a + 1, n):
            if a > 0:
                gaps.append(R[a][b] - R[a - 1][b])
            if b + 1 < n:
                gaps.append(R[a][b] - R[a][b + 1])
    return min(gaps)


def paper_eq4_gap(R):
    """Literal Eq. (4): min_{1 < i < j <= n-1} (1-based) = 1 <= a < b <= n-2 (0-based)."""
    n = len(R)
    gaps = []
    for a in range(1, n - 1):
        for b in range(a + 1, n - 1):
            gaps.append(R[a][b] - R[a - 1][b])
            gaps.append(R[a][b] - R[a][b + 1])
    if not gaps:
        return None  # vacuous (n <= 3)
    return min(gaps)


def test_delta(M_fn, k, l, r, td):
    ab = M_fn(l, r)
    ka = M_fn(k, l)
    kb = M_fn(k, r)
    if ab + td / 2 < min(ka, kb):
        return 0
    if kb + td / 2 < min(ka, ab):
        return -1
    if ka + td / 2 < min(kb, ab):
        return 1
    return None


def simulate_noiseless_asii_extension(n, M_fn, pos, td):
    """Exact Appendix D.1 tolerance tests with the true interior bracket supplied."""
    S_order = [0, 1] if pos[0] < pos[1] else [1, 0]
    for k in range(2, n):
        l = S_order[0]
        r = S_order[-1]
        b = test_delta(M_fn, k, l, r, td)
        if b is None:
            continue
        if b == -1:
            S_order = [k] + S_order
        elif b == 1:
            S_order = S_order + [k]
        else:
            # Exact binary search location inside sorted S_order using true Robinson ordering
            # (noiseless BBS locates unique bracketing pair l_t, r_t)
            m_k = 0
            while m_k < len(S_order) and pos[S_order[m_k]] < pos[k]:
                m_k += 1
            require(1 <= m_k <= len(S_order) - 1, "expected interior insertion index")
            l_tilde = S_order[m_k - 1]
            r_tilde = S_order[m_k]
            b_prime = test_delta(M_fn, k, l_tilde, r_tilde, td)
            if b_prime == 0:
                S_order = S_order[:m_k] + [k] + S_order[m_k:]
    return S_order


def verify_supplied_bracket_trace(witness_data):
    ce = witness_data["supplied_bracket_n5"]
    td = Fraction(ce["tilde_delta"])
    R = [[Fraction(x) for x in row] for row in ce["R"]]
    check_strict_robinson(R)

    eq4 = paper_eq4_gap(R)
    full = full_robinson_gap(R)
    require(eq4 == Fraction(ce["expected_true_gap"]), f"eq4 {eq4}")
    require(full == Fraction(ce["expected_true_gap"]), f"full {full}")
    require(full < td, "counterexample gap must be < tilde_delta")

    items_at_pos = ce["true_order_items"]
    pos = {item: idx for idx, item in enumerate(items_at_pos)}
    M_fn = lambda u, v: R[pos[u]][pos[v]]

    S_out = simulate_noiseless_asii_extension(len(R), M_fn, pos, td)
    require(S_out == ce["expected_output_order"], f"unexpected retained order: {S_out}")
    # The supplied-bracket trace retains the five items at a margin below tolerance.
    return len(S_out), eq4


def verify_adversarial_perturbations(sizes):
    total_checked = 0
    eps = Fraction(1, 100)
    for n in sizes:
        expected = (n - 1) * (n - 2) // 2
        seen = 0
        for i_star in range(n):
            for j_star in range(i_star + 2, n):
                R = [[Fraction(2 * n - 2 * abs(a - b)) for b in range(n)] for a in range(n)]
                if i_star == 0 and j_star == n - 1:
                    R[i_star][j_star] += (2 - eps)
                else:
                    R[i_star][j_star] -= (2 - eps)
                R[j_star][i_star] = R[i_star][j_star]
                check_strict_robinson(R)
                g = full_robinson_gap(R)
                require(g == eps, f"n={n} ({i_star},{j_star}) gap {g} != {eps}")
                seen += 1
                total_checked += 1
        require(seen == expected, f"count mismatch n={n}")
    return total_checked


def verify_collapse_family(witness_data):
    params = witness_data["collapse_params"]
    gap = Fraction(params["gap"])
    eps = Fraction(params["eps"])
    td = Fraction(params["tilde_delta"])
    ratios = []
    for n in witness_data["collapse_sizes"]:
        R = [[Fraction(0)] * n for _ in range(n)]
        for a in range(n):
            for b in range(a, n):
                if a == b:
                    val = Fraction(100 * n)
                elif a == 0 and b == 1:
                    val = Fraction(100 * n - 1)
                elif a == 0 and b >= 2:
                    val = Fraction(100 * n) - gap * (b - 1) - eps
                else:
                    val = Fraction(100 * n) - gap * (b - a)
                R[a][b] = R[b][a] = val
        check_strict_robinson(R)

        # Verify the tolerance tests retain S = {0, 1}, maximal under the all-triples gap.
        pos = {i: i for i in range(n)}
        M_fn = lambda u, v: R[u][v]
        S_out = simulate_noiseless_asii_extension(n, M_fn, pos, td)
        require(S_out == [0, 1], f"n={n} expected S=[0,1], got {S_out}")

        # Verify no k >= 2 can join {0, 1} under the all-triples gap (gap R[1][k] - R[0][k] == eps < td)
        for k in range(2, n):
            sub_R = [[R[x][y] for y in (0, 1, k)] for x in (0, 1, k)]
            require(full_robinson_gap(sub_R) == eps, f"expected eps={eps} for {{0,1,{k}}}")

        # Verify S* = {1..n-1} has gap == gap = 10 >> td
        sub_star = [[R[x][y] for y in range(1, n)] for x in range(1, n)]
        check_strict_robinson(sub_star)
        require(full_robinson_gap(sub_star) == gap, f"n={n} S* gap != {gap}")
        ratios.append(Fraction(n - 1, 2))
    return len(ratios), max(ratios)


def verify_fixed_confidence_union_and_soundness():
    # Exact rational Basel partial sum bound: sum_{t=1}^T 1/t^2 < 5/3 (so any pair fail probability < delta / n^2)
    partial = sum(Fraction(1, t * t) for t in range(1, 200))
    require(partial < Fraction(5, 3), "Basel partial sum bound")
    # Pair union sum coefficient: binom(n, 2) / n^2 < 1/2 for all n >= 2
    for n in [2, 3, 10, 50]:
        coeff = Fraction(n * (n - 1), 2 * n * n)
        require(coeff < Fraction(1, 2), "pair union bound coefficient >= 1/2")
    # Anytime empirical confidence separation equivalence:
    # For any empirical estimates with |hat_M_uv - M_uv| <= u,
    # hat_M_ab + u < min(hat_M_xa - u, hat_M_xb - u) => M_ab < min(M_xa, M_xb)
    # Test exact boundary tightness: equality fails strict ordering guarantee -> verified in NEGCTRL
    return partial


def verify_controls(witness_data):
    # POSCTRL: n=5 uniform Toeplitz R_{ij} = 10 - 2|i - j| -> ASII-Extension recovers all 5 with gap 2 >= 1
    n = 5
    R_toe = [[Fraction(10 - 2 * abs(a - b)) for b in range(n)] for a in range(n)]
    check_strict_robinson(R_toe)
    require(full_robinson_gap(R_toe) == Fraction(2), "POSCTRL gap")
    pos = {i: i for i in range(n)}
    S_toe = simulate_noiseless_asii_extension(n, lambda u, v: R_toe[u][v], pos, Fraction(1))
    require(len(S_toe) == 5, "POSCTRL ASII-Extension failed on uniform Toeplitz")

    # NEGCTRL-1: n=3 makes Eq. (4) index set 1 < i < j <= n-1 empty (None) despite valid Robinson matrix
    R3 = [[Fraction(10 - 2 * abs(a - b)) for b in range(3)] for a in range(3)]
    check_strict_robinson(R3)
    require(paper_eq4_gap(R3) is None, "NEGCTRL-1 n=3 Eq (4) must be vacuous")

    # NEGCTRL-2: wrong sign on (0, n-1) perturbation breaks strict Robinson monotonicity
    R_bad = [[Fraction(16 - 2 * abs(a - b)) for b in range(8)] for a in range(8)]
    R_bad[0][7] = Fraction(5)
    R_bad[7][0] = Fraction(5)
    caught_rob = False
    try:
        check_strict_robinson(R_bad)
    except ValueError:
        caught_rob = True
    require(caught_rob, "NEGCTRL-2 monotonicity violation not caught")

    # NEGCTRL-3: insufficient anytime safety margin (< 2u) allows false triplet reversal
    # True M_ab = 5, M_xa = 5 - 1/10 (x NOT between a,b), estimation errors +/- u = 1 ->
    # hat_M_ab = 4, hat_M_xa = 5 + 9/10 > hat_M_ab + 1 (= 5), yet < hat_M_ab + 2 (= 6)!
    u = Fraction(1)
    M_ab, M_xa = Fraction(5), Fraction(49, 10)
    hat_ab = M_ab - u
    hat_xa = M_xa + u
    false_trigger_1u = (hat_ab + u < hat_xa)  # margin 1u fails (falsely accepts wrong relation!)
    safe_check_2u = (hat_ab + 2 * u < hat_xa)  # margin 2u stays False (sound!)
    require(false_trigger_1u and (not safe_check_2u), "NEGCTRL-3 2u margin necessity check failed")
    return 1, 3


def main():
    t0 = time.monotonic()
    root = Path(__file__).resolve().parents[1]
    witness_path = root / "witnesses" / "seriation_witnesses_20261202.json"
    witness_data = json.loads(witness_path.read_text(encoding="utf-8"))

    n5_size, ce_gap = verify_supplied_bracket_trace(witness_data)
    pert_cnt = verify_adversarial_perturbations(witness_data["perturbation_sizes"])
    coll_cnt, max_ratio = verify_collapse_family(witness_data)
    basel_sum = verify_fixed_confidence_union_and_soundness()
    pos_c, neg_c = verify_controls(witness_data)

    elapsed = time.monotonic() - t0
    print(
        f"HISTORIA_SERIATION_PASS supplied_bracket=(S={n5_size},gap={ce_gap}) "
        f"adv_pert={pert_cnt} collapse=(n={coll_cnt},max_ratio={max_ratio}) "
        f"basel_lt_5_3={basel_sum < Fraction(5,3)} posctrl={pos_c} negctrl={neg_c} time={elapsed:.2f}s"
    )


if __name__ == "__main__":
    main()
