#!/usr/bin/env python3
"""Pure-rational exact verifier for heterogeneous (beta_i, eta_i) Decoupled Algorithm 1 and heterogeneous beta_i spread conservation."""

from fractions import Fraction


def ceil_frac(q):
    quot, rem = divmod(q.numerator, q.denominator)
    return quot + (1 if rem > 0 else 0)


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


def check_fef1_and_beta_fefx(m, valuations, feas, alloc, beta_list):
    n = len(valuations)
    assigned = set()
    for b in alloc:
        for g in b:
            assigned.add(g)
    charity = tuple(g for g in range(m) if g not in assigned)

    for i in range(n):
        u_i = bundle_value(valuations[i], alloc[i])
        beta_i = beta_list[i]
        targets = [alloc[j] for j in range(n) if j != i] + [charity]
        for t_idx, target in enumerate(targets):
            is_charity = t_idx == n - 1
            for sub in subsets_of(target):
                if not sub or sub not in feas[i]:
                    continue
                val_sub = bundle_value(valuations[i], sub)
                if not is_charity or target in feas[i]:
                    if len(sub) < len(target) and Fraction(u_i) < beta_i * val_sub:
                        raise ValueError(f"Agent {i} failed beta_i-FEFx on {sub}")
                else:
                    if Fraction(u_i) < beta_i * val_sub:
                        raise ValueError(f"Agent {i} failed beta_i-FEFx on charity {sub}")
                if beta_i >= Fraction(m - 2, m - 1):
                    max_g = max(valuations[i][g] for g in sub)
                    if u_i < val_sub - max_g:
                        raise ValueError(f"Agent {i} failed FEF1 on {sub}")


def run_het_decoupled_alg1(m, valuations, feas, eta_list, beta_list, oracle_fn, max_steps=100):
    n = len(valuations)
    theta = [beta_list[i] * Fraction(1, 1 - eta_list[i]) for i in range(n)]
    alloc = [() for _ in range(n)]
    charity = tuple(range(m))
    steps = 0

    while steps < max_steps:
        u = [bundle_value(valuations[i], alloc[i]) for i in range(n)]
        chosen_k = -1
        cand = ()
        for k in range(n):
            z_k = charity if charity in feas[k] else oracle_fn(k, charity)
            if theta[k] * bundle_value(valuations[k], z_k) > u[k]:
                chosen_k = k
                cand = z_k
                break
        if chosen_k == -1:
            return alloc, steps

        for i in range(n):
            if cand not in feas[i]:
                t_prime = oracle_fn(i, cand)
                if theta[i] * bundle_value(valuations[i], t_prime) > u[i]:
                    cand = t_prime
                    chosen_k = i
            if cand in feas[i]:
                while len(cand) > 0:
                    min_g = min(cand, key=lambda g: (valuations[i][g], g))
                    rem_val = bundle_value(valuations[i], cand) - valuations[i][min_g]
                    if theta[i] * rem_val > u[i]:
                        cand = tuple(g for g in cand if g != min_g)
                        chosen_k = i
                    else:
                        break

        repaired = False
        if len(cand) > 0:
            for r in range(n):
                if cand in feas[r]:
                    max_g = max(valuations[r][g] for g in cand)
                    if u[r] < bundle_value(valuations[r], cand) - max_g:
                        min_g = min(cand, key=lambda g: (valuations[r][g], g))
                        alloc[r] = tuple(g for g in cand if g != min_g)
                        repaired = True
                        break
        if not repaired:
            alloc[chosen_k] = cand

        used = set()
        for b in alloc:
            for g in b:
                used.add(g)
        charity = tuple(g for g in range(m) if g not in used)
        steps += 1

    raise ValueError("Exceeded max_steps without termination")


def verify_het_termination_cases():
    cases = 0
    # Case 1: n=3, m=6, heterogeneous (beta_i, eta_i) with some beta_i >= 1 - 1/(m-1) and some < 1 - 1/(m-1)
    m = 6
    vals_1 = [
        [10, 9, 4, 4, 3, 2],
        [3, 12, 8, 5, 2, 1],
        [2, 3, 7, 9, 8, 4],
    ]
    feas_1 = [
        set(s for s in subsets_of(range(m)) if len(s) <= 2),
        set(s for s in subsets_of(range(m)) if len(s) <= 3),
        set(s for s in subsets_of(range(m)) if s in ((), (2,), (3,), (4,), (2, 3), (3, 4))),
    ]
    for f in feas_1:
        if not check_hereditary(f):
            raise ValueError("Non-hereditary test family")

    def worst_valid_oracle(eta_list):
        def oracle(i, pool):
            best = ()
            best_v = -1
            cands = []
            for s in subsets_of(pool):
                if s in feas_1[i]:
                    sv = bundle_value(vals_1[i], s)
                    cands.append((sv, s))
                    if sv > best_v:
                        best_v = sv
                        best = s
            threshold = (1 - eta_list[i]) * best_v
            valid = [pair for pair in cands if Fraction(pair[0]) >= threshold]
            valid.sort(key=lambda pair: (pair[0], len(pair[1]), pair[1]))
            return valid[0][1]
        return oracle

    param_profiles = [
        ([Fraction(0, 1), Fraction(1, 5), Fraction(1, 3)], [Fraction(4, 5), Fraction(4, 5), Fraction(2, 3)]),
        ([Fraction(1, 6), Fraction(1, 4), Fraction(1, 2)], [Fraction(5, 6), Fraction(3, 4), Fraction(1, 2)]),
        ([Fraction(1, 5), Fraction(0, 1), Fraction(2, 5)], [Fraction(4, 5), Fraction(9, 10), Fraction(3, 5)]),
        ([Fraction(1, 10), Fraction(1, 3), Fraction(1, 4)], [Fraction(4, 5), Fraction(2, 3), Fraction(3, 4)]),
    ]
    for eta_list, beta_list in param_profiles:
        alloc, _ = run_het_decoupled_alg1(m, vals_1, feas_1, eta_list, beta_list, worst_valid_oracle(eta_list))
        check_fef1_and_beta_fefx(m, vals_1, feas_1, alloc, beta_list)
        cases += 1

    # Case 2: n=2, m=5, non-charity-feasible termination test
    m2 = 5
    vals_2 = [
        [9, 8, 5, 5, 5],
        [4, 9, 6, 4, 2],
    ]
    feas_2 = [
        set(s for s in subsets_of(range(m2)) if len(s) <= 2),
        set(s for s in subsets_of(range(m2)) if len(s) <= 2),
    ]
    def oracle_2(eta_list):
        def oracle(i, pool):
            best = ()
            best_v = -1
            cands = []
            for s in subsets_of(pool):
                if s in feas_2[i]:
                    sv = bundle_value(vals_2[i], s)
                    cands.append((sv, s))
                    if sv > best_v:
                        best_v = sv
                        best = s
            threshold = (1 - eta_list[i]) * best_v
            valid = [pair for pair in cands if Fraction(pair[0]) >= threshold]
            valid.sort(key=lambda pair: (pair[0], len(pair[1]), pair[1]))
            return valid[0][1]
        return oracle

    for eta_list, beta_list in [
        ([Fraction(0, 1), Fraction(1, 4)], [Fraction(3, 4), Fraction(3, 4)]),
        ([Fraction(1, 4), Fraction(1, 3)], [Fraction(3, 4), Fraction(2, 3)]),
        ([Fraction(1, 8), Fraction(1, 2)], [Fraction(7, 8), Fraction(1, 2)]),
        ([Fraction(1, 5), Fraction(2, 5)], [Fraction(4, 5), Fraction(3, 5)]),
    ]:
        alloc, _ = run_het_decoupled_alg1(m2, vals_2, feas_2, eta_list, beta_list, oracle_2(eta_list))
        check_fef1_and_beta_fefx(m2, vals_2, feas_2, alloc, beta_list)
        cases += 1

    return cases


def verify_single_coordinate_cycle():
    cycles = 0
    for m in (3, 4, 5, 6):
        for beta_0, eta_0 in (
            (Fraction(3, 4), Fraction(1, 3)),
            (Fraction(2, 3), Fraction(1, 2)),
            (Fraction(4, 5), Fraction(1, 4)),
        ):
            b_num = beta_0.numerator * eta_0.denominator
            b_den = beta_0.denominator * (eta_0.denominator - eta_0.numerator)
            if b_num <= b_den:
                raise ValueError("Expected supercritical theta_0 > 1")
            v0 = [2 * b_num - 1, 2 * b_den] + [0] * (m - 2)
            theta_0 = Fraction(b_num, b_den)
            # Step 1: exact oracle chooses {0}, u0 = 2*b_num - 1
            u0 = v0[0]
            # Step 2: on M \ {0}, exact oracle chooses {1}, desire test passes
            if not (theta_0 * v0[1] > u0):
                raise ValueError("Step 2 desire test failed in cycle")
            u0 = v0[1]
            # Step 3: on M \ {1}, exact oracle chooses {0}, desire test passes
            if not (theta_0 * v0[0] > u0):
                raise ValueError("Step 3 desire test failed in cycle")
            cycles += 1
    return cycles


def verify_het_beta_spread():
    spread_cases = 0
    exact_eq = 0
    configs = [
        (3, [Fraction(1, 2), Fraction(2, 3)], [(1, 1), (3, 2)]),
        (4, [Fraction(3, 4), Fraction(1, 2), Fraction(5, 6)], [(2, 1), (1, 1), (5, 3)]),
        (6, [Fraction(2, 3), Fraction(3, 4), Fraction(1, 2)], [(2, 1), (3, 1), (3, 2)]),
        (6, [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5)], [(3, 2), (2, 1), (3, 2), (4, 1)]),
        (12, [Fraction(1, 2), Fraction(2, 3), Fraction(3, 4)], [(3, 1), (2, 1), (3, 1)]),
    ]
    for k, betas, spreads in configs:
        n = len(betas)
        s_list = []
        divisible_all = True
        for i in range(n):
            r_i, t_i = betas[i].numerator, betas[i].denominator
            p_i, q_i = spreads[i]
            arg = Fraction(r_i * q_i * k, t_i * p_i)
            s_i = ceil_frac(arg)
            s_list.append(s_i)
            if arg.denominator != 1:
                divisible_all = False

        m = k + sum(s_list)
        lb = k * (1 + sum(betas[i] * Fraction(spreads[i][1], spreads[i][0]) for i in range(n)))
        if Fraction(m) < lb or Fraction(m) >= lb + n:
            raise ValueError(f"Spread bound mismatch: m={m}, lb={lb}")
        if divisible_all:
            if Fraction(m) != lb:
                raise ValueError("Expected exact equality when all ceiling arguments are integers")
            exact_eq += 1

        for i in range(n):
            r_i, t_i = betas[i].numerator, betas[i].denominator
            p_i, q_i = spreads[i]
            v_a = s_list[i] * t_i * p_i
            v_z = k * t_i * q_i
            if Fraction(v_a) < betas[i] * v_z:
                raise ValueError(f"Agent {i} violated beta_i-FEFx in spread construction")
            if (s_list[i] - 1) * t_i * p_i >= r_i * q_i * k:
                raise ValueError(f"Agent {i} bundle size {s_list[i]} not individually sharp")
        spread_cases += 1

    return spread_cases, exact_eq


def main():
    term_cases = verify_het_termination_cases()
    cycle_cases = verify_single_coordinate_cycle()
    spread_cases, exact_eq = verify_het_beta_spread()
    print(
        f"HET_BETA_ETA_PASS term_cases={term_cases} cycle_cases={cycle_cases} "
        f"spread_cases={spread_cases} exact_eq={exact_eq}"
    )


if __name__ == "__main__":
    main()
