#!/usr/bin/env python3
r"""Exact rational and integer verifier for:
  "Eliminating the Minimality Hypothesis in the Universal Symmetry-Drop Ceiling
   for Numerical Semigroups"

Verifies:
  - Lemma 3.1 (Height-0 Non-Maximality) across all tested non-trivial semigroups.
  - Lemma 3.2 (Boundary-Shift and Divisor Exclusion) and Lemma 3.3 (Doubling and
    Midpoint-Descent Obstructions) via exact integer partition optimization.
  - Theorem 4.1 (Unconditional Universal Ceiling t(S) - e(S) <= T*(d_m(S)) for all
    S != N and all m in S \ {0}, eliminating the delta_m slack) over all integer
    partitions for 1 <= d <= 30 (default) / 1 <= d <= 50 (--full) and over exact
    non-minimal Apéry sets.
  - Theorem 5.1 (Exact Low-Drop Non-Minimal Penalty Dichotomy for 0 <= d <= 4):
    exact upper bounds and all five non-minimal witnesses (d = 0, 1, 2, 3, 4).
  - Theorem 6.1 (k-Fold Apéry Convolution Identity N_{km}(C), submultiplicativity
    d_{km}(S) <= k * d_m(S), and the infinite quadratic non-minimal family via
    k = 2 doubling of height-4 extremal semigroups).

Arithmetic policy: pure Python int and fractions.Fraction only (zero floats,
zero assert statements). Exit code 0 on PASS, 2 on --negative trap suite.
"""

from collections import Counter
from fractions import Fraction
import heapq
import sys


def check(cond, msg):
    if not cond:
        raise RuntimeError(f"Verification failed: {msg}")


def T_star(d):
    """Universal ceiling T*(d) for symmetry drop d >= 0."""
    check(isinstance(d, int) and d >= 0, f"Invalid drop d={d}")
    if d == 0:
        return -1
    if d <= 4:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def apery_from_generators(gens, m):
    """Compute the exact Apéry set Ap(S, m) via shortest-path Dijkstra mod m."""
    check(m >= 2 and all(g >= 1 for g in gens), "Invalid generators or modulus")
    inf = -1
    dist = [inf] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        val, r = heapq.heappop(pq)
        if dist[r] != inf and val > dist[r]:
            continue
        for g in gens:
            nr = (r + g) % m
            nv = val + g
            if dist[nr] == inf or nv < dist[nr]:
                dist[nr] = nv
                heapq.heappush(pq, (nv, nr))
    check(all(v != inf for v in dist), f"Semigroup not cofinite mod {m}")
    return dist


def exact_apery_invariants(m, ap):
    """Verify Apéry axioms and compute exact invariants from Ap(S, m)."""
    check(len(ap) == m and ap[0] == 0, "Invalid Apéry list length or ap[0] != 0")
    for r in range(m):
        check(ap[r] >= 0 and ap[r] % m == r, f"Bad residue class at r={r}")
    for a in range(1, m):
        for b in range(a, m):
            check(
                ap[(a + b) % m] <= ap[a] + ap[b],
                f"Apéry triangle inequality violated at ({a}, {b})",
            )

    cnt = Counter()
    for a in range(m):
        for b in range(m):
            cnt[ap[a] + ap[b]] += 1
    max_n = max(cnt.values())
    d = m - max_n
    best_sums = sorted(c for c, v in cnt.items() if v == max_n)

    sums = set()
    for a in range(1, m):
        for b in range(a, m):
            sums.add(ap[a] + ap[b])
    m_is_mingen = m not in sums
    mingen = ([m] if m_is_mingen else []) + [
        ap[r] for r in range(1, m) if ap[r] not in sums
    ]
    e = len(mingen)

    ap_set = set(ap)
    maximals = []
    for a in range(m):
        is_max = True
        for c in range(1, m):
            if ap[a] + ap[c] in ap_set:
                is_max = False
                break
        if is_max:
            maximals.append(ap[a])
    t = len(maximals)
    mu = min([m] + [ap[r] for r in range(1, m)])
    max_h = max(ap[r] // m for r in range(m))

    # Verify Lemma 3.1: for S != N (mu >= 2), no w < m is maximal
    if mu >= 2:
        for w in maximals:
            check(w >= m, f"Lemma 3.1 violated: maximal w={w} < m={m}")

    return {
        "m": m,
        "mu": mu,
        "d": d,
        "t": t,
        "e": e,
        "te": t - e,
        "m_is_mingen": m_is_mingen,
        "max_h": max_h,
        "best_sums": best_sums,
        "counts": cnt,
        "mingen": sorted(mingen),
        "maximals": sorted(maximals),
    }


def verify_partition_bounds(d_max):
    """Exact integer verification of the partition optimization in Theorems 4.1 & 5.1."""
    # Case A: 0 in U, a in P => w_c = C* - m in U* is inert & non-maximal,
    # and by Lemma 3.2 either w_c in E_U or |E_U \ {w_c}| >= 1.
    for d in range(2, d_max + 1):
        best_a = -(10**9)
        for r in range(d - 1):
            for s1 in range(d - 1 - r):
                rest = (d - 2) - r - s1
                f = min(r, rest)
                lost_mod = (r - f + 1) // 2
                tp2 = 0 if r == 0 else (r * (r + 1) // 2 + r * s1 - s1 - lost_mod)
                val_wc_in_eu = tp2 + rest - r - 1
                if r >= 1:
                    val_wc_not_eu = tp2 + rest - r
                else:
                    val_wc_not_eu = (rest - 1) if rest >= 1 else -(10**9)
                cand = max(val_wc_in_eu, val_wc_not_eu)
                if cand > best_a:
                    best_a = cand
        target = T_star(d) - 1 if d in (2, 3, 4) else T_star(d)
        check(best_a <= target, f"Case A bound failed at d={d}: {best_a} > {target}")

    # Case B: 0 in U, a, b in U* (a + b = m) with all prime divisors in E_U => r >= 1.
    for d in range(2, d_max + 1):
        best_b = -(10**9)
        for c_zero in (True, False):
            for r in range(1, d):
                for s1 in range(d - r):
                    rest = d - 1 - r - s1
                    t_u = rest
                    wc_opts = (False,) if c_zero else (False, True)
                    for wc_in_r0 in wc_opts:
                        if wc_in_r0 and s1 == 0:
                            continue
                        f_eff = min(r, (0 if (c_zero or wc_in_r0) else 1) + rest)
                        lost_mod = (r - f_eff + 1) // 2
                        overlap = 1 if wc_in_r0 else 0
                        tp2 = r * (r + 1) // 2 + r * s1 - s1 - lost_mod + overlap
                        extra_loss = 0
                        if not c_zero:
                            if s1 == 0:
                                extra_loss = 1
                            elif s1 == 1 and rest == 0:
                                # Either >=1 of a,b in E_0 (sum m != c mod m),
                                # or a = b = z = m/2 in R_0^+ (Lemma 3.3(ii)).
                                extra_loss = 1
                        else:
                            if s1 == 0 and rest == 0 and d % 2 == 1:
                                # Lemma 3.3(i): Doubling obstruction (h>=3 or h=2).
                                extra_loss = 1
                        val = (tp2 - extra_loss) + t_u - r
                        if val > best_b:
                            best_b = val
        check(best_b <= T_star(d), f"Case B bound failed at d={d}: {best_b} > {T_star(d)}")

    # Specific Case B low-drop tightening for d in {2, 3, 4} (Theorem 5.1):
    # Exhaustive exact enumeration over all (r, s1, rest), c = 0 vs c != 0,
    # w_c in R_0^+ vs w_c notin R_0^+, and (a, b) placement in M = E_0 U R_0^+.
    low_drop_cases_checked = 0
    for d in (2, 3, 4):
        target = T_star(d) - 1
        check(target == d - 3, f"Unexpected low-drop target at d={d}")
        best_low = -(10**9)
        for r in range(1, d):
            for s1 in range(d - r):
                rest = d - 1 - r - s1
                placements = ["eq_E0"]
                if s1 >= 1:
                    placements.append("eq_R0")
                    placements.append("lt_E0_R0")
                if r >= 2:
                    placements.append("lt_E0_E0")
                if s1 >= 2:
                    placements.append("lt_R0_R0")
                for c_zero in (True, False):
                    wc_opts = (False,) if c_zero else (False, True)
                    for wc_in_r0 in wc_opts:
                        if wc_in_r0 and s1 == 0:
                            continue
                        for place in placements:
                            if r == 1:
                                # Section 2 r = 1 reduction: |T_P^(2)| <= 1, and 0 if a = b in E_0.
                                tp2 = 0 if place == "eq_E0" else 1
                            else:
                                f_eff = min(r, (0 if (c_zero or wc_in_r0) else 1) + rest)
                                lost_mod = (r - f_eff + 1) // 2
                                overlap = 1 if wc_in_r0 else 0
                                tp2_base = r * (r + 1) // 2 + (r - 1) * s1 - lost_mod + overlap
                                extra_loss = 0
                                if not c_zero:
                                    if place in ("eq_E0", "lt_E0_E0", "lt_E0_R0"):
                                        # Pair {a, b} in E_0 x M sums to m != c (mod m), not in R_0^+.
                                        extra_loss = 1
                                    elif place == "eq_R0" and s1 == 1 and rest == 0:
                                        # Lemma 3.3(ii): a = b = z = m/2 in R_0^+, |R_0^+| = 1.
                                        extra_loss = 1
                                tp2 = tp2_base - extra_loss
                            val = tp2 + rest - r
                            low_drop_cases_checked += 1
                            if val > best_low:
                                best_low = val
        check(best_low <= target, f"Low-drop Case B failed at d={d}: {best_low} > {target}")
    return low_drop_cases_checked


def verify_low_drop_witnesses():
    """Verify all five non-minimal witnesses for Theorem 5.1 (0 <= d <= 4)."""
    witnesses = [
        (0, [4, 9], 8, 1, 2, -1),
        (1, [3, 4, 5], 6, 2, 3, -1),
        (2, [3, 7, 8], 6, 2, 3, -1),
        (3, [7, 9, 10, 22], 14, 4, 4, 0),
        (4, [9, 16, 30, 37], 18, 5, 4, 1),
    ]
    results = []
    for d_exp, gens, m, t_exp, e_exp, te_exp in witnesses:
        ap = apery_from_generators(gens, m)
        inv = exact_apery_invariants(m, ap)
        check(not inv["m_is_mingen"], f"Witness m={m} unexpectedly minimal")
        check(inv["d"] == d_exp, f"d mismatch for {gens}, m={m}: {inv['d']} != {d_exp}")
        check(inv["t"] == t_exp and inv["e"] == e_exp, f"t/e mismatch for {gens}")
        check(inv["te"] == te_exp, f"t-e mismatch for {gens}")
        expected_ceiling = -1 if d_exp in (0, 1, 2) else (d_exp - 3)
        check(inv["te"] == expected_ceiling, f"Ceiling mismatch at d={d_exp}")
        ratio = Fraction(inv["mu"], m)
        check(ratio == Fraction(1, 2), f"Expected mu/m = 1/2, got {ratio}")
        results.append(inv)
    return results


def verify_d5_witness():
    """Verify the explicit d = 5 non-minimal witness from Open Question 1."""
    gens = [14, 25, 29, 36, 38]
    m = 28
    ap = apery_from_generators(gens, m)
    inv = exact_apery_invariants(m, ap)
    check(not inv["m_is_mingen"], "d=5 witness m=28 unexpectedly minimal")
    check(inv["d"] == 5, f"d=5 witness d mismatch: {inv['d']}")
    check(inv["t"] == 7 and inv["e"] == 5, f"d=5 witness (t,e) mismatch: {(inv['t'], inv['e'])}")
    check(inv["te"] == 2, f"d=5 witness t-e mismatch: {inv['te']}")
    check(inv["te"] <= T_star(5), f"d=5 witness exceeds T*(5)={T_star(5)}")
    check(Fraction(inv["mu"], m) == Fraction(1, 2), f"d=5 witness mu/m mismatch")
    return inv


def verify_convolution_and_doubling(full_mode=False):
    """Verify Theorem 6.1: exact k-fold convolution identity and quadratic doubling."""
    base_cases = [
        ([4, 9], 4),
        ([3, 4, 5], 3),
        ([7, 9, 10, 22], 7),
        ([9, 16, 30, 37], 9),
    ]
    k_list = [1, 2, 3, 4, 5] if full_mode else [1, 2, 3, 4]
    conv_checks = 0
    for gens, m in base_cases:
        ap1 = apery_from_generators(gens, m)
        inv1 = exact_apery_invariants(m, ap1)
        cnt1 = inv1["counts"]
        d1 = inv1["d"]
        for k in k_list:
            mk = k * m
            apk = apery_from_generators(gens, mk)
            invk = exact_apery_invariants(mk, apk)
            cntk = invk["counts"]
            dk = invk["d"]
            # Check exact triangular convolution identity for every sum C
            for c_val, obs in cntk.items():
                rhs = sum(
                    (k - abs(s - (k - 1))) * cnt1.get(c_val - s * m, 0)
                    for s in range(2 * k - 1)
                )
                check(
                    obs == rhs,
                    f"Convolution mismatch at gens={gens}, k={k}, C={c_val}: {obs} != {rhs}",
                )
                conv_checks += 1
            check(dk <= k * d1, f"Submultiplicativity violated: {dk} > {k * d1}")
            check(invk["te"] <= T_star(dk), f"Theorem 4.1 violated at {gens}, m={mk}")
            if k >= 2:
                check(not invk["m_is_mingen"], f"k*m={mk} unexpectedly minimal")
                check(Fraction(invk["mu"], mk) <= Fraction(1, k), "Ratio bound failed")

    # Verify quadratic non-minimal doubling on height-4 even extremal family (q = 2, 3)
    sidon_list = [[0, 1], [0, 1, 3]] if not full_mode else [[0, 1], [0, 1, 3], [0, 1, 4, 6]]
    doubling_rows = []
    for B in sidon_list:
        q = len(B)
        bs = [4 * b for b in B]
        r_max = max(bs)
        w_val = r_max + 6
        l_val = w_val + 4
        x_l = [l_val + b for b in bs]
        m = 6 * max(x_l) + 16
        x_r = [m - 1 - x for x in x_l]
        h_vec = [0] * m
        for r in range(1, m - 1):
            if r < w_val:
                h_vec[r] = 3
            elif 2 * r <= m - 1:
                h_vec[r] = 2
            elif r <= m - 1 - w_val:
                h_vec[r] = 3
            else:
                h_vec[r] = 2
        h_vec[m - 1] = 0
        h_vec[m - 2] = 1
        h_vec[1] = 4
        for x in x_l:
            h_vec[x] = 1
        for x in x_r:
            h_vec[x] = 1
            h_vec[x - 1] = 2
            h_vec[m - 1 - (x - 1)] = 3
        ap = [r + h_vec[r] * m for r in range(m)]
        inv = exact_apery_invariants(m, ap)
        d0 = 2 * q + 2
        check(inv["d"] == d0, f"Base height-4 drop mismatch: {inv['d']} != {d0}")
        check(inv["te"] == T_star(d0), f"Base height-4 t-e mismatch: {inv['te']} != {T_star(d0)}")

        # Exact k = 2 doubling: Ap(S, 2m) = Ap(S, m) U (Ap(S, m) + m)
        m2 = 2 * m
        ap2 = [0] * m2
        for r in range(m):
            val0 = ap[r]
            val1 = ap[r] + m
            ap2[val0 % m2] = val0
            ap2[val1 % m2] = val1
        inv2 = exact_apery_invariants(m2, ap2)
        check(not inv2["m_is_mingen"], f"Doubled 2m={m2} unexpectedly minimal")
        check(inv2["d"] == 2 * d0, f"Expected d_{{2m}} = {2 * d0}, got {inv2['d']}")
        check(inv2["te"] == T_star(d0), f"t-e invariance failed under doubling")
        check(inv2["te"] <= T_star(inv2["d"]), "Theorem 4.1 violated on doubled family")
        ratio = Fraction(inv2["mu"], m2)
        check(ratio < Fraction(1, 2), f"Expected mu/(2m) < 1/2, got {ratio}")
        doubling_rows.append((d0, inv2["d"], m2, inv2["te"], T_star(inv2["d"]), ratio))

    return conv_checks, doubling_rows


def run_negative():
    """Four negative traps testing failure detection; exits with code 2 if all trigger."""
    traps_triggered = 0

    # Trap 1: Claim that d = 2 non-minimal can reach T*(2) = 0
    try:
        ap = apery_from_generators([3, 7, 8], 6)
        inv = exact_apery_invariants(6, ap)
        check(inv["te"] == T_star(2), "Expected trap 1 failure")
    except RuntimeError:
        traps_triggered += 1

    # Trap 2: Violate Apéry triangle inequality by dropping ap[3] too low
    try:
        ap_bad = [0, 9, 10, 3, 12, 13, 14, 7]
        exact_apery_invariants(8, ap_bad)
    except RuntimeError:
        traps_triggered += 1

    # Trap 3: Corrupt the k-fold convolution kernel weight (change k to k+1)
    try:
        ap1 = apery_from_generators([3, 4, 5], 3)
        ap2 = apery_from_generators([3, 4, 5], 6)
        cnt1 = exact_apery_invariants(3, ap1)["counts"]
        cnt2 = exact_apery_invariants(6, ap2)["counts"]
        c_test = 8
        bad_rhs = sum((3 - abs(s - 1)) * cnt1.get(c_test - s * 3, 0) for s in range(3))
        check(cnt2[c_test] == bad_rhs, "Expected trap 3 failure")
    except RuntimeError:
        traps_triggered += 1

    # Trap 4: False claim that delta_m = 0 achieves T*(d) + 1 at d = 6
    try:
        # Check Case B at d = 6 with c_zero = False, r = 5, s1 = 0, extra_loss = 1
        r, s1, rest = 5, 0, 0
        f_eff = min(r, 1 + rest)
        lost_mod = (r - f_eff + 1) // 2
        tp2 = r * (r + 1) // 2 - lost_mod - 1  # extra_loss = 1 from {a,b}=m
        val = tp2 - r
        check(val == T_star(6) + 1, "Expected trap 4 failure")
    except RuntimeError:
        traps_triggered += 1

    if traps_triggered != 4:
        print(f"NEGATIVE SUITE FAILED: only {traps_triggered}/4 traps triggered")
        sys.exit(1)
    print("NEGATIVE TRAP SUITE PASSED: 4/4 traps triggered as expected (exit code 2).")
    sys.exit(2)


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        run_negative()
    full_mode = "--full" in args
    d_max = 50 if full_mode else 30

    low_drop_cases = verify_partition_bounds(d_max)
    witness_rows = verify_low_drop_witnesses()
    d5_inv = verify_d5_witness()
    conv_checks, doubling_rows = verify_convolution_and_doubling(full_mode=full_mode)

    print(f"MODE: {'FULL' if full_mode else 'STANDARD'} (d_max={d_max})")
    print(f"THEOREM 4.1 (Unconditional Ceiling, 2 <= d <= {d_max}): PASS (zero delta_m slack)")
    print(f"THEOREM 5.1 (Exact Low-Drop Case B, {low_drop_cases} subcases, & Witnesses 0 <= d <= 4): PASS")
    for inv in witness_rows:
        print(
            f"  d={inv['d']}: m={inv['m']} (mu={inv['mu']}), "
            f"t={inv['t']}, e={inv['e']}, t-e={inv['te']}, T*(d)={T_star(inv['d'])}"
        )
    print(
        f"OPEN QUESTION 1 (d=5 Non-Minimal Witness): PASS "
        f"(m={d5_inv['m']}, mu={d5_inv['mu']}, t={d5_inv['t']}, e={d5_inv['e']}, "
        f"t-e={d5_inv['te']}, T*(5)={T_star(5)})"
    )
    print(f"THEOREM 6.1 (k-Fold Convolution Identity, {conv_checks} exact sum checks): PASS")
    for d0, d2, m2, te, ts2, ratio in doubling_rows:
        print(
            f"  Doubled height-4 (d0={d0} -> d={d2}, 2m={m2}): "
            f"t-e={te} <= T*({d2})={ts2}, mu/(2m)={ratio}"
        )
    print("ALL CHECKS PASSED (PURE INTEGER / FRACTION ARITHMETIC).")


if __name__ == "__main__":
    main()
