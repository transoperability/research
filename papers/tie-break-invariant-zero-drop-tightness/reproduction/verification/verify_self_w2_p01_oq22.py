r"""Exact pure-integer dual-mode verifier for SELF-W2-P01-OQ22 (1.0.1).

Certifies Theorem 1 (Tie-Break-Invariant Zero-Drop Criterion), Corollary 1
(Universal Single-Level Collapse), and Corollary 2 (Exact 1/(1+o) Surviving
Fraction for delta=1 singleton inner-ring FRAGILE ties) for Full-Suffix
Jump-Peel:

At jump r -> k* (k* >= r+2) with freed load delta > 0 and baseline h_tilde
on S_r, define the value-only (index-free) thresholds for each skipped level
r < j < k* with non-empty M_in(j) and M_out(j):
  nu_in(j, delta) = delta-th smallest value Delta_p(h_tilde_p + t) for p in M_in(j), t >= 0
  nu_out(j, 1)    = min_{p in M_out(j)} Delta_p(h_tilde_p).

Over ALL site-index tie-breaking permutations pi of the annulus A = S_r \ S_{k*}
(enumerated exhaustively via recursive permutations):
  1. (for all pi, Delta_out^pi(j) == 0)  <==>  nu_in(j, delta) < nu_out(j, 1)
  2. (for all pi, for all j, Delta_out^pi(j) == 0)
       <==> nu_in(k*-1, delta) < nu_out(k*-1, 1)
  3. For delta = 1 and singleton M_in(k*-1) = {p_in} with
     nu_in(k*-1, 1) = nu_out(k*-1, 1) = v, if o outer sites in M_out(k*-1)
     attain v, then n_good * (1 + o) == |A|! (surviving fraction = 1/(1+o)).
  4. Expanded suite covers L in {3, 4, 5}, partial-tie FRAGILE (o=1, |A|=3,
     surviving fraction 3/6 = 1/2), delta=2, and multi-site M_in / M_out rings.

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


def kth_inner_val(h_cand, mid_in, k, weights, quads):
    """Return k-th smallest marginal VALUE on mid_in starting from h_cand."""
    extra = {}
    for p in mid_in:
        extra[p] = 0
    last_d = None
    for _ in range(k):
        best_p = mid_in[0]
        best_d = delta_site(h_cand[best_p] + extra[best_p], weights[best_p], quads[best_p])
        for p in mid_in[1:]:
            d = delta_site(h_cand[p] + extra[p], weights[p], quads[p])
            if d < best_d:
                best_d = d
                best_p = p
        last_d = best_d
        extra[best_p] += 1
    return last_d


def first_outer_val(h_cand, mid_out, weights, quads):
    """Return smallest marginal VALUE on mid_out starting from h_cand."""
    best_d = delta_site(h_cand[mid_out[0]], weights[mid_out[0]], quads[mid_out[0]])
    for p in mid_out[1:]:
        d = delta_site(h_cand[p], weights[p], quads[p])
        if d < best_d:
            best_d = d
    return best_d


def count_outer_ties(h_cand, mid_out, val, weights, quads):
    """Count outer sites in mid_out whose next marginal equals val."""
    c = 0
    for p in mid_out:
        if delta_site(h_cand[p], weights[p], quads[p]) == val:
            c += 1
    return c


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
    levels5 = [
        [[0, 1, 2, 3, 4, 5], [6]],
        [[0, 1, 2, 3, 4], [5], [6]],
        [[0, 1, 2, 3], [4], [5], [6]],
        [[0, 1, 2], [3], [4], [5], [6]],
        [[0, 1], [2], [3], [4], [5], [6]],
    ]
    levels4_multi = [
        [[0, 1, 2, 3, 4, 5], [6]],
        [[0, 1, 2, 3, 4], [5], [6]],
        [[0, 1, 2, 3], [4], [5], [6]],
        [[0, 1], [2], [3], [4], [5], [6]],
    ]
    return [
        # L=3 trichotomy (w2 = 2, 2, 3 with uniform q=2, mu=8)
        {
            "name": "robust_l3_w3_3", "expect_class": "ROBUST",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 2, 3, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "fragile_l3_w2_2", "expect_class": "FRAGILE",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 2, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        {
            "name": "fails_l3_w2_3", "expect_class": "FAILS",
            "mu": 8, "n_sites": 5, "weights": [0, 0, 3, 2, 6], "quads": [2, 2, 2, 2, 2],
            "levels": levels3, "budgets": [6, 4, 0],
        },
        # L=4 trichotomy (w2 = 3, 4, 5 with uniform q=2, mu=10)
        {
            "name": "robust_l4_w2_3", "expect_class": "ROBUST",
            "mu": 10, "n_sites": 6, "weights": [0, 0, 3, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        {
            "name": "fragile_l4_w2_4", "expect_class": "FRAGILE",
            "mu": 10, "n_sites": 6, "weights": [0, 0, 4, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        {
            "name": "fails_l4_w2_5", "expect_class": "FAILS",
            "mu": 10, "n_sites": 6, "weights": [0, 0, 5, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        # L=5 trichotomy (uniform q=2, mu=12)
        {
            "name": "robust_l5_wout_5", "expect_class": "ROBUST",
            "mu": 12, "n_sites": 7, "weights": [0, 0, 4, 5, 5, 5, 6], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels5, "budgets": [10, 8, 6, 4, 0],
        },
        {
            "name": "fragile_l5_w2_4", "expect_class": "FRAGILE",
            "mu": 12, "n_sites": 7, "weights": [0, 0, 4, 4, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels5, "budgets": [10, 8, 6, 4, 0],
        },
        {
            "name": "fails_l5_w2_5", "expect_class": "FAILS",
            "mu": 12, "n_sites": 7, "weights": [0, 0, 5, 4, 4, 4, 6], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels5, "budgets": [10, 8, 6, 4, 0],
        },
        # Expanded suite (v1.0.1):
        # 1) Partial-tie FRAGILE (delta=1, |A|=3, singleton inner, o=1 -> frac=1/2 != 1/3)
        {
            "name": "ptie_l4_o1", "expect_class": "FRAGILE",
            "mu": 10, "n_sites": 6, "weights": [0, 0, 2, 2, 3, 8], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [8, 6, 4, 0],
        },
        # 2) Multi-hit delta=2 instance
        {
            "name": "fails_d2_l4", "expect_class": "FAILS",
            "mu": 12, "n_sites": 6, "weights": [0, 0, 4, 4, 5, 8], "quads": [2, 2, 2, 2, 2, 2],
            "levels": levels4, "budgets": [10, 8, 6, 0],
        },
        # 3) Multi-site inner & outer rings (|M_in|=2, |M_out|=2, |A|=4)
        {
            "name": "multi_ring_l4_d1", "expect_class": None,
            "mu": 14, "n_sites": 7, "weights": [0, 0, 3, 4, 5, 5, 8], "quads": [2, 2, 2, 2, 2, 2, 2],
            "levels": levels4_multi, "budgets": [12, 10, 8, 0],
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
    total_perms_checked = 0
    frac_checked = 0
    classes_seen = set()

    for inst in instances:
        name = inst["name"]
        mu = inst["mu"]
        n_sites = inst["n_sites"]
        w = inst["weights"]
        q = inst["quads"]
        levels = inst["levels"]
        budgets = inst["budgets"]
        exp_cls = inst["expect_class"]

        all_sites = list(range(n_sites))
        h0 = greedy_alloc(all_sites, mu, w, q, n_sites)
        chain = extract_chain(h0, levels, mu, budgets)
        s1, w1 = chain[0]
        h_cand = greedy_alloc(s1, w1, w, q, n_sites)

        # Find first jump from r=0
        violated_k = None
        for k in range(1, len(chain)):
            sk, wk = chain[k]
            if block_sum(h_cand, sk) > wk:
                violated_k = k
                break
        if violated_k is None or violated_k <= 1:
            failed += 1
            print("FAIL", name, "no_skip_jump")
            continue

        sk, wk = chain[violated_k]
        sk_set = set(sk)
        annulus = [p for p in s1 if p not in sk_set]
        delta = block_sum(h_cand, sk) - wk

        # Exhaustively test all |A|! permutations of the annulus
        perms = list(all_permutations(annulus))
        total_perms_checked += len(perms)

        level_ok = True
        all_pi_all_j_zero = True
        some_pi_all_j_zero = False
        per_pi_all_j = []
        for perm in perms:
            rmap = {}
            for idx in range(len(perm)):
                rmap[perm[idx]] = idx
            hp = peel_from_baseline(h_cand, annulus, delta, w, q, rmap)
            this_pi_all_j = True
            for j in range(1, violated_k):
                sj, _wj = chain[j]
                sj_set = set(sj)
                mid_out = [p for p in s1 if p not in sj_set]
                d_out = block_sum(hp, mid_out) - block_sum(h_cand, mid_out)
                if d_out != 0:
                    this_pi_all_j = False
            per_pi_all_j.append(this_pi_all_j)
            if this_pi_all_j:
                some_pi_all_j_zero = True
            else:
                all_pi_all_j_zero = False

        # Per-level iff check against value-only thresholds
        deep_nu_in = None
        deep_nu_out = None
        deep_mid_in = None
        deep_mid_out = None
        for j in range(1, violated_k):
            sj, _wj = chain[j]
            sj_set = set(sj)
            mid_in = [p for p in sj if p not in sk_set]
            mid_out = [p for p in s1 if p not in sj_set]
            if not mid_in or not mid_out:
                level_ok = False
                continue
            nu_in = kth_inner_val(h_cand, mid_in, delta, w, q)
            nu_out = first_outer_val(h_cand, mid_out, w, q)
            if negative and name == "fragile_l4_w2_4" and j == violated_k - 1:
                # Negative control: falsely treat <= as strict <
                pred_robust = (nu_in <= nu_out)
            else:
                pred_robust = (nu_in < nu_out)
            actual_robust = True
            for perm in perms:
                rmap = {}
                for idx in range(len(perm)):
                    rmap[perm[idx]] = idx
                hp = peel_from_baseline(h_cand, annulus, delta, w, q, rmap)
                if block_sum(hp, mid_out) - block_sum(h_cand, mid_out) != 0:
                    actual_robust = False
                    break
            if pred_robust != actual_robust:
                level_ok = False
            if j == violated_k - 1:
                deep_nu_in = nu_in
                deep_nu_out = nu_out
                deep_mid_in = mid_in
                deep_mid_out = mid_out

        # Universal collapse check
        if negative and name == "fragile_l4_w2_4":
            pred_all = (deep_nu_in <= deep_nu_out)
        else:
            pred_all = (deep_nu_in < deep_nu_out)
        collapse_ok = (pred_all == all_pi_all_j_zero)

        if all_pi_all_j_zero:
            cls = "ROBUST"
        elif some_pi_all_j_zero:
            cls = "FRAGILE"
        else:
            cls = "FAILS"
        classes_seen.add(cls)

        n_good = sum(1 for x in per_pi_all_j if x)
        frac_ok = True
        o_ties = None
        if cls == "FRAGILE" and delta == 1 and len(deep_mid_in) == 1:
            o_ties = count_outer_ties(h_cand, deep_mid_out, deep_nu_in, w, q)
            frac_ok = (n_good * (1 + o_ties) == len(perms))
            frac_checked += 1

        cls_ok = True if exp_cls is None else (cls == exp_cls)
        ok = level_ok and collapse_ok and cls_ok and frac_ok
        if ok:
            passed += 1
            tag = "PASS"
        else:
            failed += 1
            tag = "FAIL"

        o_str = "-" if o_ties is None else str(o_ties)
        print(
            tag, name,
            "L=" + str(len(levels)),
            "d=" + str(delta),
            "mi=" + str(len(deep_mid_in)),
            "mo=" + str(len(deep_mid_out)),
            "o=" + o_str,
            "nu=" + str(deep_nu_in) + "vs" + str(deep_nu_out),
            "good_pi=" + str(n_good) + "/" + str(len(perms)),
            "cls=" + cls,
            "iff=" + str(level_ok),
            "col=" + str(collapse_ok),
            "frac=" + str(frac_ok),
        )

    trichotomy_ok = (
        failed == 0
        and "ROBUST" in classes_seen
        and "FRAGILE" in classes_seen
        and "FAILS" in classes_seen
    )
    print(
        "SUMMARY PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "INSTANCES=" + str(len(instances)),
        "TOTAL_PERMS=" + str(total_perms_checked),
        "FRAC_CHECKED=" + str(frac_checked),
        "TRICHOTOMY_COMPLETE=" + str(trichotomy_ok),
    )
    if failed > 0 or not trichotomy_ok:
        sys.exit(1)


if __name__ == "__main__":
    main()
