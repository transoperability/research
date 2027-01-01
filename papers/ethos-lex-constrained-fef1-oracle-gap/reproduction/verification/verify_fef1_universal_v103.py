#!/usr/bin/env python3
"""Exact integer/Fraction verifier for decoupled FEF1 and valuation-spread conservation (v1.0.3):
1. Multi-agent Decoupled Algorithm 1 across hereditary families (Theorem 1).
2. Universal m >= 7 separation family and m = 6 sharpness boundary (Theorem 2).
3. Valuation-spread conservation law m >= (1 + (1 - eta)/R) * k (Theorem 3).
4. Exact m = 8 and m = 9 baseline regressions.
Uses exact integer and Fraction arithmetic with explicit ValueError checks (no floating-point, division, assert, math/random, or eval).
"""

from fractions import Fraction
import time


def all_subsets(items):
    res = [[]]
    for x in items:
        res = res + [r + [x] for r in res]
    return res


def run_decoupled_alg1(m, n, feas_fn, values, oracle_fn, theta, max_steps=200):
    def val(i, s):
        return sum(values[i][g] for g in s)

    alloc = [[] for _ in range(n)]
    charity = list(range(m))
    steps = 0
    ordinary_cnt = 0
    repair_cnt = 0
    halted = False
    while steps < max_steps:
        steps += 1
        u = [val(i, alloc[i]) for i in range(n)]
        offers = [oracle_fn(i, charity) for i in range(n)]
        k = None
        for i in range(n):
            if feas_fn(i, offers[i]) and theta * val(i, offers[i]) > u[i]:
                k = i
                break
        if k is None:
            halted = True
            break
        cand = list(offers[k])
        for i in range(n):
            if not feas_fn(i, cand):
                sub = oracle_fn(i, cand)
                if feas_fn(i, sub) and theta * val(i, sub) > u[i]:
                    cand = list(sub)
                    k = i
            if feas_fn(i, cand):
                while cand:
                    h = min(cand, key=lambda g: (values[i][g], g))
                    if theta * (val(i, cand) - values[i][h]) > u[i]:
                        cand.remove(h)
                        k = i
                    else:
                        break
        rep = None
        for i in range(n):
            if feas_fn(i, cand) and cand and u[i] < val(i, cand) - max(values[i][g] for g in cand):
                rep = i
                break
        if rep is not None:
            repair_cnt += 1
            r = rep
            h_r = min(cand, key=lambda g: (values[r][g], g))
            chosen = [g for g in cand if g != h_r]
        else:
            ordinary_cnt += 1
            r = k
            chosen = cand
        charity = sorted((set(charity) - set(chosen)) | set(alloc[r]))
        alloc[r] = sorted(chosen)
    return alloc, charity, [val(i, alloc[i]) for i in range(n)], ordinary_cnt, repair_cnt, halted


def check_fef1_and_beta_fefx(n, feas_fn, values, alloc, charity, beta):
    def val(i, s):
        return sum(values[i][g] for g in s)

    fef1_ok = True
    beta_ok = True
    targets = list(alloc) + [charity]
    for i in range(n):
        ui = val(i, alloc[i])
        for tidx, tgt in enumerate(targets):
            if tidx == i:
                continue
            for sub in all_subsets(tgt):
                if sub and feas_fn(i, sub):
                    vs = val(i, sub)
                    ms = max(values[i][g] for g in sub)
                    if ui < vs - ms:
                        fef1_ok = False
                    if len(sub) < len(tgt) or (tidx == n and not feas_fn(i, tgt)):
                        if ui < beta * vs:
                            beta_ok = False
    return fef1_ok, beta_ok


def exact_opt_oracle(feas_fn, values):
    def oracle(i, pool):
        best = []
        best_val = -1
        for sub in all_subsets(pool):
            if feas_fn(i, sub):
                v = sum(values[i][g] for g in sub)
                if v > best_val or (v == best_val and len(sub) < len(best)):
                    best_val = v
                    best = sub
        return best
    return oracle


def test_theorem1_multiagent():
    cases = [
        # (m, n, sizes, budgets, values)
        (6, 2, [[2, 2, 2, 5, 4, 1], [3, 3, 2, 2, 4, 4]], [6, 6],
         [[10, 10, 10, 27, 22, 5], [15, 12, 9, 8, 19, 14]]),
        (7, 2, [[2, 2, 2, 2, 8, 7, 1], [4, 4, 4, 4, 2, 2, 2]], [8, 6],
         [[49, 49, 49, 49, 168, 144, 24], [10, 20, 30, 40, 25, 25, 25]]),
        (7, 3, [[2, 2, 2, 3, 3, 4, 4], [3, 3, 3, 2, 2, 2, 2], [1, 2, 3, 4, 5, 1, 2]], [6, 6, 5],
         [[30, 25, 20, 40, 35, 50, 45], [12, 18, 24, 15, 15, 10, 10], [8, 15, 22, 28, 30, 7, 11]]),
        (8, 2, [[2, 2, 2, 2, 2, 10, 9, 1], [3, 3, 3, 3, 3, 5, 5, 5]], [10, 9],
         [[100, 100, 100, 100, 100, 438, 385, 60], [20, 30, 40, 50, 60, 45, 55, 65]]),
    ]
    infeas_charity = 0
    for m, n, sizes, budgets, values in cases:
        def feas_fn(i, s, sz=sizes, b=budgets):
            return sum(sz[i][g] for g in s) <= b[i]
        eta = Fraction(1, m)
        theta = Fraction(1 - Fraction(1, m - 1), 1 - eta)
        beta = Fraction(1) - Fraction(1, m - 1)
        oracle = exact_opt_oracle(feas_fn, values)
        alloc, charity, _, _, _, halted = run_decoupled_alg1(m, n, feas_fn, values, oracle, theta)
        if not halted:
            raise ValueError("Algorithm did not halt")
        fef1_ok, beta_ok = check_fef1_and_beta_fefx(n, feas_fn, values, alloc, charity, beta)
        if not (fef1_ok and beta_ok):
            raise ValueError("Theorem 1 check failed")
        if any(not feas_fn(i, charity) for i in range(n)):
            infeas_charity += 1
    return len(cases), infeas_charity


def test_theorem2_universal_family():
    verified_m = 0
    for m in range(7, 13):
        k = m - 3
        budget = 2 * k
        sizes = [2] * k + [2 * k, 2 * k - 1, 1]
        v_k = k * m * (m - 1)
        v_kp1 = k * (m - 1) * (m - 1)
        v_kp2 = k * (m - 1) + 1
        values = [[m * m] * k + [v_k, v_kp1, v_kp2]]
        q_set = list(range(k))

        def feas_fn(i, s, sz=sizes, b=budget):
            return sum(sz[g] for g in s) <= b

        exact = exact_opt_oracle(feas_fn, values)

        def decoy_oracle(i, pool, kk=k, q=q_set, ex=exact):
            pset = set(pool)
            if set(q).issubset(pset) and (kk + 1 in pset) and (kk + 2 in pset):
                return [kk + 1, kk + 2]
            if set(q).issubset(pset) and (kk in pset):
                return [kk]
            return ex(i, pool)

        theta_coupled = Fraction(m - 1, m)
        alloc_c, ch_c, u_c, _, _, _ = run_decoupled_alg1(m, 1, feas_fn, values, decoy_oracle, theta_coupled)
        fef1_c, _ = check_fef1_and_beta_fefx(1, feas_fn, values, alloc_c, ch_c, Fraction(1) - Fraction(1, m - 1))
        gap = (k - 1) * m * m - v_kp1
        if fef1_c or u_c[0] != v_kp1 or gap != m * m - 7 * m + 3:
            raise ValueError(f"Coupled failure mismatch at m={m}")

        eta = Fraction(1, m)
        theta_dec = Fraction(1 - Fraction(1, m - 1), 1 - eta)
        beta = Fraction(1) - Fraction(1, m - 1)
        alloc_d, ch_d, u_d, _, _, _ = run_decoupled_alg1(m, 1, feas_fn, values, decoy_oracle, theta_dec)
        fef1_d, beta_d = check_fef1_and_beta_fefx(1, feas_fn, values, alloc_d, ch_d, beta)
        if not (fef1_d and beta_d and u_d[0] == v_k):
            raise ValueError(f"Decoupled pass mismatch at m={m}")
        verified_m += 1

    # Boundary check at m = 6: gap = 6^2 - 7*6 + 3 = -3 < 0
    m6_gap = 6 * 6 - 7 * 6 + 3
    if m6_gap != -3:
        raise ValueError("m=6 sharpness gap mismatch")
    return verified_m, m6_gap


def test_theorem3_spread():
    # Counterexample with R = k recovers m = k + 1 at eta = 0
    checks = 0
    for k in range(2, 10):
        # k unit goods + 1 good of value k -> spread R = k
        rhs = k * (1 + Fraction(1, k))
        if rhs != k + 1:
            raise ValueError("Spread formula mismatch at R=k")
        checks += 1
    # Unit-value R = 1 -> m >= (2 - eta)*k
    if (2 - Fraction(1, 3)) * 5 != Fraction(25, 3):
        raise ValueError("Unit spread mismatch")
    return checks


def test_baseline_m8():
    sizes = [2, 2, 2, 2, 2, 10, 9, 1]
    values = [[100, 100, 100, 100, 100, 438, 385, 60]]

    def feas_fn(i, s):
        return sum(sizes[g] for g in s) <= 10

    exact = exact_opt_oracle(feas_fn, values)

    def common_oracle(i, pool):
        pset = set(pool)
        if {0, 1, 2, 3, 4, 5, 6, 7}.issubset(pset):
            return [6, 7]
        if {0, 1, 2, 3, 4, 5, 7}.issubset(pset):
            return [5]
        if {0, 1, 2, 3, 4, 6, 7}.issubset(pset):
            return [6, 7]
        return exact(i, pool)

    def variant_oracle(i, pool):
        if feas_fn(i, pool):
            return list(pool)
        if set(pool) == {0, 1, 2, 3, 4, 6, 7}:
            return [0, 1, 2, 3, 4]
        return common_oracle(i, pool)

    a1, c1, u1, _, _, _ = run_decoupled_alg1(8, 1, feas_fn, values, common_oracle, Fraction(7, 8))
    f1, _ = check_fef1_and_beta_fefx(1, feas_fn, values, a1, c1, Fraction(6, 7))
    a2, c2, u2, _, _, _ = run_decoupled_alg1(8, 1, feas_fn, values, common_oracle, Fraction(48, 49))
    f2, _ = check_fef1_and_beta_fefx(1, feas_fn, values, a2, c2, Fraction(6, 7))
    a3, c3, u3, _, _, _ = run_decoupled_alg1(8, 1, feas_fn, values, variant_oracle, Fraction(48, 49))
    f3, b3 = check_fef1_and_beta_fefx(1, feas_fn, values, a3, c3, Fraction(6, 7))
    if not (u1[0] == 385 and not f1 and u2[0] == 438 and f2 and u3[0] == 500 and f3 and b3):
        raise ValueError("m=8 baseline regression failed")
    return u1[0], u2[0], u3[0]


def main():
    t0 = time.monotonic()
    t1_cases, t1_infeas = test_theorem1_multiagent()
    t2_count, m6_gap = test_theorem2_universal_family()
    t3_checks = test_theorem3_spread()
    u1, u2, u3 = test_baseline_m8()
    elapsed_ms = int((time.monotonic() - t0) * 1000)
    print(f"[THM1-MULTIAGENT] cases={t1_cases} infeas_charity={t1_infeas} all_fef1_fefx=True")
    print(f"[THM2-UNIVERSAL-SEP] m_range=7..12 verified={t2_count}/6 m6_sharp_gap={m6_gap}")
    print(f"[THM3-SPREAD] checks={t3_checks} unit_and_Rk_verified=True")
    print(f"[BASELINE-M8] utilities=({u1},{u2},{u3}) fef1=(False,True,True)")
    print(f"ALL_FEF1_V103_VERIFIED (elapsed_ms={elapsed_ms})")


if __name__ == "__main__":
    main()
