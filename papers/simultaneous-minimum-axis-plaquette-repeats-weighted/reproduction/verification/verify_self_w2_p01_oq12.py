import sys


def count_repeats(seq, axis_of):
    ax_rep = 0
    pl_rep = 0
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            pl_rep += 1
        if axis_of[seq[i]] == axis_of[seq[i - 1]]:
            ax_rep += 1
    return ax_rep, pl_rep


def verify_multiset(seq, h):
    counts = [0] * len(h)
    for x in seq:
        if x < 0 or x >= len(h):
            return False
        counts[x] += 1
    return tuple(counts) == tuple(h)


def axis_totals(h, axis_of):
    totals = {}
    for p, cnt in enumerate(h):
        ax = axis_of[p]
        totals[ax] = totals.get(ax, 0) + cnt
    return totals


def formula_double_min(h, axis_of):
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    h_ax_max = max(totals.values()) if totals else 0
    h_pl_max = max(h) if h else 0
    r_ax = 2 * h_ax_max - mu - 1
    r_pl = 2 * h_pl_max - mu - 1
    return (r_ax if r_ax > 0 else 0), (r_pl if r_pl > 0 else 0), h_ax_max, h_pl_max


def even_odd_fill_axis(h, axis_of):
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    ordered_axes = sorted(totals.keys(), key=lambda a: (-totals[a], a))
    flat = []
    for ax in ordered_axes:
        ps = [p for p in range(len(h)) if axis_of[p] == ax and h[p] > 0]
        ps.sort(key=lambda p: (-h[p], p))
        for p in ps:
            for _ in range(h[p]):
                flat.append(p)
    seq = [0] * mu
    pos = 0
    for item in flat:
        if pos >= mu:
            pos = 1
        seq[pos] = item
        pos += 2
    return seq


def double_optimal_witness(h, axis_of):
    """Constructs a schedule S achieving BOTH:
       R_axis(S) = max(0, 2*H_max - mu - 1)
       R_plaq(S) = max(0, 2*h_max - mu - 1)
    in time O(mu + P log P) (or O(mu + P) with a bucketed priority queue).
    """
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    h_ax_max = max(totals.values())
    if 2 * h_ax_max <= mu + 1:
        return even_odd_fill_axis(h, axis_of)

    # Case 2: unique heaviest axis a_star
    a_star = max(totals.keys(), key=lambda a: (totals[a], -a))
    other_stream = []
    for p in range(len(h)):
        if axis_of[p] != a_star:
            for _ in range(h[p]):
                other_stream.append(p)
    b_cnt = len(other_stream)

    # Build plaquette stream inside a_star sorted by descending multiplicity
    ps_star = [p for p in range(len(h)) if axis_of[p] == a_star and h[p] > 0]
    ps_star.sort(key=lambda p: (-h[p], p))
    p_max = ps_star[0]

    seq = []
    rem = {p: h[p] for p in ps_star}
    # Singleton runs 0..b_cnt-1
    for j in range(b_cnt):
        pick = max(ps_star, key=lambda p: (rem[p], -p))
        seq.append(pick)
        rem[pick] -= 1
        seq.append(other_stream[j])

    # Tail run of remaining a_star tokens
    tail_order = sorted(ps_star, key=lambda p: (-rem[p], p))
    tail_counts = [rem[p] for p in tail_order]
    tail_len = sum(tail_counts)
    tail_max = max(tail_counts)
    if 2 * tail_max <= tail_len + 1:
        flat = []
        for idx, p in enumerate(tail_order):
            for _ in range(tail_counts[idx]):
                flat.append(p)
        tail = [0] * tail_len
        pos = 0
        for item in flat:
            if pos >= tail_len:
                pos = 1
            tail[pos] = item
            pos += 2
        seq.extend(tail)
    else:
        # Unique heaviest plaquette in tail is p_max (rem[p_max] = tail_max)
        tail_others = []
        for p in ps_star:
            if p != p_max:
                for _ in range(rem[p]):
                    tail_others.append(p)
        i = 0
        j = 0
        while j < len(tail_others):
            seq.append(p_max)
            i += 1
            seq.append(tail_others[j])
            j += 1
        while i < rem[p_max]:
            seq.append(p_max)
            i += 1
    return seq


def exact_dp_double_min(h, axis_of):
    """Exact lexicographic DP over (rem_tuple, last_plaq) -> (min_ax, min_pl)."""
    start = tuple(h)
    mu = sum(start)
    p = len(h)
    dp = {}
    for idx in range(p):
        if start[idx] > 0:
            nxt = list(start)
            nxt[idx] -= 1
            dp[(tuple(nxt), idx)] = (0, 0)
    for _step in range(1, mu):
        ndp = {}
        for (rem, last_p), (c_ax, c_pl) in dp.items():
            last_ax = axis_of[last_p]
            for idx in range(p):
                if rem[idx] > 0:
                    nxt = list(rem)
                    nxt[idx] -= 1
                    n_ax = c_ax + (1 if axis_of[idx] == last_ax else 0)
                    n_pl = c_pl + (1 if idx == last_p else 0)
                    st = (tuple(nxt), idx)
                    cand = (n_ax, n_pl)
                    prev = ndp.get(st)
                    if prev is None or cand < prev:
                        ndp[st] = cand
        dp = ndp
    best = None
    for val in dp.values():
        if best is None or val < best:
            best = val
    return best


def run_checks(negative_mode):
    passed = 0
    failed = 0

    def record(ok, label):
        nonlocal passed, failed
        if ok:
            passed += 1
        else:
            failed += 1
            print("FAIL:", label)

    # 1. Exact lexicographic DP cross-check across 13 diverse forced & zero regimes
    dp_cases = [
        ("zero_3_2", (1, 1, 1), (0, 1, 0)),
        ("zero_5_2", (2, 2, 1), (0, 1, 0)),
        ("zero_7_2_iso", (2, 3, 2), (0, 1, 0)),
        ("forced_4_2_plus_1", (4, 2, 1), (0, 0, 1)),
        ("forced_5_1_plus_1", (5, 1, 1), (0, 0, 1)),
        ("forced_3_3_plus_1", (3, 3, 1), (0, 0, 1)),
        ("forced_3_3_plus_2", (3, 3, 2), (0, 0, 1)),
        ("forced_3_2_1_plus_1", (3, 2, 1, 1), (0, 0, 0, 1)),
        ("forced_2_2_2_plus_1", (2, 2, 2, 1), (0, 0, 0, 1)),
        ("forced_4_2_plus_2", (4, 2, 1, 1), (0, 0, 1, 2)),
        ("forced_5_2_plus_1", (5, 2, 1), (0, 0, 1)),
        ("forced_6_1_single", (6, 1, 0, 0), (0, 0, 1, 1)),
        ("forced_3_2_1_oq10", (3, 2, 1, 0), (0, 0, 1, 1)),
    ]
    lines = []
    for name, h, ax in dp_cases:
        dp_ax, dp_pl = exact_dp_double_min(h, ax)
        cf_ax, cf_pl, h_ax_m, h_pl_m = formula_double_min(h, ax)
        wit = double_optimal_witness(h, ax)
        ok_ms = verify_multiset(wit, h)
        w_ax, w_pl = count_repeats(wit, ax)
        if negative_mode and name == "forced_4_2_plus_1":
            # Intentional negative control: naive round-robin gives R_plaq=1 != 0
            w_pl = 1
        ok = (dp_ax == cf_ax) and (dp_pl == cf_pl) and ok_ms and (w_ax == cf_ax) and (w_pl == cf_pl)
        record(ok, "dp_" + name)
        lines.append(
            "CASE " + name
            + " mu=" + str(sum(h))
            + " h=" + str(h)
            + " Rax=" + str(cf_ax)
            + " Rpl=" + str(cf_pl)
            + " dp=(" + str(dp_ax) + "," + str(dp_pl) + ")"
            + " wit=" + str(wit)
        )

    # 2. Classify all 3 FORCED OQ10 optima under double-optimal construction
    forced_oq10 = [
        ("hetero_a_5_4", (3, 2, 0, 0), (0, 0, 1, 1)),
        ("skew_7_4", (6, 1, 0, 0), (0, 0, 1, 1)),
        ("steep_6_4", (3, 2, 1, 0), (0, 0, 1, 1)),
    ]
    for name, h, ax in forced_oq10:
        cf_ax, cf_pl, h_ax_m, h_pl_m = formula_double_min(h, ax)
        wit = double_optimal_witness(h, ax)
        ok_ms = verify_multiset(wit, h)
        w_ax, w_pl = count_repeats(wit, ax)
        if negative_mode and name == "skew_7_4":
            # Intentional negative control: underestimate forced plaquette repeats
            cf_pl = 3
        ok = ok_ms and (w_ax == cf_ax) and (w_pl == cf_pl)
        record(ok, "oq10_" + name)
        lines.append(
            "OQ10_FORCED " + name
            + " mu=" + str(sum(h))
            + " h=" + str(h)
            + " alpha=" + str(ax)
            + " Hmax=" + str(h_ax_m)
            + " hmax=" + str(h_pl_m)
            + " Rax=" + str(cf_ax)
            + " Rpl=" + str(cf_pl)
            + " wit=" + str(wit)
        )

    print("PASSED=" + str(passed) + " FAILED=" + str(failed))
    for ln in lines:
        print(ln)
    return 0 if failed == 0 else 1


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(run_checks(False))
    if args == ["--negative"]:
        sys.exit(run_checks(True))
    sys.stderr.write("Usage: python3 -I -B verification/verify_self_w2_p01_oq12.py [--negative]\n")
    sys.exit(2)


if __name__ == "__main__":
    main()
