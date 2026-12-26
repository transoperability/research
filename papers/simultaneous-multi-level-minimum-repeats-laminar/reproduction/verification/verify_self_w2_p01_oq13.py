import sys


def count_level_repeats(seq, level_maps):
    num_levels = len(level_maps)
    reps = [0] * num_levels
    for i in range(1, len(seq)):
        a = seq[i - 1]
        b = seq[i]
        for lv in range(num_levels):
            if level_maps[lv][a] == level_maps[lv][b]:
                reps[lv] += 1
    return tuple(reps)


def verify_multiset(seq, h):
    counts = [0] * len(h)
    for x in seq:
        if x < 0 or x >= len(h):
            return False
        counts[x] += 1
    return tuple(counts) == tuple(h)


def verify_refinement(level_maps):
    # Ensure level_maps[0] refines level_maps[1] refines ... level_maps[L-1]
    n = len(level_maps[0])
    for lv in range(len(level_maps) - 1):
        parent_of = {}
        fine = level_maps[lv]
        coarse = level_maps[lv + 1]
        for p in range(n):
            b = fine[p]
            c = coarse[p]
            if b in parent_of:
                if parent_of[b] != c:
                    return False
            else:
                parent_of[b] = c
    return True


def block_totals(h, block_map):
    totals = {}
    for p, cnt in enumerate(h):
        if cnt > 0:
            b = block_map[p]
            totals[b] = totals.get(b, 0) + cnt
    return totals


def formula_all_min(h, level_maps):
    mu = sum(h)
    bounds = []
    hmaxs = []
    for lv in range(len(level_maps)):
        totals = block_totals(h, level_maps[lv])
        hmax = max(totals.values()) if totals else 0
        val = 2 * hmax - mu - 1
        bounds.append(val if val > 0 else 0)
        hmaxs.append(hmax)
    return tuple(bounds), tuple(hmaxs)


def top_down_order(rem, level_maps):
    num_levels = len(level_maps)
    active = [p for p in range(len(rem)) if rem[p] > 0]

    def rec(items, lv):
        if lv < 0:
            items.sort(key=lambda p: (-rem[p], p))
            return items
        groups = {}
        for p in items:
            b = level_maps[lv][p]
            groups.setdefault(b, []).append(p)
        keys = sorted(groups.keys(), key=lambda b: (-sum(rem[p] for p in groups[b]), b))
        out = []
        for b in keys:
            out.extend(rec(groups[b], lv - 1))
        return out

    return rec(active, num_levels - 1)


def even_odd_fill_hier(rem, level_maps):
    ordered_ps = top_down_order(rem, level_maps)
    flat = []
    for p in ordered_ps:
        for _ in range(rem[p]):
            flat.append(p)
    mu = len(flat)
    seq = [0] * mu
    pos = 0
    for item in flat:
        if pos >= mu:
            pos = 1
        seq[pos] = item
        pos += 2
    return seq


def top_down_pick_one(rem, subset, level_maps, max_lv):
    items = [p for p in subset if rem[p] > 0]
    for lv in range(max_lv, -1, -1):
        groups = {}
        for p in items:
            b = level_maps[lv][p]
            groups.setdefault(b, []).append(p)
        best_b = max(groups.keys(), key=lambda b: (sum(rem[p] for p in groups[b]), -b))
        items = groups[best_b]
    return min(items, key=lambda p: (-rem[p], p))


def solve_hier(rem, level_maps, top_lv):
    """Recursive top-down algorithm for Theorem 1 (L-level simultaneous optimality)."""
    mu = sum(rem)
    if mu == 0:
        return []
    if top_lv == 0:
        totals = block_totals(rem, level_maps[0])
        hmax = max(totals.values())
        if 2 * hmax <= mu + 1:
            return even_odd_fill_hier(rem, level_maps[:1])
        b_star = max(totals.keys(), key=lambda b: (totals[b], -b))
        star_ps = [p for p in range(len(rem)) if level_maps[0][p] == b_star and rem[p] > 0]
        other_ps = [p for p in range(len(rem)) if level_maps[0][p] != b_star and rem[p] > 0]
        star_stream = []
        for p in sorted(star_ps, key=lambda x: (-rem[x], x)):
            for _ in range(rem[p]):
                star_stream.append(p)
        other_stream = []
        for p in sorted(other_ps, key=lambda x: (-rem[x], x)):
            for _ in range(rem[p]):
                other_stream.append(p)
        seq = []
        for j in range(len(other_stream)):
            seq.append(star_stream[j])
            seq.append(other_stream[j])
        seq.extend(star_stream[len(other_stream):])
        return seq

    totals = block_totals(rem, level_maps[top_lv])
    hmax = max(totals.values())
    if 2 * hmax <= mu + 1:
        return even_odd_fill_hier(rem, level_maps[:top_lv + 1])

    m_star = max(totals.keys(), key=lambda b: (totals[b], -b))
    star_ps = [p for p in range(len(rem)) if level_maps[top_lv][p] == m_star and rem[p] > 0]
    other_stream = []
    for p in range(len(rem)):
        if level_maps[top_lv][p] != m_star and rem[p] > 0:
            for _ in range(rem[p]):
                other_stream.append(p)
    rem_local = list(rem)
    prefix = []
    for y in other_stream:
        pick = top_down_pick_one(rem_local, star_ps, level_maps, top_lv - 1)
        prefix.append(pick)
        rem_local[pick] -= 1
        prefix.append(y)
        rem_local[y] -= 1

    tail = solve_hier(rem_local, level_maps, top_lv - 1)
    return prefix + tail


def hier_optimal_witness(h, level_maps):
    return solve_hier(list(h), level_maps, len(level_maps) - 1)


def naive_flat_round_robin(h, level_maps):
    """Negative-control scheduler: ignores inner hierarchy when picking from M*."""
    mu = sum(h)
    top_lv = len(level_maps) - 1
    totals = block_totals(h, level_maps[top_lv])
    hmax = max(totals.values())
    if 2 * hmax <= mu + 1:
        return even_odd_fill_hier(list(h), level_maps)
    m_star = max(totals.keys(), key=lambda b: (totals[b], -b))
    star_ps = [p for p in range(len(h)) if level_maps[top_lv][p] == m_star and h[p] > 0]
    other_stream = []
    for p in range(len(h)):
        if level_maps[top_lv][p] != m_star and h[p] > 0:
            for _ in range(h[p]):
                other_stream.append(p)
    rem_local = list(h)
    prefix = []
    rr = 0
    for y in other_stream:
        while rem_local[star_ps[rr % len(star_ps)]] == 0:
            rr += 1
        pick = star_ps[rr % len(star_ps)]
        rr += 1
        prefix.append(pick)
        rem_local[pick] -= 1
        prefix.append(y)
        rem_local[y] -= 1
    tail = []
    while sum(rem_local) > 0:
        for p in star_ps:
            if rem_local[p] > 0:
                tail.append(p)
                rem_local[p] -= 1
    return prefix + tail


def dp_lex_opt(h, level_maps):
    """Exact DP minimizing (R_L, R_{L-1}, ..., R_1) lexicographically."""
    num_levels = len(level_maps)
    n = len(h)
    memo = {}

    def solve(rem, last):
        if sum(rem) == 0:
            return tuple([0] * num_levels)
        key = (rem, last)
        if key in memo:
            return memo[key]
        best = None
        for p in range(n):
            if rem[p] > 0:
                nrem = list(rem)
                nrem[p] -= 1
                sub = solve(tuple(nrem), p)
                if last == -1:
                    cand = sub
                else:
                    inc = []
                    for lv in range(num_levels - 1, -1, -1):
                        val = sub[num_levels - 1 - lv]
                        if level_maps[lv][p] == level_maps[lv][last]:
                            val += 1
                        inc.append(val)
                    cand = tuple(inc)
                if best is None or cand < best:
                    best = cand
        memo[key] = best
        return best

    opt_rev = solve(tuple(h), -1)
    return tuple(reversed(opt_rev))


def main():
    neg_mode = "--negative" in sys.argv[1:]

    # Each case: (name, h, level_maps [L0=plaq, L1=axis, L2=module, ...], use_dp)
    cases = [
        # L=3: plaq -> axis -> module (all strict refinement chains)
        ("dp_zero_balanced_3lvl", (1, 1, 1, 1, 1, 1),
         [(0, 1, 2, 3, 4, 5), (0, 0, 1, 1, 2, 2), (0, 0, 0, 0, 1, 1)], True),
        ("dp_mod_forced_axis_zero_3lvl", (2, 2, 3, 1),
         [(0, 1, 2, 3), (0, 0, 1, 2), (0, 0, 0, 1)], True),
        ("dp_mod_axis_forced_plaq_zero_3lvl", (2, 2, 1, 1, 1),
         [(0, 1, 2, 3, 4), (0, 0, 1, 2, 3), (0, 0, 0, 0, 1)], True),
        ("dp_all_three_forced_3lvl", (5, 1, 1, 1),
         [(0, 1, 2, 3), (0, 0, 1, 2), (0, 0, 0, 1)], True),
        ("dp_nested_trap_3lvl", (2, 2, 3, 2, 1),
         [(0, 1, 2, 3, 4), (0, 0, 1, 2, 3), (0, 0, 0, 0, 1)], True),
        ("dp_tied_inner_blocks_3lvl", (2, 2, 2, 2, 1),
         [(0, 1, 2, 3, 4), (0, 0, 1, 1, 2), (0, 0, 0, 0, 1)], True),
        ("dp_skew_mod_no_sep_3lvl", (3, 2, 1),
         [(0, 1, 2), (0, 0, 1), (0, 0, 0)], True),
        ("dp_forced_2levels_tied_3lvl", (3, 3, 1, 1, 1),
         [(0, 1, 2, 3, 4), (0, 0, 1, 2, 3), (0, 0, 0, 0, 1)], True),
        ("dp_asymmetric_3lvl_a", (4, 1, 2, 1, 1),
         [(0, 1, 2, 3, 4), (0, 0, 1, 2, 3), (0, 0, 0, 0, 1)], True),
        ("dp_asymmetric_3lvl_b", (3, 1, 3, 1, 2),
         [(0, 1, 2, 3, 4), (0, 0, 1, 2, 3), (0, 0, 0, 0, 1)], True),
        # L=4: plaq -> axis -> module -> rack (valid refinement chains)
        ("dp_four_level_zero_mod", (2, 2, 2, 2, 1),
         [(0, 1, 2, 3, 4), (0, 0, 1, 1, 2), (0, 0, 1, 1, 2), (0, 0, 0, 0, 1)], True),
        ("dp_four_level_nested_forced", (3, 2, 1, 1, 1, 1),
         [(0, 1, 2, 3, 4, 5), (0, 0, 1, 2, 3, 4), (0, 0, 0, 1, 2, 3), (0, 0, 0, 0, 0, 1)], True),
        ("dp_four_level_strict_chain", (2, 2, 1, 1, 1, 1),
         [(0, 1, 2, 3, 4, 5), (0, 0, 1, 2, 3, 4), (0, 0, 0, 1, 2, 3), (0, 0, 0, 0, 1, 2)], True),
        # OQ10 Table 1 forced-repeat optima lifted to valid 3-level hierarchy
        ("oq10_hetero_a_5_4_3lvl", (3, 2, 0, 0),
         [(0, 1, 2, 3), (0, 0, 1, 1), (0, 0, 1, 1)], False),
        ("oq10_skew_7_4_3lvl", (6, 1, 0, 0),
         [(0, 1, 2, 3), (0, 0, 1, 1), (0, 0, 1, 1)], False),
        ("oq10_steep_6_4_3lvl", (3, 2, 1, 0),
         [(0, 1, 2, 3), (0, 0, 1, 2), (0, 0, 0, 1)], False),
    ]

    passed = 0
    failed = 0
    for name, h, lmaps, use_dp in cases:
        ref_ok = verify_refinement(lmaps)
        bounds, hmaxs = formula_all_min(h, lmaps)
        if neg_mode and name in ("dp_mod_forced_axis_zero_3lvl", "dp_all_three_forced_3lvl"):
            seq = naive_flat_round_robin(h, lmaps)
        else:
            seq = hier_optimal_witness(h, lmaps)
        ms_ok = verify_multiset(seq, h)
        reps = count_level_repeats(seq, lmaps)
        dp_ok = True
        if use_dp:
            dp_opt = dp_lex_opt(h, lmaps)
            dp_ok = (dp_opt == bounds)
        ok = ref_ok and ms_ok and (reps == bounds) and dp_ok
        status = "PASS" if ok else "FAIL"
        if ok:
            passed += 1
        else:
            failed += 1
        sys.stdout.write(
            f"{status} {name} mu={sum(h)} L={len(lmaps)} Hmax={hmaxs} "
            f"bounds={bounds} reps={reps} dp_ok={dp_ok} seq={seq}\n"
        )

    sys.stdout.write(f"SUMMARY PASSED={passed} FAILED={failed}\n")
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
