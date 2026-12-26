import sys


def count_axis_and_plaq_repeats(seq, axis_of):
    ax_rep = 0
    pl_rep = 0
    for i in range(1, len(seq)):
        if seq[i] == seq[i - 1]:
            pl_rep += 1
        if axis_of[seq[i]] == axis_of[seq[i - 1]]:
            ax_rep += 1
    return ax_rep, pl_rep


def axis_totals(h, axis_of):
    totals = {}
    for p, cnt in enumerate(h):
        ax = axis_of[p]
        totals[ax] = totals.get(ax, 0) + cnt
    return totals


def formula_min_axis_repeats(h, axis_of):
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    h_max = max(totals.values()) if totals else 0
    val = 2 * h_max - mu - 1
    return val if val > 0 else 0, h_max


def formula_min_plaq_repeats(h):
    mu = sum(h)
    m_max = max(h) if h else 0
    val = 2 * m_max - mu - 1
    return val if val > 0 else 0


def even_odd_fill_witness(h, axis_of):
    # Heaviest-axis-first even-odd fill, linear in the output length mu
    # after sorting the axes (the simple round-robin loop within an axis
    # takes O(P * max_p h_p) worst-case steps).
    # Called when 2*H_max <= mu + 1, where it guarantees 0 consecutive
    # same-axis repeats (and hence 0 same-plaquette repeats).
    # Forced-repeat cases (2*H_max > mu + 1) are handled by
    # forced_repeat_witness rather than this helper.
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    ordered_axes = sorted(totals.keys(), key=lambda a: (-totals[a], a))
    flat = []
    for ax in ordered_axes:
        ps = [p for p in range(len(h)) if axis_of[p] == ax and h[p] > 0]
        rem = [h[p] for p in ps]
        while any(x > 0 for x in rem):
            for idx in range(len(ps)):
                if rem[idx] > 0:
                    flat.append(ps[idx])
                    rem[idx] -= 1

    seq = [0] * mu
    pos = 0
    for item in flat:
        if pos >= mu:
            pos = 1
        seq[pos] = item
        pos += 2
    return seq


def forced_repeat_witness(h, axis_of):
    # Achieves exact min axis repeats max(0, 2*H_max - mu - 1) for any h.
    mu = sum(h)
    totals = axis_totals(h, axis_of)
    h_max = max(totals.values())
    if 2 * h_max <= mu + 1:
        return even_odd_fill_witness(h, axis_of)
    a_star = max(totals.keys(), key=lambda a: (totals[a], -a))
    ps_star = [p for p in range(len(h)) if axis_of[p] == a_star and h[p] > 0]
    rem_star = [h[p] for p in ps_star]
    star_stream = []
    while any(x > 0 for x in rem_star):
        for idx in range(len(ps_star)):
            if rem_star[idx] > 0:
                star_stream.append(ps_star[idx])
                rem_star[idx] -= 1
    other_stream = []
    for p in range(len(h)):
        if axis_of[p] != a_star:
            for _ in range(h[p]):
                other_stream.append(p)
    seq = []
    i = 0
    j = 0
    while j < len(other_stream):
        seq.append(star_stream[i])
        i += 1
        seq.append(other_stream[j])
        j += 1
    while i < len(star_stream):
        seq.append(star_stream[i])
        i += 1
    return seq


def verify_multiset(seq, h):
    counts = [0] * len(h)
    for x in seq:
        if x < 0 or x >= len(h):
            return False
        counts[x] += 1
    return tuple(counts) == tuple(h)


def exact_dp_lex_min_repeats(h, axis_of):
    # Exact DP over remaining-count vectors for small mu returning the
    # lexicographic minimum (min R_axis, min R_plaq subject to min R_axis).
    start = tuple(h)
    mu = sum(start)
    p = len(h)
    inf = (mu + 5, mu + 5)
    # state: (rem_tuple, last_plaq) -> (ax_rep, pl_rep)
    dp = {}
    for idx in range(p):
        if start[idx] > 0:
            nxt = list(start)
            nxt[idx] -= 1
            st = (tuple(nxt), idx)
            dp[st] = (0, 0)
    for _step in range(1, mu):
        ndp = {}
        for (rem, last_p), (ax_c, pl_c) in dp.items():
            last_ax = axis_of[last_p]
            for idx in range(p):
                if rem[idx] > 0:
                    nxt = list(rem)
                    nxt[idx] -= 1
                    ax = axis_of[idx]
                    nc = (ax_c + (1 if ax == last_ax else 0),
                          pl_c + (1 if idx == last_p else 0))
                    st = (tuple(nxt), idx)
                    prev = ndp.get(st)
                    if prev is None or nc < prev:
                        ndp[st] = nc
        dp = ndp
    best = inf
    for val in dp.values():
        if val < best:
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

    # 1. Exact lexicographic DP vs Theorem 1 + simultaneous-optimality corollary
    # Includes boundary cases: mu=1, single axis (B=0), and P=1.
    dp_cases = [
        ("c_1_1_single", (1,), (0,)),
        ("c_3_1_single_axis", (3,), (0,)),
        ("c_4_1_single_p", (4,), (0,)),
        ("c_3_2_eq", (1, 1, 1), (0, 1, 0)),
        ("c_4_2_bal", (1, 2, 1), (0, 1, 0)),
        ("c_5_2_ok", (2, 2, 1), (0, 1, 0)),
        ("c_5_2_bad", (2, 1, 2), (0, 1, 0)),
        ("c_6_2_forced", (2, 2, 2), (0, 1, 0)),
        ("c_7_2_iso", (2, 3, 2), (0, 1, 0)),
        ("c_6_3_unif", (2, 2, 2), (0, 1, 2)),
        ("c_5_3_skew", (3, 1, 1), (0, 1, 2)),
        ("c_7_3_skew", (5, 1, 1), (0, 1, 2)),
        ("c_6_4_2ax", (3, 2, 1, 0), (0, 0, 1, 1)),
        ("c_7_4_2ax", (1, 3, 1, 2), (0, 0, 1, 1)),
        ("c_5_4_2ax", (1, 1, 2, 1), (0, 0, 1, 1)),
    ]
    for name, h, ax in dp_cases:
        dp_ax, dp_pl = exact_dp_lex_min_repeats(h, ax)
        cf_val, _h_max = formula_min_axis_repeats(h, ax)
        cf_pl = formula_min_plaq_repeats(h)
        wit = forced_repeat_witness(h, ax)
        ok_ms = verify_multiset(wit, h)
        w_ax, w_pl = count_axis_and_plaq_repeats(wit, ax)
        if negative_mode and name == "c_7_2_iso":
            cf_val = 1
        ok = (dp_ax == cf_val) and (dp_pl == cf_pl) and ok_ms and (w_ax == cf_val)
        if cf_val == 0:
            ok = ok and (w_pl == 0)
        record(ok, "dp_" + name)

    # 2. Classify every OQ10 Table 1 optimal allocation h*
    # For P=4, two interior partner axes -> axis_of = (0, 0, 1, 1)
    # For P=3, three distinct partner axes -> axis_of = (0, 1, 2)
    oq10_table = [
        ("homog_3_4", (1, 1, 1, 0), (0, 0, 1, 1)),
        ("homog_5_4", (2, 1, 1, 1), (0, 0, 1, 1)),
        ("hetero_a_5_4", (3, 2, 0, 0), (0, 0, 1, 1)),
        ("hetero_ab_5_4", (1, 1, 2, 1), (0, 0, 1, 1)),
        ("hetero_ab_7_4", (1, 3, 1, 2), (0, 0, 1, 1)),
        ("hetero_ab_8_3", (3, 4, 1), (0, 1, 2)),
        ("skew_7_4", (6, 1, 0, 0), (0, 0, 1, 1)),
        ("steep_6_4", (3, 2, 1, 0), (0, 0, 1, 1)),
    ]
    cls_lines = []
    for name, h, ax in oq10_table:
        cf_val, h_max = formula_min_axis_repeats(h, ax)
        cf_pl = formula_min_plaq_repeats(h)
        wit = forced_repeat_witness(h, ax)
        ok_ms = verify_multiset(wit, h)
        w_ax, w_pl = count_axis_and_plaq_repeats(wit, ax)
        if negative_mode and name == "hetero_a_5_4":
            cf_val = 0
        ok = ok_ms and (w_ax == cf_val) and (w_pl == cf_pl)
        record(ok, "oq10_" + name)
        cls_lines.append(
            "OQ10 " + name
            + " mu=" + str(sum(h))
            + " h=" + str(h)
            + " Hmax=" + str(h_max)
            + " Rmin=" + str(cf_val)
            + " status=" + ("ZERO" if cf_val == 0 else "FORCED")
            + " wit=" + str(wit)
            + " plaq_rep=" + str(w_pl)
        )

    print("PASSED=" + str(passed) + " FAILED=" + str(failed))
    for ln in cls_lines:
        print(ln)
    return 0 if failed == 0 else 1


def main():
    args = sys.argv[1:]
    if len(args) == 0:
        neg = False
    elif args == ["--negative"]:
        neg = True
    else:
        sys.stderr.write("Usage: verify_self_w2_p01_oq11.py [--negative]\n")
        sys.exit(2)
    rc = run_checks(neg)
    sys.exit(rc)


if __name__ == "__main__":
    main()
