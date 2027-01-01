#!/usr/bin/env python3
"""Pure-rational exact verifier for budget-realizable (including eta=0 and multi-agent) desire-multiplier tightness and agent-targeted FEF1 vs proper-subset (1-1/(m-1))-FEFx spread separation."""

from fractions import Fraction


def ceil_frac(q):
    quot, rem = divmod(q.numerator, q.denominator)
    return quot + (1 if rem > 0 else 0)


def floor_frac(q):
    quot, _ = divmod(q.numerator, q.denominator)
    return quot


def subsets_of(pool):
    res = [()]
    for elem in pool:
        res = res + [s + (elem,) for s in res]
    return res


def bundle_value(val_vec, bundle):
    total = 0
    for g in bundle:
        total += val_vec[g]
    return total


def budget_feasible(weights, cap, bundle):
    total = 0
    for g in bundle:
        total += weights[g]
    return total <= cap


def run_multiagent_decoupled(m, n, val_vecs, feas_sets, theta_vec, oracle_fns, max_steps=60):
    allocs = [() for _ in range(n)]
    charity = tuple(range(m))
    steps = 0

    while steps < max_steps:
        utilities = [bundle_value(val_vecs[i], allocs[i]) for i in range(n)]
        chosen_k = None
        cand = None
        for i in range(n):
            prop = charity if charity in feas_sets[i] else oracle_fns[i](charity)
            if theta_vec[i] * bundle_value(val_vecs[i], prop) > utilities[i]:
                chosen_k = i
                cand = prop
                break
        if chosen_k is None:
            return allocs, steps

        for i in range(n):
            if cand not in feas_sets[i]:
                prop_i = oracle_fns[i](cand)
                if theta_vec[i] * bundle_value(val_vecs[i], prop_i) > utilities[i]:
                    cand = prop_i
                    chosen_k = i
            if cand in feas_sets[i]:
                while len(cand) > 0:
                    min_g = min(cand, key=lambda g: (val_vecs[i][g], g))
                    rem_val = bundle_value(val_vecs[i], cand) - val_vecs[i][min_g]
                    if theta_vec[i] * rem_val > utilities[i]:
                        cand = tuple(g for g in cand if g != min_g)
                        chosen_k = i
                    else:
                        break

        repaired = False
        if len(cand) > 0:
            for r in range(n):
                if cand in feas_sets[r]:
                    max_g = max(val_vecs[r][g] for g in cand)
                    if utilities[r] < bundle_value(val_vecs[r], cand) - max_g:
                        min_g = min(cand, key=lambda g: (val_vecs[r][g], g))
                        allocs[r] = tuple(g for g in cand if g != min_g)
                        repaired = True
                        break
        if not repaired:
            allocs[chosen_k] = cand

        used = set()
        for b in allocs:
            for g in b:
                used.add(g)
        charity = tuple(g for g in range(m) if g not in used)
        steps += 1

    raise RuntimeError("Exceeded max_steps")


def verify_exact_oracle_budget_tightness():
    # Single-agent exact-oracle (eta=0) budget-realizable cases: (m, p, q, u_num, w_den)
    cases = [
        (3, 2, 3, 5, 8),    # beta=2/3 > 1/2, theta'=5/8
        (3, 3, 4, 7, 10),   # beta=3/4 > 1/2, theta'=7/10
        (4, 1, 2, 4, 9),    # beta=1/2 > 1/3, theta'=4/9
        (5, 1, 3, 3, 10),   # beta=1/3 > 1/4, theta'=3/10
        (6, 1, 4, 2, 9),    # beta=1/4 > 1/5, theta'=2/9
        (7, 2, 5, 3, 8),    # beta=2/5 > 1/6, theta'=3/8
    ]
    verified = 0
    for m, p, q, u_num, w_den in cases:
        beta = Fraction(p, q)
        theta_prime = Fraction(u_num, w_den)
        if not (beta > Fraction(1, m - 1) and 0 < theta_prime < beta):
            raise ValueError("Invalid exact-oracle parameter tuple")

        s = floor_frac(Fraction(1, beta)) + 1
        if not (2 <= s <= m - 1):
            raise ValueError("Unexpected s for exact-oracle case")

        v_c = 2 * m * q * w_den
        v_g1 = 2 * m * p * w_den - 1
        val_vec = [0] * m
        val_vec[0] = v_c
        val_vec[1] = v_g1
        decoy_others = tuple(range(2, 2 + (s - 1)))
        for idx in decoy_others:
            val_vec[idx] = v_g1 - 1

        # Single knapsack budget constraint: B = s, w(g0)=s, w(g in S)=1, w(unused)=s+1
        weights = [s + 1] * m
        weights[0] = s
        weights[1] = 1
        for idx in decoy_others:
            weights[idx] = 1
        cap = s

        feas = set()
        for sub in subsets_of(tuple(range(m))):
            if budget_feasible(weights, cap, sub):
                feas.add(sub)

        def exact_oracle(pool):
            best_sub = ()
            best_v = -1
            for sub in subsets_of(pool):
                if sub in feas:
                    cur = bundle_value(val_vec, sub)
                    if cur > best_v:
                        best_v = cur
                        best_sub = sub
            return best_sub

        alloc_sub, steps_sub = run_multiagent_decoupled(
            m, 1, [val_vec], [feas], [theta_prime], [exact_oracle]
        )
        if alloc_sub[0] != (1,) or steps_sub != 1:
            raise ValueError("Expected 1-step halt at (1,) for sub-threshold theta'")
        gap = beta * v_c - bundle_value(val_vec, alloc_sub[0])
        if gap != 1:
            raise ValueError(f"Expected exact gap 1, got {gap}")

        alloc_exact, _ = run_multiagent_decoupled(
            m, 1, [val_vec], [feas], [beta], [exact_oracle]
        )
        u_exact = bundle_value(val_vec, alloc_exact[0])
        used_exact = set(alloc_exact[0])
        charity_exact = tuple(g for g in range(m) if g not in used_exact)
        for sub in subsets_of(charity_exact):
            if sub in feas and Fraction(u_exact) < beta * bundle_value(val_vec, sub):
                raise ValueError("Exact multiplier failed target-FEFx")
        verified += 1
    return verified


def verify_multiagent_budget_tightness():
    # Multi-agent simultaneous sub-threshold failure with shared g0:
    # Each agent spec: (p_i, q_i, a_i, d_i, u_i, w_i) with eta_i > 0
    configs = [
        [(2, 3, 1, 4, 7, 8), (1, 2, 1, 3, 2, 3)],
        [(3, 4, 1, 5, 14, 15), (3, 5, 1, 4, 3, 4)],
        [(1, 2, 1, 3, 2, 3), (2, 5, 1, 2, 3, 4), (1, 3, 1, 2, 5, 8)],
    ]
    verified = 0
    for specs in configs:
        n = len(specs)
        s_list = []
        for p_i, q_i, a_i, d_i, u_i, w_i in specs:
            beta_i = Fraction(p_i, q_i)
            eta_i = Fraction(a_i, d_i)
            s_i = floor_frac((1 - eta_i) * Fraction(1, beta_i)) + 1
            s_list.append(s_i)

        # Goods layout: 0 is shared g0; for each agent i: g_{i,1}, g_{i,2}, and s_i - 1 decoy goods
        m = 1 + sum(s_i + 1 for s_i in s_list)
        g1_idx = []
        g2_idx = []
        decoy_sets = []
        cursor = 1
        for s_i in s_list:
            g1 = cursor
            g2 = cursor + 1
            others = tuple(range(cursor + 2, cursor + 2 + (s_i - 1)))
            g1_idx.append(g1)
            g2_idx.append(g2)
            decoy_sets.append((g1,) + others)
            cursor += s_i + 1

        val_vecs = []
        feas_sets = []
        theta_primes = []
        theta_exacts = []
        oracle_fns = []
        v_c_list = []

        for idx, (p_i, q_i, a_i, d_i, u_i, w_i) in enumerate(specs):
            beta_i = Fraction(p_i, q_i)
            eta_i = Fraction(a_i, d_i)
            theta_exact = beta_i * Fraction(1, 1 - eta_i)
            theta_prime = Fraction(u_i, w_i)
            if not (0 < eta_i <= 1 - beta_i and 0 < theta_prime < theta_exact):
                raise ValueError("Invalid multi-agent spec")

            v_c = 2 * m * q_i * d_i * w_i
            v_g1 = 2 * m * p_i * d_i * w_i - 1
            v_g2 = 2 * m * q_i * (d_i - a_i) * w_i
            v_c_list.append(v_c)

            val_vec = [0] * m
            val_vec[0] = v_c
            val_vec[g1_idx[idx]] = v_g1
            val_vec[g2_idx[idx]] = v_g2
            for g in decoy_sets[idx][1:]:
                val_vec[g] = v_g1 - 1

            # Individual knapsack budget: B_i = s_i, w_i(g0)=w_i(g_{i,2})=s_i, w_i(S_i)=1, others=s_i+1
            cap = s_list[idx]
            weights = [cap + 1] * m
            weights[0] = cap
            weights[g2_idx[idx]] = cap
            for g in decoy_sets[idx]:
                weights[g] = 1

            feas = set()
            for sub in subsets_of(tuple(range(m))):
                if budget_feasible(weights, cap, sub):
                    feas.add(sub)

            val_vecs.append(val_vec)
            feas_sets.append(feas)
            theta_primes.append(theta_prime)
            theta_exacts.append(theta_exact)

            def make_oracle(i_local, v_local, f_local, e_local):
                def opt_val(pool):
                    best = 0
                    for sub in subsets_of(pool):
                        if sub in f_local:
                            cur = bundle_value(v_local, sub)
                            if cur > best:
                                best = cur
                    return best

                def oracle(pool):
                    if set(decoy_sets[i_local]).issubset(set(pool)) and 0 in pool:
                        offer = decoy_sets[i_local]
                    elif g2_idx[i_local] in pool:
                        offer = (g2_idx[i_local],)
                    else:
                        best_sub = ()
                        best_v = -1
                        for sub in subsets_of(pool):
                            if sub in f_local:
                                cur = bundle_value(v_local, sub)
                                if cur > best_v:
                                    best_v = cur
                                    best_sub = sub
                        offer = best_sub
                    if Fraction(bundle_value(v_local, offer)) < (1 - e_local) * opt_val(pool):
                        raise ValueError("Multi-agent oracle violated eta-approx")
                    return offer

                return oracle

            oracle_fns.append(make_oracle(idx, val_vec, feas, eta_i))

        allocs_sub, steps_sub = run_multiagent_decoupled(
            m, n, val_vecs, feas_sets, theta_primes, oracle_fns
        )
        if steps_sub != n:
            raise ValueError(f"Expected n={n} steps for sub-threshold halt, got {steps_sub}")
        for idx in range(n):
            if allocs_sub[idx] != (g1_idx[idx],):
                raise ValueError("Expected agent to halt at (g_{i,1},)")
            gap = Fraction(specs[idx][0], specs[idx][1]) * v_c_list[idx] - bundle_value(val_vecs[idx], allocs_sub[idx])
            if gap != 1:
                raise ValueError(f"Expected exact gap 1, got {gap}")

        allocs_exact, _ = run_multiagent_decoupled(
            m, n, val_vecs, feas_sets, theta_exacts, oracle_fns
        )
        used = set()
        for b in allocs_exact:
            for g in b:
                used.add(g)
        charity_exact = tuple(g for g in range(m) if g not in used)
        for idx in range(n):
            u_i = bundle_value(val_vecs[idx], allocs_exact[idx])
            beta_i = Fraction(specs[idx][0], specs[idx][1])
            for sub in subsets_of(charity_exact):
                if sub in feas_sets[idx] and Fraction(u_i) < beta_i * bundle_value(val_vecs[idx], sub):
                    raise ValueError("Exact multiplier failed multi-agent b_i-FEFx")
        verified += 1
    return verified


def verify_agent_fef1_vs_proper_fefx_sep():
    # Cases (k, [(p_i, q_i), ...]) where at least one agent i != 0 has
    # ceil((1 - 1/(m-1)) * (k-1) / R_i) < ceil((k-1) / R_i),
    # so proper-subset (1-1/(m-1))-FEFx holds while FEF1 against A_0 fails.
    cases = [
        (3, [(3, 2)]),
        (4, [(4, 3)]),
        (6, [(6, 5)]),
        (10, [(10, 9), (3, 2)]),
        (12, [(12, 11), (5, 4), (3, 2)]),
    ]
    sep_cases = 0
    fef1_failures = 0

    for k, spreads in cases:
        # Compute m iteratively for proper-subset (1 - 1/(m-1))-FEFx:
        # Start from trial s_i using m = k + sum ceil((k-1)/R_i) - 1 and find fixed point m = k + sum s_i
        m_candidate = None
        s_prop_found = None
        for m_try in range(k + len(spreads), 4 * k + 1):
            s_try = [
                ceil_frac(Fraction(m_try - 2, m_try - 1) * (k - 1) * Fraction(q_i, p_i))
                for p_i, q_i in spreads
            ]
            if k + sum(s_try) == m_try:
                m_candidate = m_try
                s_prop_found = s_try
                break
        if m_candidate is None:
            raise ValueError("No fixed-point m found")

        m = m_candidate
        s_fef1 = [ceil_frac((k - 1) * Fraction(q_i, p_i)) for p_i, q_i in spreads]
        if not any(s_prop_found[idx] < s_fef1[idx] for idx in range(len(spreads))):
            raise ValueError("Expected strict separation s_prop < s_fef1")

        # Build partition M = A_0 union U_{idx} A_{idx+1}
        bundles = [tuple(range(k))]
        cursor = k
        for s_i in s_prop_found:
            bundles.append(tuple(range(cursor, cursor + s_i)))
            cursor += s_i

        for idx, (p_i, q_i) in enumerate(spreads):
            v_i = [q_i] * m
            for g in bundles[idx + 1]:
                v_i[g] = p_i
            if Fraction(max(v_i), min(v_i)) != Fraction(p_i, q_i):
                raise ValueError("Spread mismatch")

            u_i = bundle_value(v_i, bundles[idx + 1])
            # Proper-subset (1 - 1/(m-1))-FEFx against A_0 (every proper subset has size <= k-1 and value <= (k-1)*q_i)
            rhs_proper = Fraction(m - 2, m - 1) * (k - 1) * q_i
            if Fraction(u_i) < rhs_proper:
                raise ValueError("Proper-subset (1-1/(m-1))-FEFx failed")

            # FEF1 against A_0 requires u_i >= (k-1)*q_i
            if s_prop_found[idx] < s_fef1[idx]:
                if u_i >= (k - 1) * q_i:
                    raise ValueError("Expected FEF1 violation against A_0")
                fef1_failures += 1

        sep_cases += 1

    # Boundary control: k = 4, R = 2 -> (k-1)/R = 3/2, ceil = 2; even for m=6, (4/5)*(3/2) = 6/5, ceil = 2 (no separation)
    if ceil_frac(Fraction(4, 5) * Fraction(3, 2)) != ceil_frac(Fraction(3, 2)):
        raise ValueError("Control mismatch")

    return sep_cases, fef1_failures, 1


def main():
    exact_cases = verify_exact_oracle_budget_tightness()
    multi_cases = verify_multiagent_budget_tightness()
    sep_cases, fef1_failures, ctrl_cases = verify_agent_fef1_vs_proper_fefx_sep()
    print(
        f"BUDGET_MULT_AGENT_FEF1_PASS exact_eta0={exact_cases} "
        f"multi_budget={multi_cases} agent_sep={sep_cases} fef1_failures={fef1_failures} ctrl={ctrl_cases}"
    )


if __name__ == "__main__":
    main()
