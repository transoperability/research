"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ25 (1.0.0-rc1).

Certifies Theorem 1 (Fiber-Wise Forced-Core Zero-Drop Coupling), Corollary 1
(Universal Fiber-Wise Single-Level Collapse to j = k - 1), and Corollary 2
(Strict Sharpness over Unconstrained OQ23 Outer-Spill Bound c_min).

For every reachable finite jump target k in K_r with k > r + 1, define the
target fiber:
  F_r(k) = {sigma in S_{|S_r|} : k*(sigma) == k}.

For each skipped level r < j < k:
  U_i = -delta_0(i) = W_i - H_{S_i}(h_bar)
  a_j_max_F = min(m_r, t_{S_j}, min_{r < i <= j} U_i)
  c_min_F(j) = m_r - a_j_max_F.

Theorem 1 (exact iff whenever c_min_F(j) is attained in F_r(k)):
  (for all sigma in F_r(k), pi in S_{|A_k|}, Delta_out^{sigma,pi}(j) == 0)
    <==> nu_in^{h_bar}(j, delta_0(k) + m_r - c_min_F(j))
         < nu_out^{h_bar}(j, c_min_F(j) + 1).

Corollary 1 (universal collapse inside fiber F_r(k)):
  (for all sigma in F_r(k), pi in S_{|A_k|}, for all j, Delta_out^{sigma,pi}(j) == 0)
    <==> nu_in^{h_bar}(k-1, delta_0(k) + m_r - c_min_F(k-1))
         < nu_out^{h_bar}(k-1, c_min_F(k-1) + 1).

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


INF = 1000000000


def delta_site(x, w, q):
    return w + q * x


def block_sum(h, blk):
    s = 0
    for p in blk:
        s += h[p]
    return s


def greedy_alloc(subset, budget, weights, quads, n_sites, rank_map=None):
    """Canonical greedy minimizer on subset with tie-breaker (delta, rank[p])."""
    h = [0] * n_sites
    for _ in range(budget):
        best_p = subset[0]
        best_d = delta_site(h[best_p], weights[best_p], quads[best_p])
        best_r = best_p if rank_map is None else rank_map[best_p]
        for p in subset[1:]:
            d = delta_site(h[p], weights[p], quads[p])
            r = p if rank_map is None else rank_map[p]
            if d < best_d or (d == best_d and r < best_r):
                best_d = d
                best_p = p
                best_r = r
        h[best_p] += 1
    return h


def peel_from_baseline(h_cand, annulus, delta, weights, quads, rank_map):
    """Place delta extra unit hits onto annulus starting from h_cand under rank_map."""
    h = list(h_cand)
    for _ in range(delta):
        best_p = annulus[0]
        best_d = delta_site(h[best_p], weights[best_p], quads[best_p])
        best_r = rank_map[best_p]
        for p in annulus[1:]:
            d = delta_site(h[p], weights[p], quads[p])
            r = rank_map[p]
            if d < best_d or (d == best_d and r < best_r):
                best_d = d
                best_p = p
                best_r = r
        h[best_p] += 1
    return h


def kth_val(h_base, subset, k, weights, quads):
    """Return k-th smallest marginal VALUE on subset starting from h_base."""
    extra = {}
    for p in subset:
        extra[p] = 0
    last_d = None
    for _ in range(k):
        best_p = subset[0]
        best_d = delta_site(h_base[best_p] + extra[best_p], weights[best_p], quads[best_p])
        for p in subset[1:]:
            d = delta_site(h_base[p] + extra[p], weights[p], quads[p])
            if d < best_d:
                best_d = d
                best_p = p
        last_d = best_d
        extra[best_p] += 1
    return last_d


def forced_core_info(s_r, w_r, weights, quads, n_sites):
    """Compute common water level lambda_r, forced core h_bar, and tie-hit count m_r."""
    lam = kth_val([0] * n_sites, s_r, w_r, weights, quads)
    h_bar = [0] * n_sites
    used = 0
    for p in s_r:
        t = 0
        while delta_site(t, weights[p], quads[p]) < lam:
            t += 1
        h_bar[p] = t
        used += t
    m_r = w_r - used
    return lam, h_bar, m_r


def count_tie_slots(subset, h_bar, lam, weights, quads):
    """Count marginal slots equal to lam inside subset starting from h_bar."""
    cnt = 0
    for p in subset:
        t = h_bar[p]
        while delta_site(t, weights[p], quads[p]) == lam:
            cnt += 1
            t += 1
    return cnt


def all_permutations(items):
    """Generate all permutations of items without importing itertools."""
    if len(items) <= 1:
        yield list(items)
        return
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1:]
        for tail in all_permutations(rest):
            yield [head] + tail


def cap_from_budget(mu, r_ell):
    return (mu + r_ell + 1) >> 1


def extract_chain(h0, levels, mu, budgets):
    seen = {}
    for ell in range(len(levels)):
        cap = cap_from_budget(mu, budgets[ell])
        for blk in levels[ell]:
            if block_sum(h0, blk) > cap:
                key = tuple(blk)
                if key not in seen or cap < seen[key]:
                    seen[key] = cap
    chain = sorted(seen.items(), key=lambda item: -len(item[0]))
    out = []
    cur_min = mu
    for blk, raw_cap in chain:
        if raw_cap < cur_min:
            cur_min = raw_cap
        out.append((list(blk), cur_min))
    return out


def build_instances():
    levels3 = [
        [[0, 1, 2, 3], [4]],
        [[0, 1, 2], [3], [4]],
        [[0, 1], [2], [3], [4]],
    ]
    levels4 = [
        [[0, 1, 2, 3, 4], [5]],
        [[0, 1, 2, 3], [4], [5]],
        [[0, 1, 2], [3], [4], [5]],
        [[0, 1], [2], [3], [4], [5]],
    ]
    return [
        # L=3 SHIFT fibers (k=2 inside {1, 2})
        {
            "name": "fib_shift_l3_1_5", "k_target": 2, "expect_cls": "FIBER_ROBUST",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 1, 5, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "fib_shift_l3_2_6", "k_target": 2, "expect_cls": "FIBER_ROBUST",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 2, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "fib_shift_l3_4_6", "k_target": 2, "expect_cls": "FIBER_FRAGILE",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 4, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "fib_shift_l3_5_6", "k_target": 2, "expect_cls": "FIBER_FAILS",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 5, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        # L=3 VANISH fibers (k=2 inside {2, NONE})
        {
            "name": "fib_vanish_oq22_l3_2_3", "k_target": 2, "expect_cls": "FIBER_ROBUST",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 2, 3, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "fib_vanish_l3_2_2", "k_target": 2, "expect_cls": "FIBER_FRAGILE",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 2, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "fib_vanish_l3_3_2", "k_target": 2, "expect_cls": "FIBER_FAILS",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 3, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        # L=4 GAPPED fibers!
        {
            "name": "fib_gapped_l4_0_6_6", "k_target": 2, "expect_cls": "FIBER_ROBUST",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 0, 6, 6, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
        {
            "name": "fib_gapped_l4_2_4_6", "k_target": 3, "expect_cls": "FIBER_FRAGILE",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 2, 4, 6, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
        {
            "name": "fib_gapped_l4_2_5_6", "k_target": 3, "expect_cls": "FIBER_ROBUST",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 2, 5, 6, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
    ]


def main():
    negative = "--negative" in sys.argv
    instances = build_instances()
    passed = 0
    failed = 0
    total_pairs = 0
    total_fib_sigs = 0
    classes_seen = set()

    for inst in instances:
        name = inst["name"]
        k_tgt = inst["k_target"]
        exp_cls = inst["expect_cls"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]

        all_sites = list(range(n_sites))
        h0 = greedy_alloc(all_sites, mu, w, q, n_sites)
        chain = extract_chain(h0, levels, mu, budgets)
        s_r, w_r = chain[0]
        m_len = len(chain)
        lam, h_bar, m_r = forced_core_info(s_r, w_r, w, q, n_sites)
        t_sr = count_tie_slots(s_r, h_bar, lam, w, q)

        # Build the exact target fiber F_r(k_tgt)
        fiber_hcs = []
        for sig in all_permutations(s_r):
            smap = {}
            for idx in range(len(sig)):
                smap[sig[idx]] = idx
            hc = greedy_alloc(s_r, w_r, w, q, n_sites, smap)
            vk = INF
            for k in range(1, m_len):
                if block_sum(hc, chain[k][0]) > chain[k][1]:
                    vk = k
                    break
            if vk == k_tgt:
                fiber_hcs.append(hc)

        if len(fiber_hcs) == 0:
            failed += 1
            print("FAIL", name, "empty_fiber")
            continue

        total_fib_sigs += len(fiber_hcs)
        sk, wk = chain[k_tgt]
        sk_set = set(sk)
        annulus = [p for p in s_r if p not in sk_set]
        pis = list(all_permutations(annulus))
        delta_0 = block_sum(h_bar, sk) - wk

        # Exhaustive check over F_r(k_tgt) x S_{|A_k|}
        actual_j = {}
        for j in range(1, k_tgt):
            actual_j[j] = True
        inst_pairs = 0
        good_pairs = 0
        for hc in fiber_hcs:
            d = block_sum(hc, sk) - wk
            for pi in pis:
                pmap = {}
                for idx in range(len(pi)):
                    pmap[pi[idx]] = idx
                hp = peel_from_baseline(hc, annulus, d, w, q, pmap)
                pair_ok = True
                for j in range(1, k_tgt):
                    sj_set = set(chain[j][0])
                    mo = [p for p in s_r if p not in sj_set]
                    if block_sum(hp, mo) - block_sum(hc, mo) != 0:
                        pair_ok = False
                        actual_j[j] = False
                inst_pairs += 1
                if pair_ok:
                    good_pairs += 1
        total_pairs += inst_pairs

        # Check Theorem 1 (fiber-tight forced-core iff + attainment check)
        iff_ok = True
        all_attained = True
        deep_cmin = None
        deep_naive_cmin = None
        deep_ni = None
        deep_no = None
        for j in range(1, k_tgt):
            sj = chain[j][0]
            sj_set = set(sj)
            mi = [p for p in sj if p not in sk_set]
            mo = [p for p in s_r if p not in sj_set]
            t_sj = count_tie_slots(sj, h_bar, lam, w, q)
            t_out = t_sr - t_sj
            naive_cmin = m_r - t_sj if m_r > t_sj else 0
            aj_max = m_r if m_r < t_sj else t_sj
            u_min = -(block_sum(h_bar, chain[1][0]) - chain[1][1])
            for i in range(2, j + 1):
                ui = -(block_sum(h_bar, chain[i][0]) - chain[i][1])
                if ui < u_min:
                    u_min = ui
            aj_fib_max = aj_max if aj_max < u_min else u_min
            cmin_fib = m_r - aj_fib_max
            # Verify cmin_fib is actually attained by at least one sigma in F_r(k_tgt)
            att = False
            for hc in fiber_hcs:
                cj = block_sum(hc, mo) - block_sum(h_bar, mo)
                if cj == cmin_fib:
                    att = True
                    break
            if not att:
                all_attained = False

            if negative and name == "fib_shift_l3_1_5" and j == k_tgt - 1:
                # Negative control: use unconstrained OQ23 c_min (ignores U_1 cap)
                use_c = naive_cmin
            else:
                use_c = cmin_fib

            nu_in = kth_val(h_bar, mi, delta_0 + m_r - use_c, w, q)
            nu_out = kth_val(h_bar, mo, use_c + 1, w, q)
            pred = (nu_in < nu_out)
            if pred != actual_j[j]:
                iff_ok = False
            if j == k_tgt - 1:
                deep_cmin = cmin_fib
                deep_naive_cmin = naive_cmin
                deep_ni = nu_in
                deep_no = nu_out

        # Corollary 1: universal collapse to j = k_tgt - 1
        all_ok_pairs = (good_pairs == inst_pairs)
        col_pred = (deep_ni < deep_no)
        col_ok = (col_pred == all_ok_pairs)

        if all_ok_pairs:
            cls = "FIBER_ROBUST"
        elif good_pairs > 0:
            cls = "FIBER_FRAGILE"
        else:
            cls = "FIBER_FAILS"
        classes_seen.add(cls)

        ok = iff_ok and col_ok and all_attained and (cls == exp_cls)
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        print(
            tag, name,
            "L=" + str(len(levels)),
            "k=" + str(k_tgt),
            "fib=" + str(len(fiber_hcs)),
            "cF=" + str(deep_cmin) + "(n=" + str(deep_naive_cmin) + ")",
            "wc=" + str(deep_ni) + "vs" + str(deep_no),
            "pairs=" + str(good_pairs) + "/" + str(inst_pairs),
            "cls=" + cls,
            "att=" + str(all_attained),
            "iff=" + str(iff_ok),
            "col=" + str(col_ok),
        )

    trichotomy_ok = (
        "FIBER_ROBUST" in classes_seen
        and "FIBER_FRAGILE" in classes_seen
        and "FIBER_FAILS" in classes_seen
    )
    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "TOTAL_FIBER_SIGS=" + str(total_fib_sigs),
        "TOTAL_PAIRS=" + str(total_pairs),
        "TRICHOTOMY_COMPLETE=" + str(trichotomy_ok),
    )
    if failed > 0 or not trichotomy_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
