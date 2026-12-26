"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ24 (1.0.0-rc1).

Certifies Theorem 1 (Exact Forced-Core Jump-Target Extremes), Theorem 2
(Complete Reachability Criterion for Jump-Target Set K_r, including non-
contiguous gaps), and Corollary 1 (Four-Regime Classification: INVARIANT,
SHIFT, VANISH, and GAPPED) for Full-Suffix Jump-Peel Laminar Water-Filling.

For every laminar chain S_r supset S_{r+1} supset ... supset S_L with cap W_r:
  - Let lambda_r be the W_r-th smallest marginal value on S_r.
  - Let h_bar_p = |{t >= 0 : Delta_p(t) < lambda_r}| be the forced core.
  - Let m_r = W_r - H_{S_r}(h_bar) >= 1 be the tie-hit count at lambda_r.
  - For each k > r:
      delta_0(k) = H_{S_k}(h_bar) - W_k
      a_k_min = max(0, m_r - (t_{S_r} - t_{S_k}))
      a_k_max = min(m_r, t_{S_k})
      L_k = max(0, 1 - delta_0(k)),   U_k = -delta_0(k).

Theorem 1 (Exact Extremes over all sigma in S_{|S_r|}):
  - k_min = min({k > r : delta_0(k) + a_k_max > 0} U {INF})  == min K_r
  - k_max = min({k > r : delta_0(k) + a_k_min > 0} U {INF})  == max K_r
  - k*(sigma) is invariant across all sigma  <==>  k_min == k_max.

Theorem 2 (Exact Reachability of Every Individual Target k in K_r):
  - Finite k in K_r  <==>  (a_k_max >= L_k) and
                           (for all r < j < k: max(L_k, a_j_min) <= U_j).
  - No-jump (None) in K_r  <==>  (for all j > r: a_j_min <= U_j).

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
        # 1-2: INVARIANT (k_min == k_max < INF)
        {
            "name": "inv_l3_1_4", "expect_regime": "INVARIANT",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 1, 4, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "inv_l3_4_4", "expect_regime": "INVARIANT",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 4, 4, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        # 3-4: VANISH (k_min < k_max == INF, including OQ22 robust_l3_w3_3)
        {
            "name": "vanish_oq22_l3_2_3", "expect_regime": "VANISH",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 2, 3, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "vanish_l3_2_2", "expect_regime": "VANISH",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 2, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        # 5-7: SHIFT (k_min < k_max < INF)
        {
            "name": "shift_l3_1_5", "expect_regime": "SHIFT",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 1, 5, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "shift_l3_2_6", "expect_regime": "SHIFT",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 2, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "shift_l3_4_6", "expect_regime": "SHIFT",
            "mu": 10, "n_sites": 5, "weights": [0, 0, 4, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        # 8: L=4 contiguous triple {1, 2, None}
        {
            "name": "gapped_l4_0_6_6", "expect_regime": "GAPPED",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 0, 6, 6, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
        # 9-10: L=4 GAPPED triples {1, 3, None} (level 2 unreachable!)
        {
            "name": "gapped_l4_2_4_6", "expect_regime": "GAPPED",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 2, 4, 6, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
        {
            "name": "gapped_l4_2_5_6", "expect_regime": "GAPPED",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 2, 5, 6, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
    ]


def main():
    negative = "--negative" in sys.argv
    instances = build_instances()
    passed = 0
    failed = 0
    total_perms = 0
    regimes_seen = set()

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]
        exp_reg = inst["expect_regime"]

        all_sites = list(range(n_sites))
        h0 = greedy_alloc(all_sites, mu, w, q, n_sites)
        chain = extract_chain(h0, levels, mu, budgets)
        s_r, w_r = chain[0]
        m_len = len(chain)

        lam, h_bar, m_r = forced_core_info(s_r, w_r, w, q, n_sites)
        t_sr = count_tie_slots(s_r, h_bar, lam, w, q)

        a_min = {}
        a_max = {}
        l_req = {}
        u_cap = {}
        for k in range(1, m_len):
            sk, wk = chain[k]
            d0 = block_sum(h_bar, sk) - wk
            t_sk = count_tie_slots(sk, h_bar, lam, w, q)
            t_out = t_sr - t_sk
            a_min[k] = m_r - t_out if m_r > t_out else 0
            a_max[k] = m_r if m_r < t_sk else t_sk
            l_req[k] = 1 - d0 if 1 - d0 > 0 else 0
            u_cap[k] = -d0

        # Theorem 1 prediction: k_min, k_max
        pred_kmin = INF
        pred_kmax = INF
        for k in range(1, m_len):
            if pred_kmin == INF and a_max[k] >= l_req[k] and (1 - u_cap[k]) + a_max[k] > 0:
                pred_kmin = k
            if pred_kmax == INF and a_min[k] >= l_req[k] and (1 - u_cap[k]) + a_min[k] > 0:
                pred_kmax = k

        # Theorem 2 prediction: exact reachable set K_r
        pred_set = set()
        for k in range(1, m_len):
            ok_k = (a_max[k] >= l_req[k])
            for j in range(1, k):
                if negative and name == "gapped_l4_2_4_6" and k == 2:
                    # Negative control: falsely drop the upper-bound guard max(L_k, a_j_min) <= U_j
                    continue
                lhs = l_req[k] if l_req[k] > a_min[j] else a_min[j]
                if lhs > u_cap[j]:
                    ok_k = False
            if ok_k:
                pred_set.add(k)

        no_jump_ok = True
        for j in range(1, m_len):
            if a_min[j] > u_cap[j]:
                no_jump_ok = False
        if no_jump_ok:
            pred_set.add(INF)

        # Exhaustive check over ALL sigma in S_{|S_r|}
        sigs = list(all_permutations(s_r))
        total_perms += len(sigs)
        actual_counts = {}
        actual_set = set()
        for sig in sigs:
            smap = {}
            for idx in range(len(sig)):
                smap[sig[idx]] = idx
            hc = greedy_alloc(s_r, w_r, w, q, n_sites, smap)
            vk = INF
            for k in range(1, m_len):
                if block_sum(hc, chain[k][0]) > chain[k][1]:
                    vk = k
                    break
            actual_set.add(vk)
            actual_counts[vk] = actual_counts.get(vk, 0) + 1

        actual_kmin = min(actual_set)
        actual_kmax = max(actual_set)

        ext_ok = (pred_kmin == actual_kmin) and (pred_kmax == actual_kmax)
        set_ok = (pred_set == actual_set)

        # Classify regime
        fin_vals = sorted(x for x in actual_set if x != INF)
        is_gapped = False
        if len(fin_vals) >= 2:
            for mid in range(fin_vals[0] + 1, fin_vals[-1]):
                if mid not in actual_set:
                    is_gapped = True
        if INF in actual_set and len(fin_vals) >= 1 and fin_vals[-1] < m_len - 1:
            # Check gap between highest finite target and INF (missing suffix level)
            if len(fin_vals) >= 1:
                for mid in range(fin_vals[0] + 1, m_len):
                    if mid not in actual_set:
                        is_gapped = True

        if actual_kmin == actual_kmax:
            regime = "INVARIANT"
        elif is_gapped:
            regime = "GAPPED"
        elif INF in actual_set:
            regime = "VANISH"
        else:
            regime = "SHIFT"
        regimes_seen.add(regime)

        ok = ext_ok and set_ok and (regime == exp_reg)
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        # Format reachable set cleanly
        parts = []
        for x in sorted(actual_set):
            lbl = "NONE" if x == INF else str(x)
            parts.append(lbl + ":" + str(actual_counts[x]))
        print(
            tag, name,
            "L=" + str(len(levels)),
            "lam=" + str(lam),
            "mr=" + str(m_r),
            "ext=(" + ("NONE" if pred_kmin == INF else str(pred_kmin)) + "," + ("NONE" if pred_kmax == INF else str(pred_kmax)) + ")",
            "K={" + ",".join(parts) + "}",
            "reg=" + regime,
            "ext_ok=" + str(ext_ok),
            "set_ok=" + str(set_ok),
        )

    all_regimes_ok = (
        "INVARIANT" in regimes_seen
        and "SHIFT" in regimes_seen
        and "VANISH" in regimes_seen
        and "GAPPED" in regimes_seen
    )
    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "TOTAL_PERMS=" + str(total_perms),
        "ALL_REGIMES=" + str(all_regimes_ok),
    )
    if failed > 0 or not all_regimes_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
