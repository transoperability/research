r"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ23 (1.0.1).

Certifies Theorem 1 (Forced-Core Joint Pre-Peel/Post-Peel Criterion),
Corollary 1 (Universal Joint Single-Level Collapse), Corollary 2 (Exact
JOINT_FAILS Criterion via c_max), and Corollary 3 (Strict Separation from
Fixed-Baseline Invariance) for Full-Suffix Jump-Peel.

Uses 0-based active-chain indexing (r = 0, S_0, skipped levels 1..k*-1,
first violated suffix level k* >= r + 2).

For every jump r -> k* invariant across all pre-peel permutations sigma in S_{|S_r|}:
  - Let lambda_r be the W_r-th smallest marginal value on S_r (common water level).
  - Let h_bar_p = |{t >= 0 : Delta_p(t) < lambda_r}| be the forced core on S_r.
  - Let m_r = W_r - sum_{p in S_r} h_bar_p >= 1 be the tie-hit count at lambda_r.
  - Let delta_0 = H_{S_{k*}}(h_bar) - W_{k*}.
  - For each skipped level r < j < k* with non-empty M_in(j), M_out(j):
      c_min(j) = max(0, m_r - t_{S_j})
      c_max(j) = min(m_r, t_{M_out(j)})

Exact Joint Trichotomy (at j = k* - 1):
  - JOINT_ROBUST (all pairs survive):
      nu_in^{h_bar}(j, delta_0 + m_r - c_min(j)) < nu_out^{h_bar}(j, c_min(j) + 1)
  - JOINT_FAILS (zero pairs survive):
      nu_in^{h_bar}(j, delta_0 + m_r - c_max(j)) > nu_out^{h_bar}(j, c_max(j) + 1)
  - JOINT_FRAGILE (0 < surviving pairs < total pairs):
      neither inequality holds.

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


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
        # L=3 complete trichotomy (|S_0|=4, |A|=2 -> 24 x 2 = 48 pairs each)
        {
            "name": "jrobust_l3_w2_1_w3_4", "expect_cls": "JOINT_ROBUST",
            "expect_sep": False,
            "mu": 10, "n_sites": 5, "weights": [0, 0, 1, 4, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "jrobust_l3_w2_2_w3_5", "expect_cls": "JOINT_ROBUST",
            "expect_sep": False,
            "mu": 10, "n_sites": 5, "weights": [0, 0, 2, 5, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "jfragile_sep_l3_4_4", "expect_cls": "JOINT_FRAGILE",
            "expect_sep": True,
            "mu": 10, "n_sites": 5, "weights": [0, 0, 4, 4, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "jfragile_sep_l3_5_4", "expect_cls": "JOINT_FRAGILE",
            "expect_sep": True,
            "mu": 10, "n_sites": 5, "weights": [0, 0, 5, 4, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "jfragile_tie_l3_1_3", "expect_cls": "JOINT_FRAGILE",
            "expect_sep": False,
            "mu": 10, "n_sites": 5, "weights": [0, 0, 1, 3, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        {
            "name": "jfails_l3_3_4", "expect_cls": "JOINT_FAILS",
            "expect_sep": False,
            "mu": 10, "n_sites": 5, "weights": [0, 0, 3, 4, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [8, 6, 0],
        },
        # L=3 shifted budget (mu=12, budgets=[10,8,2])
        {
            "name": "jrobust_l3_m12_3_6", "expect_cls": "JOINT_ROBUST",
            "expect_sep": False,
            "mu": 12, "n_sites": 5, "weights": [0, 0, 3, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [10, 8, 2],
        },
        {
            "name": "jfragile_sep_l3_m12_6_6", "expect_cls": "JOINT_FRAGILE",
            "expect_sep": True,
            "mu": 12, "n_sites": 5, "weights": [0, 0, 6, 6, 20], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [10, 8, 2],
        },
        # L=4 (|S_0|=5, |A|=3 -> 120 x 6 = 720 pairs each)
        {
            "name": "jfragile_l4_m12_3_5_5", "expect_cls": "JOINT_FRAGILE",
            "expect_sep": False,
            "mu": 12, "n_sites": 6, "weights": [0, 0, 3, 5, 5, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
        {
            "name": "jfails_l4_m12_5_5_5", "expect_cls": "JOINT_FAILS",
            "expect_sep": False,
            "mu": 12, "n_sites": 6, "weights": [0, 0, 5, 5, 5, 20], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
    ]


def parse_args(argv):
    negative = False
    for arg in argv[1:]:
        if arg == "--negative":
            negative = True
        else:
            sys.stderr.write("ERROR: unrecognized argument: " + arg + "\n")
            sys.exit(2)
    return negative


def main():
    negative = parse_args(sys.argv)
    instances = build_instances()
    passed = 0
    failed = 0
    total_pairs = 0
    classes_seen = set()
    sep_count = 0
    fails_checked = 0

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]
        exp_cls = inst["expect_cls"]
        exp_sep = inst["expect_sep"]

        all_sites = list(range(n_sites))
        h0 = greedy_alloc(all_sites, mu, w, q, n_sites)
        chain = extract_chain(h0, levels, mu, budgets)
        s1, w1 = chain[0]

        lam, h_bar, m_r = forced_core_info(s1, w1, w, q, n_sites)

        sigs = list(all_permutations(s1))
        vks = set()
        per_sig_fixed_cls = set()
        inst_pairs = 0
        good_pairs = 0

        sig_records = []
        for sig in sigs:
            smap = {}
            for idx in range(len(sig)):
                smap[sig[idx]] = idx
            hc = greedy_alloc(s1, w1, w, q, n_sites, smap)
            vk = None
            for k in range(1, len(chain)):
                sk, wk = chain[k]
                if block_sum(hc, sk) > wk:
                    vk = k
                    break
            vks.add(vk)
            sig_records.append((hc, vk))

        if len(vks) != 1 or list(vks)[0] is None or list(vks)[0] <= 1:
            failed += 1
            print("FAIL", name, "non_invariant_jump", str(vks))
            continue

        kstar = list(vks)[0]
        sk, wk = chain[kstar]
        sk_set = set(sk)
        annulus = [p for p in s1 if p not in sk_set]
        pis = list(all_permutations(annulus))
        delta_0 = block_sum(h_bar, sk) - wk

        level_actual = {}
        for j in range(1, kstar):
            level_actual[j] = True

        for hc, _vk in sig_records:
            d = block_sum(hc, sk) - wk
            sj_deep = chain[kstar - 1][0]
            sj_deep_set = set(sj_deep)
            mi_deep = [p for p in sj_deep if p not in sk_set]
            mo_deep = [p for p in s1 if p not in sj_deep_set]
            ni_s = kth_val(hc, mi_deep, d, w, q)
            no_s = kth_val(hc, mo_deep, 1, w, q)
            if ni_s < no_s:
                per_sig_fixed_cls.add("ROBUST")
            elif ni_s == no_s:
                per_sig_fixed_cls.add("FRAGILE")
            else:
                per_sig_fixed_cls.add("FAILS")

            for pi in pis:
                pmap = {}
                for idx in range(len(pi)):
                    pmap[pi[idx]] = idx
                hp = peel_from_baseline(hc, annulus, d, w, q, pmap)
                pair_ok = True
                for j in range(1, kstar):
                    sj_set = set(chain[j][0])
                    mid_out = [p for p in s1 if p not in sj_set]
                    if block_sum(hp, mid_out) - block_sum(hc, mid_out) != 0:
                        pair_ok = False
                        level_actual[j] = False
                inst_pairs += 1
                if pair_ok:
                    good_pairs += 1

        total_pairs += inst_pairs

        # Verify Theorem 1 (per-level forced-core iff) & Corollary 2 (c_max FAILS iff)
        iff_ok = True
        deep_nu_in = None
        deep_nu_out = None
        deep_cmin = None
        deep_cmax = None
        deep_fails_pred = None
        for j in range(1, kstar):
            sj = chain[j][0]
            sj_set = set(sj)
            mid_in = [p for p in sj if p not in sk_set]
            mid_out = [p for p in s1 if p not in sj_set]
            if not mid_in or not mid_out:
                iff_ok = False
                continue
            t_sj = count_tie_slots(sj, h_bar, lam, w, q)
            t_mo = count_tie_slots(mid_out, h_bar, lam, w, q)
            c_min = m_r - t_sj if m_r > t_sj else 0
            c_max = m_r if m_r < t_mo else t_mo
            nu_in_wc = kth_val(h_bar, mid_in, delta_0 + m_r - c_min, w, q)
            nu_out_wc = kth_val(h_bar, mid_out, c_min + 1, w, q)
            nu_in_bc = kth_val(h_bar, mid_in, delta_0 + m_r - c_max, w, q)
            nu_out_bc = kth_val(h_bar, mid_out, c_max + 1, w, q)
            if negative and name == "jfragile_tie_l3_1_3" and j == kstar - 1:
                # Negative control: falsely relax strict < to <= at the tie boundary 5 == 5
                pred = (nu_in_wc <= nu_out_wc)
            else:
                pred = (nu_in_wc < nu_out_wc)
            if pred != level_actual[j]:
                iff_ok = False
            if j == kstar - 1:
                deep_nu_in = nu_in_wc
                deep_nu_out = nu_out_wc
                deep_cmin = c_min
                deep_cmax = c_max
                deep_fails_pred = (nu_in_bc > nu_out_bc)

        # Verify Corollary 1 (universal joint collapse to j = k* - 1)
        all_pairs_ok = (good_pairs == inst_pairs)
        if negative and name == "jfragile_tie_l3_1_3":
            pred_col = (deep_nu_in <= deep_nu_out)
        else:
            pred_col = (deep_nu_in < deep_nu_out)
        col_ok = (pred_col == all_pairs_ok)

        # Verify Corollary 2 (exact JOINT_FAILS iff via c_max)
        zero_pairs_ok = (good_pairs == 0)
        fails_ok = (deep_fails_pred == zero_pairs_ok)
        if fails_ok:
            fails_checked += 1

        if all_pairs_ok:
            cls = "JOINT_ROBUST"
        elif good_pairs > 0:
            cls = "JOINT_FRAGILE"
        else:
            cls = "JOINT_FAILS"
        classes_seen.add(cls)

        has_sep = (
            "ROBUST" in per_sig_fixed_cls
            and ("FAILS" in per_sig_fixed_cls or "FRAGILE" in per_sig_fixed_cls)
        )
        if has_sep:
            sep_count += 1

        ok = iff_ok and col_ok and fails_ok and (cls == exp_cls) and (has_sep == exp_sep)
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        print(
            tag, name,
            "L=" + str(len(levels)),
            "k*=" + str(kstar),
            "lam=" + str(lam),
            "mr=" + str(m_r),
            "cmin=" + str(deep_cmin),
            "cmax=" + str(deep_cmax),
            "wc=" + str(deep_nu_in) + "vs" + str(deep_nu_out),
            "pairs=" + str(good_pairs) + "/" + str(inst_pairs),
            "cls=" + cls,
            "sep=" + str(has_sep),
            "iff=" + str(iff_ok),
            "col=" + str(col_ok),
            "fails_iff=" + str(fails_ok),
        )

    trichotomy_ok = (
        failed == 0
        and "JOINT_ROBUST" in classes_seen
        and "JOINT_FRAGILE" in classes_seen
        and "JOINT_FAILS" in classes_seen
    )
    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "TOTAL_PAIRS=" + str(total_pairs),
        "SEP_INSTANCES=" + str(sep_count),
        "FAILS_CHECKED=" + str(fails_checked),
        "TRICHOTOMY_COMPLETE=" + str(trichotomy_ok),
    )
    if failed > 0 or not trichotomy_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
