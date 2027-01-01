#!/usr/bin/env python3
"""Pure-rational exact verifier for desire-multiplier lower-bound tightness and agent-targeted heterogeneous beta_i spread conservation."""

from fractions import Fraction


def ceil_frac(q):
    quot, rem = divmod(q.numerator, q.denominator)
    return quot + (1 if rem > 0 else 0)


def floor_frac(q):
    quot, _ = divmod(q.numerator, q.denominator)
    return quot


def check_hereditary(family):
    for subset in family:
        for idx in range(len(subset)):
            smaller = subset[:idx] + subset[idx + 1:]
            if smaller not in family:
                return False
    return () in family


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


def run_single_agent_step_with_theta(m, val_vec, feas, eta, theta_prime, oracle_fn, max_steps=40):
    alloc = ()
    charity = tuple(range(m))
    steps = 0

    while steps < max_steps:
        u = bundle_value(val_vec, alloc)
        cand = charity if charity in feas else oracle_fn(charity)
        if theta_prime * bundle_value(val_vec, cand) <= u:
            return alloc, steps

        while len(cand) > 0:
            min_g = min(cand, key=lambda g: (val_vec[g], g))
            rem_val = bundle_value(val_vec, cand) - val_vec[min_g]
            if theta_prime * rem_val > u:
                cand = tuple(g for g in cand if g != min_g)
            else:
                break

        if len(cand) > 0:
            max_g = max(val_vec[g] for g in cand)
            if u < bundle_value(val_vec, cand) - max_g:
                min_g = min(cand, key=lambda g: (val_vec[g], g))
                alloc = tuple(g for g in cand if g != min_g)
            else:
                alloc = cand
        else:
            alloc = cand

        used = set(alloc)
        charity = tuple(g for g in range(m) if g not in used)
        steps += 1

    raise RuntimeError("Exceeded max_steps")


def verify_multiplier_tightness():
    # Test (m, beta=(p,q), eta=(a,d), theta_prime=(u,w)) with beta > (1-eta)/(m-2)
    cases = [
        (4, 3, 4, 1, 5, 14, 15),   # beta=3/4, eta=1/5, theta=15/16, theta'=14/15
        (4, 2, 3, 1, 4, 7, 8),     # beta=2/3, eta=1/4, theta=8/9, theta'=7/8
        (5, 1, 2, 1, 3, 2, 3),     # beta=1/2, eta=1/3, theta=3/4, theta'=2/3
        (5, 3, 5, 1, 4, 3, 4),     # beta=3/5, eta=1/4, theta=4/5, theta'=3/4
        (6, 2, 5, 1, 2, 3, 4),     # beta=2/5, eta=1/2, theta=4/5, theta'=3/4
        (6, 1, 3, 1, 2, 5, 8),     # beta=1/3, eta=1/2, theta=2/3, theta'=5/8
        (7, 1, 4, 1, 2, 9, 20),    # beta=1/4, eta=1/2, theta=1/2, theta'=9/20
        (8, 1, 5, 1, 2, 3, 8),     # beta=1/5, eta=1/2, theta=2/5, theta'=3/8
    ]
    verified = 0
    for m, p, q, a, d, u_num, w_den in cases:
        beta = Fraction(p, q)
        eta = Fraction(a, d)
        theta_exact = beta * Fraction(1, 1 - eta)
        theta_prime = Fraction(u_num, w_den)
        if not (0 < eta <= 1 - beta and beta > (1 - eta) * Fraction(1, m - 2) and 0 < theta_prime < theta_exact):
            raise ValueError("Invalid parameter tuple")

        s = floor_frac((1 - eta) * Fraction(1, beta)) + 1
        if not (2 <= s <= m - 2):
            raise ValueError(f"Unexpected s={s} for m={m}")

        k_scale = m
        v_c = 2 * k_scale * q * d * w_den
        v_g1 = 2 * k_scale * p * d * w_den - 1
        v_g2 = 2 * k_scale * q * (d - a) * w_den

        val_vec = [0] * m
        val_vec[0] = v_c
        val_vec[1] = v_g1
        val_vec[2] = v_g2
        decoy_others = tuple(range(3, 3 + (s - 1)))
        for idx in decoy_others:
            val_vec[idx] = v_g1 - 1

        decoy_set = (1,) + decoy_others
        feas = set([(), (0,), (2,)])
        for sub in subsets_of(decoy_set):
            feas.add(sub)
        if not check_hereditary(feas):
            raise ValueError("Feasibility family not hereditary")

        def opt_val(pool):
            best = 0
            for sub in subsets_of(pool):
                if sub in feas:
                    cur = bundle_value(val_vec, sub)
                    if cur > best:
                        best = cur
            return best

        def oracle_fn(pool):
            if set(pool) == set(range(m)):
                offer = decoy_set
            elif 2 in pool:
                offer = (2,)
            else:
                best_sub = ()
                best_v = -1
                for sub in subsets_of(pool):
                    if sub in feas:
                        cur = bundle_value(val_vec, sub)
                        if cur > best_v:
                            best_v = cur
                            best_sub = sub
                offer = best_sub
            if Fraction(bundle_value(val_vec, offer)) < (1 - eta) * opt_val(pool):
                raise ValueError("Oracle violated eta-approximation")
            return offer

        alloc_sub, steps_sub = run_single_agent_step_with_theta(m, val_vec, feas, eta, theta_prime, oracle_fn)
        if alloc_sub != (1,) or steps_sub != 1:
            raise ValueError(f"Expected 1-step halt at (1,), got {alloc_sub} in {steps_sub}")
        if Fraction(bundle_value(val_vec, alloc_sub)) >= beta * v_c:
            raise ValueError("Suboptimal theta_prime unexpectedly satisfied target-FEFx")

        alloc_exact, _ = run_single_agent_step_with_theta(m, val_vec, feas, eta, theta_exact, oracle_fn)
        charity_exact = tuple(g for g in range(m) if g not in alloc_exact)
        u_exact = bundle_value(val_vec, alloc_exact)
        for sub in subsets_of(charity_exact):
            if sub in feas and Fraction(u_exact) < beta * bundle_value(val_vec, sub):
                raise ValueError("Exact theta failed target-FEFx")

        verified += 1
    return verified


def verify_het_agent_target_spread():
    # (k, [(r_i, t_i, p_i, q_i), ...]) for n-1 agents i != j
    configs = [
        (4, [(1, 2, 3, 2), (2, 3, 4, 3)]),
        (5, [(3, 4, 5, 2), (1, 1, 3, 2), (2, 5, 2, 1)]),
        (6, [(1, 2, 3, 1), (2, 3, 2, 1)]),  # exact equality: 6*(1/2)/3 = 1, 6*(2/3)/2 = 2
        (3, [(4, 5, 3, 2), (3, 5, 4, 3), (1, 3, 5, 4)]),
    ]
    tight_cases = 0
    exact_eq_cases = 0
    proper_sep_cases = 0

    for k, others in configs:
        n = len(others) + 1
        s_list = []
        m = k
        exact_all = True
        for r_i, t_i, p_i, q_i in others:
            beta_i = Fraction(r_i, t_i)
            r_spread = Fraction(p_i, q_i)
            s_i = ceil_frac(beta_i * k * Fraction(1, r_spread))
            if (r_i * q_i * k) % (t_i * p_i) != 0:
                exact_all = False
            s_list.append(s_i)
            m += s_i

        # Build partition M = A_0 union U_{idx} A_{idx+1}
        bundles = [tuple(range(k))]
        cursor = k
        for s_i in s_list:
            bundles.append(tuple(range(cursor, cursor + s_i)))
            cursor += s_i

        # Valuations: agent 0 (target j=0) has all-1s; agent i = idx+1 has t_i*p_i on A_i, t_i*q_i elsewhere
        vals = [[1] * m]
        for idx, (r_i, t_i, p_i, q_i) in enumerate(others):
            v_i = [t_i * q_i] * m
            for g in bundles[idx + 1]:
                v_i[g] = t_i * p_i
            vals.append(v_i)

            # Global spread check
            if Fraction(max(v_i), min(v_i)) != Fraction(p_i, q_i):
                raise ValueError("Global spread mismatch")
            # Full-bundle beta_i-FEFx check and s_i - 1 sharpness
            u_i = bundle_value(v_i, bundles[idx + 1])
            v_target = bundle_value(v_i, bundles[0])
            if Fraction(u_i) < Fraction(r_i, t_i) * v_target:
                raise ValueError("Full-bundle beta_i-FEFx failed")
            if Fraction((s_list[idx] - 1) * t_i * p_i) >= Fraction(r_i, t_i) * v_target:
                raise ValueError("Individual sharpness at s_i - 1 failed")

        # Lower bound check
        lower = k + sum(ceil_frac(Fraction(r_i, t_i) * k * Fraction(q_i, p_i)) for r_i, t_i, p_i, q_i in others)
        cont_lb = k * (1 + sum(Fraction(r_i, t_i) * Fraction(q_i, p_i) for r_i, t_i, p_i, q_i in others))
        if m != lower or Fraction(m) < cont_lb:
            raise ValueError("Tightness or continuous lower bound mismatch")
        if exact_all:
            if Fraction(m) != cont_lb:
                raise ValueError("Exact equality failed")
            exact_eq_cases += 1

        # Proper-subset construction: s'_i = ceil(beta_i * (k-1) / R_i)
        s_prop = [ceil_frac(Fraction(r_i, t_i) * (k - 1) * Fraction(q_i, p_i)) for r_i, t_i, p_i, q_i in others]
        if any(s_prop[idx] < s_list[idx] for idx in range(len(others))):
            m_prop = k + sum(s_prop)
            bundles_prop = [tuple(range(k))]
            cur = k
            for sp in s_prop:
                bundles_prop.append(tuple(range(cur, cur + sp)))
                cur += sp
            failed_full = 0
            for idx, (r_i, t_i, p_i, q_i) in enumerate(others):
                v_i = [t_i * q_i] * m_prop
                for g in bundles_prop[idx + 1]:
                    v_i[g] = t_i * p_i
                u_i = bundle_value(v_i, bundles_prop[idx + 1])
                if Fraction(u_i) < Fraction(r_i, t_i) * (k - 1) * t_i * q_i:
                    raise ValueError("Proper-subset beta_i-FEFx failed")
                if s_prop[idx] < s_list[idx] and Fraction(u_i) < Fraction(r_i, t_i) * k * t_i * q_i:
                    failed_full += 1
            if failed_full == 0:
                raise ValueError("Expected strict proper-subset vs full-bundle separation")
            proper_sep_cases += 1

        tight_cases += 1

    return tight_cases, exact_eq_cases, proper_sep_cases


def main():
    mult_cases = verify_multiplier_tightness()
    tight_cases, exact_eq_cases, proper_sep_cases = verify_het_agent_target_spread()
    print(
        f"MULTIPLIER_AGENT_SPREAD_PASS mult_cases={mult_cases} "
        f"agent_tight={tight_cases} exact_eq={exact_eq_cases} proper_sep={proper_sep_cases}"
    )


if __name__ == "__main__":
    main()
