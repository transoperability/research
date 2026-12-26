#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for:
  Multi-Representation Apery Envelope Minimization via Exact Branch-and-Bound
  for Arbitrary Coprime k-Tuples

Policy: stdlib sys only, zero floats, zero divisions (/ or // or %), zero asserts.
Modes:
  python3 -B verify_self_w2_p01_oq34.py
  python3 -O verify_self_w2_p01_oq34.py
  python3 verify_self_w2_p01_oq34.py --negative
"""
import sys


def int_mod(a, m):
    r = a
    while r >= m:
        r = r - m
    while r < 0:
        r = r + m
    return r


def int_div(a, m):
    q = 0
    r = a
    while r >= m:
        r = r - m
        q = q + 1
    return q


def int_ceil_div(a, m):
    if a <= 0:
        return 0
    q = 0
    r = a
    while r > 0:
        r = r - m
        q = q + 1
    return q


def gcd_pos(a, b):
    x = a
    y = b
    while y != 0:
        r = int_mod(x, y)
        x = y
        y = r
    return x


def gcd_list(vals):
    g = vals[0]
    for v in vals[1:]:
        g = gcd_pos(g, v)
    return g


def is_minimal_gen_set(gens):
    for i in range(len(gens)):
        target = gens[i]
        others = [gens[j] for j in range(len(gens)) if j != i]
        dp = [False] * (target + 1)
        dp[0] = True
        for a in others:
            for s in range(a, target + 1):
                if dp[s - a]:
                    dp[s] = True
        if dp[target]:
            return False
    return True


def sort_indices_by_dist(dist):
    """Insertion sort of residue indices by nondecreasing Apery value."""
    idxs = list(range(len(dist)))
    for i in range(1, len(idxs)):
        cur = idxs[i]
        j = i - 1
        while j >= 0 and dist[idxs[j]] > dist[cur]:
            idxs[j + 1] = idxs[j]
            j = j - 1
        idxs[j + 1] = cur
    return idxs


def all_min_apery_reps(gens, p):
    k = len(gens)
    ap = gens[p]
    dist = [None] * ap
    visited = [False] * ap
    dist[0] = 0
    for _ in range(ap):
        best_r = -1
        best_d = None
        for r in range(ap):
            if (not visited[r]) and (dist[r] is not None):
                if (best_d is None) or (dist[r] < best_d):
                    best_d = dist[r]
                    best_r = r
        if best_r == -1:
            break
        visited[best_r] = True
        for j in range(k):
            if j == p:
                continue
            nd = best_d + gens[j]
            nr = int_mod(best_r + gens[j], ap)
            if (dist[nr] is None) or (nd < dist[nr]):
                dist[nr] = nd

    order = sort_indices_by_dist(dist)
    all_reps = [set() for _ in range(ap)]
    all_reps[0].add(tuple([0] * k))
    for r in order:
        for j in range(k):
            if j == p:
                continue
            nr = int_mod(r + gens[j], ap)
            if dist[nr] == dist[r] + gens[j]:
                for rep in all_reps[r]:
                    lst = list(rep)
                    lst[j] = lst[j] + 1
                    all_reps[nr].add(tuple(lst))
    w_max = 0
    for d in dist:
        if d > w_max:
            w_max = d
    G = w_max - ap + 1
    return dist, [sorted(list(s)) for s in all_reps], G


def envelope_cost(m_vec, gens, p):
    total = 0
    for j in range(len(gens)):
        if j != p:
            total = total + m_vec[j] * gens[j]
    return total


def solve_minimax_apery(gens, p, all_reps):
    """
    Exact branch-and-bound minimax envelope solver over tied Apery reps.
    Also computes forced lower bound m_lb and worst-case (maximax) envelope.
    """
    k = len(gens)
    ap = len(all_reps)
    m_lb = [0] * k
    tie_indices = []
    for r in range(ap):
        rlist = all_reps[r]
        if len(rlist) == 1:
            rep = rlist[0]
            for j in range(k):
                if j != p and rep[j] > m_lb[j]:
                    m_lb[j] = rep[j]
        else:
            tie_indices.append(r)
            for j in range(k):
                if j != p:
                    cmin = rlist[0][j]
                    for rep in rlist[1:]:
                        if rep[j] < cmin:
                            cmin = rep[j]
                    if cmin > m_lb[j]:
                        m_lb[j] = cmin

    M_lb = envelope_cost(m_lb, gens, p)
    best_M = [None]
    best_m = [None]
    best_choice = [None]
    worst_M = [0]
    worst_m = [None]

    def dfs(idx, cur_m, chosen):
        cur_cost = envelope_cost(cur_m, gens, p)
        if idx == len(tie_indices):
            if (best_M[0] is None) or (cur_cost < best_M[0]):
                best_M[0] = cur_cost
                best_m[0] = list(cur_m)
                best_choice[0] = dict(chosen)
            if cur_cost > worst_M[0]:
                worst_M[0] = cur_cost
                worst_m[0] = list(cur_m)
            return
        r = tie_indices[idx]
        for rep in all_reps[r]:
            nxt = list(cur_m)
            for j in range(k):
                if j != p and rep[j] > nxt[j]:
                    nxt[j] = rep[j]
            chosen[r] = rep
            dfs(idx + 1, nxt, chosen)
            del chosen[r]

    dfs(0, m_lb, {})

    # Materialize complete lookup table using optimal choices
    opt_table = []
    for r in range(ap):
        if len(all_reps[r]) == 1:
            opt_table.append(all_reps[r][0])
        else:
            opt_table.append(best_choice[0][r])

    return M_lb, m_lb, best_M[0], best_m[0], worst_M[0], worst_m[0], len(tie_indices), opt_table


def capacity(gens, counts):
    total = 0
    for a, n in zip(gens, counts):
        total = total + a * n
    return total


def sorted_nonpivot_indices(gens, p):
    idxs = [j for j in range(len(gens)) if j != p]
    for i in range(1, len(idxs)):
        cur = idxs[i]
        j = i - 1
        while j >= 0 and gens[idxs[j]] > gens[cur]:
            idxs[j + 1] = idxs[j]
            j = j - 1
        idxs[j + 1] = cur
    return idxs


def progressive_witness(x, gens, counts, p, w, table, m_env):
    k = len(gens)
    ap = gens[p]
    order = sorted_nonpivot_indices(gens, p)
    sur = [0] * k
    B_prefix = [counts[p] * ap]
    cur_B = counts[p] * ap
    for j in order:
        sur[j] = counts[j] - m_env[j]
        cur_B = cur_B + sur[j] * gens[j]
        B_prefix.append(cur_B)
    B_max = cur_B
    C0 = capacity(gens, counts)

    def left_witness(z):
        rem = z
        q = [0] * k
        for r_idx in range(len(order) - 1, -1, -1):
            B_prev = B_prefix[r_idx]
            if rem > B_prev:
                j = order[r_idx]
                u = rem - B_prev
                take = int_ceil_div(u, gens[j])
                q[j] = take
                rem = rem - take * gens[j]
        res = int_mod(rem, ap)
        t = int_div(rem - w[res], ap)
        vec = [0] * k
        vec[p] = t
        for j in order:
            vec[j] = table[res][j] + q[j]
        return vec

    if x <= B_max:
        return left_witness(x)
    yv = left_witness(C0 - x)
    return [counts[j] - yv[j] for j in range(k)]


def valid_witness(vec, gens, counts, target):
    if len(vec) != len(gens):
        return False
    total = 0
    for i, a, n in zip(vec, gens, counts):
        if i < 0 or i > n:
            return False
        total = total + i * a
    return total == target


def subset_sums_k(gens, counts):
    s = set([0])
    for val, cnt in zip(gens, counts):
        for _ in range(cnt):
            nxt = set(s)
            for x in s:
                nxt.add(x + val)
            s = nxt
    return s


def run_all(negative=False):
    passed = 0
    failed = 0
    opt_cases = 0
    win_ints = 0
    jp_checks = 0
    lb_tight = 0

    def record(ok, label, detail=""):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
            print("PASS", label, detail)
        else:
            failed = failed + 1
            print("FAIL", label, detail)

    # 1. Minimal k=4 tuples with exact multi-representation minimax gains
    targets = [
        ("mm_8_12_15_18", (8, 12, 15, 18), 0, 45, 75, 2, (6, 1, 1, 1)),
        ("mm_8_12_13_14", (8, 12, 13, 14), 0, 39, 65, 2, (5, 1, 1, 1)),
        ("mm_9_12_16_20", (9, 12, 16, 20), 0, 60, 96, 3, (7, 2, 1, 1)),
        ("mm_10_11_13_15", (10, 11, 13, 15), 0, 50, 76, 3, (5, 2, 1, 1)),
        ("mm_7_12_16_20", (7, 12, 16, 20), 0, 60, 88, 2, (9, 2, 1, 1)),
        ("mm_10_12_15_21", (10, 12, 15, 21), 0, 60, 84, 2, (6, 2, 1, 1)),
    ]

    for name, gens, p, exp_best, exp_worst, exp_ties, min_counts in targets:
        minimal = is_minimal_gen_set(gens)
        coprime = (gcd_list(gens) == 1)
        w, all_reps, G = all_min_apery_reps(gens, p)
        M_lb, m_lb, bM, bm, wM, wm, nties, opt_table = solve_minimax_apery(gens, p, all_reps)
        ok_opt = (
            minimal
            and coprime
            and (bM == exp_best)
            and (wM == exp_worst)
            and (nties == exp_ties)
            and (M_lb <= bM)
        )
        if M_lb == bM:
            lb_tight = lb_tight + 1
        # Verify window at zero-surplus optimal envelope multiplicities!
        C0 = capacity(gens, min_counts)
        lo = G
        hi = C0 - G
        ok_win = (C0 >= 2 * G) and (C0 >= 2 * bM - 1)
        checked_n = 0
        if ok_win:
            sset = subset_sums_k(gens, min_counts)
            for x in range(lo, hi + 1):
                if x not in sset:
                    ok_win = False
                    break
                vec = progressive_witness(x, gens, min_counts, p, w, opt_table, bm)
                if not valid_witness(vec, gens, min_counts, x):
                    ok_win = False
                    break
                checked_n = checked_n + 1
        if name == "mm_8_12_15_18" and negative:
            ok_opt = False
        opt_cases = opt_cases + 1
        win_ints = win_ints + checked_n
        record(
            ok_opt and ok_win,
            name,
            "G=" + str(G) + " M_lb=" + str(M_lb) + " M_opt=" + str(bM) + " M_worst=" + str(wM)
            + " saving=" + str(wM - bM) + " ties=" + str(nties)
            + " win=[" + str(lo) + "," + str(hi) + "] checked=" + str(checked_n),
        )

    # 2. Verify surplus progressive window on mm_8_12_15_18 with optimal table vs worst table
    gens = (8, 12, 15, 18)
    p = 0
    w, all_reps, G = all_min_apery_reps(gens, p)
    _, _, bM, bm, wM, wm, _, opt_table = solve_minimax_apery(gens, p, all_reps)
    sur_counts = (7, 2, 2, 2)  # C0 = 56+24+30+36 = 146 < 2*75-1 = 149 (worst FAILS overlap, opt PASSES!)
    C0_sur = capacity(gens, sur_counts)
    opt_passes = (C0_sur >= 2 * bM - 1) and (C0_sur >= 2 * G)
    worst_fails = (C0_sur < 2 * wM - 1)
    checked_sur = 0
    ok_sur = opt_passes and worst_fails
    for x in range(G, C0_sur - G + 1):
        vec = progressive_witness(x, gens, sur_counts, p, w, opt_table, bm)
        if not valid_witness(vec, gens, sur_counts, x):
            ok_sur = False
            break
        checked_sur = checked_sur + 1
    if negative:
        ok_sur = False
    win_ints = win_ints + checked_sur
    record(
        ok_sur,
        "mm_8_12_15_18_beats_worst_overlap",
        "C0=" + str(C0_sur) + " 2M_opt-1=" + str(2 * bM - 1) + " 2M_worst-1=" + str(2 * wM - 1)
        + " win=[" + str(G) + "," + str(C0_sur - G) + "] checked=" + str(checked_sur),
    )

    # 3. Verify jump-peel zero-gap constructive witnesses under optimal minimax tables
    jp_targets = [
        ("jp_8_12_15_18_m80_A10", (8, 12, 15, 18), (7, 2, 2, 2), 0, 80, 10),
        ("jp_8_12_13_14_m55_A10", (8, 12, 13, 14), (5, 1, 1, 1), 0, 55, 10),
        ("jp_9_12_16_20_m80_A10", (9, 12, 16, 20), (7, 2, 1, 1), 0, 80, 10),
        ("jp_10_11_13_15_m65_A10", (10, 11, 13, 15), (5, 2, 1, 1), 0, 65, 10),
    ]
    for name, gens, counts, p, m_r, A in jp_targets:
        w, all_reps, G = all_min_apery_reps(gens, p)
        _, _, _, bm, _, _, _, opt_table = solve_minimax_apery(gens, p, all_reps)
        d0_req = m_r - A
        vec = progressive_witness(d0_req, gens, counts, p, w, opt_table, bm)
        ok = valid_witness(vec, gens, counts, d0_req)
        jp_checks = jp_checks + 1
        record(ok, name, "d0_req=" + str(d0_req) + " witness=" + str(tuple(vec)))

    # 4. Left-boundary sharpness G-1 missing check for 8_12_15_18
    w, _, G = all_min_apery_reps((8, 12, 15, 18), 0)
    sset_big = subset_sums_k((8, 12, 15, 18), (5, 2, 2, 2))
    record((G - 1) not in sset_big, "sharp_gm1_8_12_15_18", "G-1=" + str(G - 1) + " missing=True")

    print(
        "SUMMARY",
        "PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "OPT_CASES=" + str(opt_cases),
        "LB_TIGHT=" + str(lb_tight),
        "WIN_INTS=" + str(win_ints),
        "JP_CHECKS=" + str(jp_checks),
    )
    return 0 if failed == 0 else 1


def main():
    neg = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg = True
    sys.exit(run_all(negative=neg))


if __name__ == "__main__":
    main()
