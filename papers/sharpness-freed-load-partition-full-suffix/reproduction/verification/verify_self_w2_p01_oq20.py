"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ20 (1.0.1).

Certifies Theorem 1 (Sharpness of the Freed-Load Partition) for Full-Suffix
Jump-Peel Top-Down Laminar Water-Filling:

For every jump r -> k* = min V_r with freed load delta = H_{S_{k*}}(h_tilde) - W_{k*} > 0
and every skipped intermediate level r < j < k*, the exact partition
  Delta_in(j) + Delta_out(j) == delta,   Delta_in(j) >= 0,   Delta_out(j) >= 0,
  H_{S_j}(h_jp) == H_{S_j}(h_tilde) - Delta_out(j) <= W_j
admits explicit exact witnesses on L = 3 (n = 5, mu in {8, 10}) and L = 4
(n = 6, mu = 12) realizing all three regimes:
  (A) Pure-outward:          Delta_in == 0,     Delta_out == delta > 0
  (B) Strict interior split: Delta_in > 0,      Delta_out > 0
  (C) Pure-inward tight:     Delta_in == delta, Delta_out == 0, H_{S_j}(h_jp) == H_{S_j}(h_tilde) == W_j.

Moreover, the L=4 double-skip witness (r=1 -> k*=4) realizes BOTH (C) at j=2
and (B) at j=3 within a single jump. Additionally certifies global
integer-convex optimality AND exact global minimizer (argmin) counts across
all 7 instances via exhaustive enumeration over all non-negative integer
compositions (495 for mu=8,n=5; 1001 for mu=10,n=5; 6188 for mu=12,n=6).

Policy: stdlib sys only, zero floats, zero divisions, zero assert statements.
"""

import sys


def cost_site(x, w, q):
    """Separable integer-convex cost: w * x + q * x * (x - 1) // 2 via shift."""
    return w * x + ((q * x * (x - 1)) >> 1)


def delta_site(x, w, q):
    """Forward marginal difference f(x+1) - f(x) = w + q * x."""
    return w + q * x


def total_cost(h, weights, quads):
    s = 0
    for i in range(len(h)):
        s += cost_site(h[i], weights[i], quads[i])
    return s


def block_sum(h, blk):
    s = 0
    for p in blk:
        s += h[p]
    return s


def greedy_alloc(subset, budget, weights, quads, n_sites):
    """Canonical greedy minimizer on subset with tie-breaker (delta, p)."""
    h = [0] * n_sites
    for _ in range(budget):
        best_p = subset[0]
        best_d = delta_site(h[best_p], weights[best_p], quads[best_p])
        for p in subset[1:]:
            d = delta_site(h[p], weights[p], quads[p])
            if d < best_d or (d == best_d and p < best_p):
                best_d = d
                best_p = p
        h[best_p] += 1
    return h


def greedy_merge(base_h, subset, budget, weights, quads):
    res = list(base_h)
    sub_h = [0] * len(res)
    for _ in range(budget):
        best_p = subset[0]
        best_d = delta_site(sub_h[best_p], weights[best_p], quads[best_p])
        for p in subset[1:]:
            d = delta_site(sub_h[p], weights[p], quads[p])
            if d < best_d or (d == best_d and p < best_p):
                best_d = d
                best_p = p
        sub_h[best_p] += 1
    for p in subset:
        res[p] = sub_h[p]
    return res


def cap_from_budget(mu, r_ell):
    return (mu + r_ell + 1) >> 1


def check_all_caps(h, levels, mu, budgets):
    viols = []
    for ell in range(len(levels)):
        cap = cap_from_budget(mu, budgets[ell])
        for blk in levels[ell]:
            load = block_sum(h, blk)
            if load > cap:
                viols.append((ell, blk, load, cap))
    return viols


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


def bottom_up_reference(mu, n_sites, weights, quads, levels, budgets):
    all_sites = list(range(n_sites))
    h = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h, levels, mu, budgets)
    moves = 0
    if not chain:
        return h, moves, []
    for r in range(len(chain) - 1, -1, -1):
        blk, cap = chain[r]
        in_set = set(blk)
        outside = [p for p in all_sites if p not in in_set]
        while block_sum(h, blk) > cap:
            donor = None
            donor_d = None
            for p in blk:
                if h[p] > 0:
                    d = delta_site(h[p] - 1, weights[p], quads[p])
                    if donor is None or d > donor_d or (d == donor_d and p > donor):
                        donor = p
                        donor_d = d
            recv = None
            recv_d = None
            for p in outside:
                d = delta_site(h[p], weights[p], quads[p])
                if recv is None or d < recv_d or (d == recv_d and p < recv):
                    recv = p
                    recv_d = d
            h[donor] -= 1
            h[recv] += 1
            moves += 1
    return h, moves, chain


def jump_peel_with_audit(mu, n_sites, weights, quads, levels, budgets,
                         corrupt_annulus=False):
    """Run Full-Suffix Jump-Peel and audit every skipped intermediate level j."""
    all_sites = list(range(n_sites))
    h0 = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h0, levels, mu, budgets)
    if not chain:
        return h0, [], []
    m = len(chain)
    s1, w1 = chain[0]
    s1_set = set(s1)
    d0 = [p for p in all_sites if p not in s1_set]
    h = [0] * n_sites
    h = greedy_merge(h, d0, mu - w1, weights, quads)
    budget = w1
    r = 0
    audits = []
    while r < m:
        sr, _wr = chain[r]
        if r == m - 1:
            h = greedy_merge(h, sr, budget, weights, quads)
            break
        h_cand = greedy_alloc(sr, budget, weights, quads, n_sites)
        violated_k = None
        for k in range(r + 1, m):
            sk, wk = chain[k]
            if block_sum(h_cand, sk) > wk:
                violated_k = k
                break
        if violated_k is None:
            for p in sr:
                h[p] = h_cand[p]
            break
        sk, wk = chain[violated_k]
        sk_set = set(sk)
        annulus = [p for p in sr if p not in sk_set]
        peel_load = budget - wk
        if corrupt_annulus:
            h_ann = [0] * n_sites
            h_ann[annulus[0]] = peel_load
            for p in annulus:
                h[p] = h_ann[p]
        else:
            h = greedy_merge(h, annulus, peel_load, weights, quads)
        delta_freed = block_sum(h_cand, sk) - wk
        for j in range(r + 1, violated_k):
            sj, wj = chain[j]
            sj_set = set(sj)
            mid_in = [p for p in sj if p not in sk_set]
            mid_out = [p for p in sr if p not in sj_set]
            d_in = block_sum(h, mid_in) - block_sum(h_cand, mid_in)
            d_out = block_sum(h, mid_out) - block_sum(h_cand, mid_out)
            h_sj_cand = block_sum(h_cand, sj)
            h_sj_jp = wk + block_sum(h, mid_in)
            audits.append({
                "r": r + 1,
                "j": j + 1,
                "k": violated_k + 1,
                "delta": delta_freed,
                "d_in": d_in,
                "d_out": d_out,
                "h_cand": h_sj_cand,
                "h_jp": h_sj_jp,
                "wj": wj,
            })
        budget = wk
        r = violated_k
    return h, audits, chain


def classify_regime(a):
    """Classify a single skipped-level audit into one of the three regimes."""
    if a["d_in"] == 0 and a["d_out"] == a["delta"] and a["delta"] > 0:
        return "PURE_OUT"
    if a["d_in"] > 0 and a["d_out"] > 0:
        return "INTERIOR"
    if (
        a["d_in"] == a["delta"]
        and a["d_out"] == 0
        and a["delta"] > 0
        and a["h_jp"] == a["h_cand"]
        and a["h_jp"] == a["wj"]
    ):
        return "PURE_IN_TIGHT"
    return "OTHER"


def enumerate_compositions(total, k):
    """Generate all non-negative integer k-tuples summing to total."""
    if k == 1:
        yield [total]
        return
    for x in range(total + 1):
        for rest in enumerate_compositions(total - x, k - 1):
            yield [x] + rest


def brute_force_opt_cost(mu, n_sites, weights, quads, levels, budgets):
    """Exhaustively compute global min cost, feasible count, and all argmin vectors."""
    best = None
    feasible = 0
    total_comps = 0
    opt_vecs = []
    for vec in enumerate_compositions(mu, n_sites):
        total_comps += 1
        if len(check_all_caps(vec, levels, mu, budgets)) == 0:
            feasible += 1
            c = total_cost(vec, weights, quads)
            if best is None or c < best:
                best = c
                opt_vecs = [tuple(vec)]
            elif c == best:
                opt_vecs.append(tuple(vec))
    return best, feasible, total_comps, opt_vecs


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
        {
            "name": "pure_out_tight_8_5",
            "expected_regimes": ["PURE_OUT"],
            "brute_force": True,
            "expected_opt_count": 1,
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 8, 2, 2], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [4, 2, 0],
        },
        {
            "name": "pure_out_slack_10_5",
            "expected_regimes": ["PURE_OUT"],
            "brute_force": True,
            "expected_opt_count": 2,
            "mu": 10, "n_sites": 5,
            "weights": [0, 0, 16, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "interior_split_8_5",
            "expected_regimes": ["INTERIOR"],
            "brute_force": True,
            "expected_opt_count": 1,
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 4, 2, 6], "quads": [2, 2, 1, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "pure_in_tight_8_5",
            "expected_regimes": ["PURE_IN_TIGHT"],
            "brute_force": True,
            "expected_opt_count": 2,
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 2, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "pure_out_l4_12_6",
            "expected_regimes": ["PURE_OUT"],
            "brute_force": True,
            "expected_opt_count": 1,
            "mu": 12, "n_sites": 6,
            "weights": [0, 0, 16, 16, 0, 8], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 4, 2, 0],
        },
        {
            "name": "mixed_double_skip_l4_12_6",
            "expected_regimes": ["PURE_IN_TIGHT", "INTERIOR"],
            "brute_force": True,
            "expected_opt_count": 3,
            "mu": 12, "n_sites": 6,
            "weights": [0, 0, 6, 4, 4, 4], "quads": [2, 2, 1, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        {
            "name": "pure_in_l4_12_6",
            "expected_regimes": ["PURE_IN_TIGHT"],
            "brute_force": True,
            "expected_opt_count": 9,
            "mu": 12, "n_sites": 6,
            "weights": [0, 0, 2, 4, 2, 4], "quads": [2, 2, 1, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
    ]


def main():
    allowed_flags = {"--negative"}
    for arg in sys.argv[1:]:
        if arg not in allowed_flags:
            sys.stderr.write("ERROR: unrecognized argument: " + arg + "\n")
            sys.exit(2)

    negative = "--negative" in sys.argv
    instances = build_instances()
    passed = 0
    failed = 0
    regimes_seen = set()
    bf_checked = 0
    total_audits = 0

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]
        exp_regs = inst["expected_regimes"]
        exp_opt_n = inst["expected_opt_count"]

        corrupt = negative and (name == "interior_split_8_5")
        h_bu, _bm, _ch = bottom_up_reference(mu, n_sites, w, q, levels, budgets)
        c_bu = total_cost(h_bu, w, q)

        h_jp, audits, chain = jump_peel_with_audit(
            mu, n_sites, w, q, levels, budgets, corrupt_annulus=corrupt
        )
        c_jp = total_cost(h_jp, w, q)
        viols = check_all_caps(h_jp, levels, mu, budgets)

        audit_ok = len(audits) > 0
        got_regs = []
        for a in audits:
            if not (
                a["d_in"] >= 0
                and a["d_out"] >= 0
                and (a["d_in"] + a["d_out"] == a["delta"])
                and (a["h_jp"] == a["h_cand"] - a["d_out"])
                and (a["h_jp"] <= a["h_cand"])
                and (a["h_jp"] <= a["wj"])
            ):
                audit_ok = False
            reg = classify_regime(a)
            got_regs.append(reg)
            if reg != "OTHER":
                regimes_seen.add(reg)
        matched_exp = (got_regs == exp_regs)
        total_audits += len(audits)

        bf_str = "bf=skip"
        bf_ok = True
        if inst["brute_force"]:
            c_opt, n_feas, n_tot, opt_vecs = brute_force_opt_cost(
                mu, n_sites, w, q, levels, budgets
            )
            bf_ok = (c_jp == c_opt) and (tuple(h_jp) in opt_vecs)
            if exp_opt_n is not None and len(opt_vecs) != exp_opt_n:
                bf_ok = False
            bf_checked += 1
            bf_str = (
                "bf=" + str(c_opt)
                + "(" + str(n_feas) + "/" + str(n_tot)
                + ",argmin=" + str(len(opt_vecs)) + ")"
            )

        ok = (
            sum(h_jp) == mu
            and len(viols) == 0
            and c_jp == c_bu
            and audit_ok
            and matched_exp
            and bf_ok
        )
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        a_str = ",".join(
            "j" + str(a["j"]) + ":" + classify_regime(a) +
            ":d=" + str(a["delta"]) +
            "(" + str(a["d_in"]) + "+" + str(a["d_out"]) + ")" +
            "[" + str(a["h_cand"]) + "->" + str(a["h_jp"]) + "<=" + str(a["wj"]) + "]"
            for a in audits
        ) if audits else "none"
        print(
            tag, name,
            "L=" + str(len(levels)),
            "m=" + str(len(chain)),
            "C_jp=" + str(c_jp),
            "C_bu=" + str(c_bu),
            bf_str,
            "vec=" + str(h_jp),
            "viols=" + str(len(viols)),
            "audits=" + a_str,
        )

    all_three = (
        failed == 0
        and "PURE_OUT" in regimes_seen
        and "INTERIOR" in regimes_seen
        and "PURE_IN_TIGHT" in regimes_seen
    )
    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "AUDITS=" + str(total_audits),
        "BF_CHECKED=" + str(bf_checked),
        "REGIMES_COMPLETE=" + str(all_three),
    )
    if failed > 0 or not all_three:
        sys.exit(1)


if __name__ == "__main__":
    main()
