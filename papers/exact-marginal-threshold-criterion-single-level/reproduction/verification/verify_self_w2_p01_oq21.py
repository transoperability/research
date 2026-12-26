r"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ21 (1.0.1).

Certifies Theorem 1 (Exact Marginal-Threshold Criterion & Outer-Drop Monotonicity),
Corollary 1 (Single-Level Collapse for Simultaneous Zero-Drop Tightness), and
Corollary 2 (Tie-Break-Invariant Strict Zero-Drop Criterion):

For every jump r -> k* = min V_r with freed load delta = H_{S_{k*}}(h_tilde) - W_{k*} > 0
and every skipped intermediate level r < j < k*, define:
  tau_in(j, delta) = delta-th smallest pair (Delta_p(h_tilde_p + t), p)
                     for p in M_in(j) = S_j \ S_{k*}, t >= 0 (lexicographic)
  tau_out(j, 1)    = min_{p in M_out(j) = S_r \ S_j} (Delta_p(h_tilde_p), p).

Then:
  1. Delta_out(j) == 0  <==>  tau_in(j, delta) < tau_out(j, 1)  (exact iff)
  2. 0 <= Delta_out(r+1) <= Delta_out(r+2) <= ... <= Delta_out(k*-1) <= delta
  3. (for all j, Delta_out(j) == 0)
       <==> Delta_out(k*-1) == 0
       <==> tau_in(k*-1, delta) < tau_out(k*-1, 1)
  4. Strict value gap:
       tau_in[0] < tau_out[0] => zero drop under every tie-breaker
       tau_in[0] > tau_out[0] => positive drop under every tie-breaker.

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


def kth_inner_marginal(h_cand, mid_in, k, weights, quads):
    """Return k-th smallest (delta, p) available on mid_in starting from h_cand."""
    if not mid_in or k <= 0:
        return None
    extra = {}
    for p in mid_in:
        extra[p] = 0
    last = None
    for _ in range(k):
        best_p = mid_in[0]
        best_d = delta_site(h_cand[best_p] + extra[best_p], weights[best_p], quads[best_p])
        for p in mid_in[1:]:
            d = delta_site(h_cand[p] + extra[p], weights[p], quads[p])
            if d < best_d or (d == best_d and p < best_p):
                best_d = d
                best_p = p
        last = (best_d, best_p)
        extra[best_p] += 1
    return last


def first_outer_marginal(h_cand, mid_out, weights, quads):
    """Return smallest (delta, p) available on mid_out starting from h_cand."""
    best_p = mid_out[0]
    best_d = delta_site(h_cand[best_p], weights[best_p], quads[best_p])
    for p in mid_out[1:]:
        d = delta_site(h_cand[p], weights[p], quads[p])
        if d < best_d or (d == best_d and p < best_p):
            best_d = d
            best_p = p
    return (best_d, best_p)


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
    if not chain:
        return h, []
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
    return h, chain


def jump_peel_criterion_audit(mu, n_sites, weights, quads, levels, budgets,
                              corrupt_tau=False):
    """Run Full-Suffix Jump-Peel and audit marginal-threshold criterion."""
    all_sites = list(range(n_sites))
    h0 = greedy_alloc(all_sites, mu, weights, quads, n_sites)
    chain = extract_chain(h0, levels, mu, budgets)
    if not chain:
        return h0, [], [], []
    m = len(chain)
    s1, w1 = chain[0]
    s1_set = set(s1)
    d0 = [p for p in all_sites if p not in s1_set]
    h = [0] * n_sites
    h = greedy_merge(h, d0, mu - w1, weights, quads)
    budget = w1
    r = 0
    jumps = []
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
        h = greedy_merge(h, annulus, peel_load, weights, quads)
        delta_freed = block_sum(h_cand, sk) - wk
        jump_audits = []
        for j in range(r + 1, violated_k):
            sj, wj = chain[j]
            sj_set = set(sj)
            mid_in = [p for p in sj if p not in sk_set]
            mid_out = [p for p in sr if p not in sj_set]
            d_in = block_sum(h, mid_in) - block_sum(h_cand, mid_in)
            d_out = block_sum(h, mid_out) - block_sum(h_cand, mid_out)
            tau_in = kth_inner_marginal(h_cand, mid_in, delta_freed, weights, quads)
            tau_out = first_outer_marginal(h_cand, mid_out, weights, quads)
            if corrupt_tau:
                tau_in_cmp = (tau_in[0] + 2, tau_in[1])
            else:
                tau_in_cmp = tau_in
            rec = {
                "r": r + 1,
                "j": j + 1,
                "k": violated_k + 1,
                "delta": delta_freed,
                "d_in": d_in,
                "d_out": d_out,
                "tau_in": tau_in,
                "tau_out": tau_out,
                "pred_zero_drop": (tau_in_cmp < tau_out),
                "actual_zero_drop": (d_out == 0),
                "strict_in_lt_out": (tau_in_cmp[0] < tau_out[0]),
                "strict_in_gt_out": (tau_in_cmp[0] > tau_out[0]),
                "h_cand": block_sum(h_cand, sj),
                "h_jp": wk + block_sum(h, mid_in),
                "wj": wj,
            }
            jump_audits.append(rec)
            audits.append(rec)
        if jump_audits:
            jumps.append(jump_audits)
        budget = wk
        r = violated_k
    return h, audits, jumps, chain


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
    levels5 = [
        [[0, 1, 2, 3, 4, 5], [6]],
        [[0, 1, 2, 3, 4], [5], [6]],
        [[0, 1, 2, 3], [4], [5], [6]],
        [[0, 1, 2], [3], [4], [5], [6]],
        [[0, 1], [2], [3], [4], [5], [6]],
    ]
    return [
        {
            "name": "simult_zero_drop_l4_10_6",
            "expect_all_zero": True,
            "mu": 10, "n_sites": 6,
            "weights": [0, 0, 4, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        {
            "name": "flip_w2_plus1_l4_10_6",
            "expect_all_zero": False,
            "mu": 10, "n_sites": 6,
            "weights": [0, 0, 5, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        {
            "name": "mixed_double_skip_l4_12_6",
            "expect_all_zero": False,
            "mu": 12, "n_sites": 6,
            "weights": [0, 0, 6, 4, 4, 4], "quads": [2, 2, 1, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        {
            "name": "pure_in_tight_l3_8_5",
            "expect_all_zero": True,
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 2, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "interior_split_l3_8_5",
            "expect_all_zero": False,
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 4, 2, 6], "quads": [2, 2, 1, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "pure_out_tight_l3_8_5",
            "expect_all_zero": False,
            "mu": 8, "n_sites": 5,
            "weights": [0, 0, 8, 2, 2], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [4, 2, 0],
        },
        {
            "name": "simult_zero_drop_l5_12_7",
            "expect_all_zero": True,
            "mu": 12, "n_sites": 7,
            "weights": [0, 0, 4, 4, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels5, "budgets": [10, 8, 6, 4, 0],
        },
        {
            "name": "flip_w2_plus1_l5_12_7",
            "expect_all_zero": False,
            "mu": 12, "n_sites": 7,
            "weights": [0, 0, 5, 4, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels5, "budgets": [10, 8, 6, 4, 0],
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
    total_audits = 0
    total_jumps = 0

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]
        exp_all_zero = inst["expect_all_zero"]

        corrupt = negative and (name == "simult_zero_drop_l4_10_6")
        h_bu, _ch = bottom_up_reference(mu, n_sites, w, q, levels, budgets)
        c_bu = total_cost(h_bu, w, q)

        h_jp, audits, jumps, chain = jump_peel_criterion_audit(
            mu, n_sites, w, q, levels, budgets, corrupt_tau=corrupt
        )
        c_jp = total_cost(h_jp, w, q)
        viols = check_all_caps(h_jp, levels, mu, budgets)

        iff_ok = len(audits) > 0
        strict_ok = True
        for a in audits:
            if a["pred_zero_drop"] != a["actual_zero_drop"]:
                iff_ok = False
            if a["d_in"] < 0 or a["d_out"] < 0 or (a["d_in"] + a["d_out"] != a["delta"]):
                iff_ok = False
            if a["strict_in_lt_out"] and not a["actual_zero_drop"]:
                strict_ok = False
            if a["strict_in_gt_out"] and a["actual_zero_drop"]:
                strict_ok = False

        mono_ok = True
        collapse_ok = True
        all_zero_actual = True
        for ja in jumps:
            for idx in range(len(ja) - 1):
                if ja[idx]["d_out"] > ja[idx + 1]["d_out"]:
                    mono_ok = False
            all_z = all(a["actual_zero_drop"] for a in ja)
            deep_z = ja[-1]["actual_zero_drop"]
            deep_pred = ja[-1]["pred_zero_drop"]
            if not (all_z == deep_z and deep_z == deep_pred):
                collapse_ok = False
            if not all_z:
                all_zero_actual = False

        exp_ok = (all_zero_actual == exp_all_zero)
        ok = (
            sum(h_jp) == mu
            and len(viols) == 0
            and c_jp == c_bu
            and iff_ok
            and strict_ok
            and mono_ok
            and collapse_ok
            and exp_ok
        )
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        total_audits += len(audits)
        total_jumps += len(jumps)
        a_str = ",".join(
            "j" + str(a["j"]) + ":d=" + str(a["delta"]) +
            "(" + str(a["d_in"]) + "+" + str(a["d_out"]) + ")" +
            "tau" + str(a["tau_in"]) + ("<" if a["pred_zero_drop"] else ">=") +
            str(a["tau_out"])
            for a in audits
        )
        print(
            tag, name,
            "L=" + str(len(levels)),
            "m=" + str(len(chain)),
            "C=" + str(c_jp),
            "allZ=" + str(all_zero_actual),
            "iff=" + str(iff_ok),
            "strict=" + str(strict_ok),
            "mono=" + str(mono_ok),
            "col=" + str(collapse_ok),
            "audits=" + a_str,
        )

    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "JUMPS=" + str(total_jumps),
        "AUDITS=" + str(total_audits),
    )
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
