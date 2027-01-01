#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier (1.0.8) for:
  Pivot-Optimal Apery Envelopes and Progressive-Step Surplus Peeling
  for Arbitrary Coprime k-Tuples

Policy: stdlib sys only, zero floats, zero divisions (/ or // or %), zero asserts.
Computes standardized M_env^(p) = min over all minimal-value Apery representations
(not Dijkstra tie-breaking) and checks Proposition 1 lower bound G + a_p - 1.
Modes:
  python3 -I -B verification/verify_self_w2_p01_oq33.py
  python3 -I -B -O verification/verify_self_w2_p01_oq33.py
  python3 -I -B verification/verify_self_w2_p01_oq33.py --scan40     # exit 0
  python3 -I -B verification/verify_self_w2_p01_oq33.py --negative   # exit 1
  unrecognized arguments                                             # exit 2
"""
import sys


def int_mod(a, m):
    r = a
    while r < 0:
        r = r + m
    if r < m:
        return r
    step = m
    while step + step <= r:
        step = step + step
    while step >= m:
        if r >= step:
            r = r - step
        step = step >> 1
    return r


def int_div(a, m):
    r = a
    if r < m:
        return 0
    q = 0
    bit = 1
    step = m
    while step + step <= r:
        step = step + step
        bit = bit + bit
    while bit > 0:
        if r >= step:
            r = r - step
            q = q + bit
        step = step >> 1
        bit = bit >> 1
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


def all_nonpivot_reps(target, gens, nonp):
    """Enumerate all non-negative integer representations of target using nonp indices."""
    k = len(gens)
    m = len(nonp)
    found = []

    def rec(idx, rem, cur):
        if idx == m - 1:
            a = gens[nonp[idx]]
            if int_mod(rem, a) == 0:
                q = int_div(rem, a)
                vec = [0] * k
                for pos in range(m - 1):
                    vec[nonp[pos]] = cur[pos]
                vec[nonp[m - 1]] = q
                found.append(vec)
            return
        a = gens[nonp[idx]]
        max_q = int_div(rem, a)
        for q in range(max_q + 1):
            cur.append(q)
            rec(idx + 1, rem - q * a, cur)
            cur.pop()

    rec(0, target, [])
    return found


def compute_apery_pivot_min(gens, p):
    """Compute Ap(S; a_p) and choose minimal-value reps minimizing M_env^(p)."""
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
            nxt_d = best_d + gens[j]
            nxt_r = int_mod(best_r + gens[j], ap)
            if (dist[nxt_r] is None) or (nxt_d < dist[nxt_r]):
                dist[nxt_r] = nxt_d

    w_max = 0
    for r in range(ap):
        if dist[r] > w_max:
            w_max = dist[r]
    G = w_max - ap + 1

    nonp = [j for j in range(k) if j != p]
    reps_per_r = []
    base_m = [0] * k
    multi_items = []
    fixed_reps = [None] * ap

    for r in range(ap):
        sols = all_nonpivot_reps(dist[r], gens, nonp)
        reps_per_r.append(sols)
        if len(sols) == 1:
            fixed_reps[r] = sols[0]
            for j in nonp:
                if sols[0][j] > base_m[j]:
                    base_m[j] = sols[0][j]
        else:
            multi_items.append((r, sols))

    best_M = [None]
    best_m_env = [None]
    best_choice = [None]

    def search_min(idx, cur_m, cur_chosen):
        cur_M = 0
        for j in nonp:
            cur_M = cur_M + cur_m[j] * gens[j]
        if best_M[0] is not None and cur_M >= best_M[0]:
            return
        if idx == len(multi_items):
            best_M[0] = cur_M
            best_m_env[0] = list(cur_m)
            best_choice[0] = dict(cur_chosen)
            return
        r, sols = multi_items[idx]
        for vec in sols:
            nxt_m = list(cur_m)
            for j in nonp:
                if vec[j] > nxt_m[j]:
                    nxt_m[j] = vec[j]
            cur_chosen[r] = vec
            search_min(idx + 1, nxt_m, cur_chosen)
            del cur_chosen[r]

    search_min(0, base_m, {})

    reps = []
    for r in range(ap):
        if fixed_reps[r] is not None:
            reps.append(fixed_reps[r])
        else:
            reps.append(best_choice[0][r])

    return dist, reps, G, best_m_env[0], best_M[0]


def capacity(gens, counts):
    total = 0
    for a, n in zip(gens, counts):
        total = total + a * n
    return total


def sorted_nonpivot_indices(gens, p):
    """Insertion sort of non-pivot indices by nondecreasing generator value."""
    idxs = [j for j in range(len(gens)) if j != p]
    for i in range(1, len(idxs)):
        cur = idxs[i]
        j = i - 1
        while j >= 0 and gens[idxs[j]] > gens[cur]:
            idxs[j + 1] = idxs[j]
            j = j - 1
        idxs[j + 1] = cur
    return idxs


def check_progressive_hypotheses(gens, counts, p, m_env, M_env, G):
    if gcd_list(gens) != 1:
        return False, []
    order = sorted_nonpivot_indices(gens, p)
    for j in order:
        if counts[j] < m_env[j]:
            return False, order
    C0 = capacity(gens, counts)
    if C0 < 2 * M_env - 1:
        return False, order
    B = counts[p] * gens[p]
    for j in order:
        sj = counts[j] - m_env[j]
        if sj > 0 and B < G + gens[j] - 1:
            return False, order
        B = B + sj * gens[j]
    return True, order


def check_uniform_oq32_hyp(gens, counts, p, m_env, M_env, G):
    """Return True if the older uniform step bound n_p*a_p >= G + a_max^sur - 1 holds."""
    a_max_sur = 0
    S_cap = 0
    for j in range(len(gens)):
        if j == p:
            continue
        sj = counts[j] - m_env[j]
        if sj < 0:
            return False
        if sj > 0 and gens[j] > a_max_sur:
            a_max_sur = gens[j]
        S_cap = S_cap + sj * gens[j]
    if S_cap > 0 and counts[p] * gens[p] < G + a_max_sur - 1:
        return False
    C0 = capacity(gens, counts)
    return (C0 >= 2 * G) and (C0 >= 2 * M_env - 1)


def progressive_witness(x, gens, counts, p, w, reps, m_env, G):
    """O(k) descending-induction witness using ascending-sorted surplus peeling."""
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
            vec[j] = reps[res][j] + q[j]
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


def count_representations(target, gens):
    k = len(gens)
    found = []

    def rec(idx, rem, cur):
        if idx == k - 1:
            if int_mod(rem, gens[idx]) == 0:
                q = int_div(rem, gens[idx])
                sol = list(cur)
                sol.append(q)
                found.append(sol)
            return
        max_q = int_div(rem, gens[idx])
        for q in range(max_q + 1):
            cur.append(q)
            rec(idx + 1, rem - q * gens[idx], cur)
            cur.pop()

    rec(0, target, [])
    return found


def run_all(negative=False):
    passed = 0
    failed = 0
    prog_cases = 0
    win_ints = 0
    pivot_checks = 0
    sharp_checks = 0

    def record(ok, label, detail=""):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
            print("PASS", label, detail)
        else:
            failed = failed + 1
            print("FAIL", label, detail)

    # 1. Progressive-step window cases (including strictly-stronger-than-OQ32 cases)
    cases = [
        ("mcnugget_prog_n0_9", (6, 9, 20), (9, 3, 4), 0, True, True),
        ("mcnugget_prog_n0_10", (6, 9, 20), (10, 3, 3), 0, True, True),
        ("nonprod_4_6_9_prog", (4, 6, 9), (5, 3, 2), 0, False, True),
        ("mid_11_15_18_p1_min", (11, 15, 18), (2, 7, 4), 1, False, False),
        ("mid_11_15_18_p1_surplus", (11, 15, 18), (5, 7, 5), 1, False, False),
        ("mid_9_16_20_p1_surplus", (9, 16, 20), (4, 6, 4), 1, False, False),
        ("max_11_16_17_p2_surplus", (11, 16, 17), (4, 6, 6), 2, False, False),
        ("quad_6_10_15_17_prog", (6, 10, 15, 17), (5, 3, 2, 2), 0, True, True),
        ("quint_6_10_14_15_21_prog", (6, 10, 14, 15, 21), (6, 2, 2, 2, 1), 0, True, True),
    ]

    for name, gens, counts, p, check_beats_oq32, exhaustive_small in cases:
        w, reps, G, m_env, M_env = compute_apery_pivot_min(gens, p)
        C0 = capacity(gens, counts)
        ok_prog, _ = check_progressive_hypotheses(gens, counts, p, m_env, M_env, G)
        ok_unif = check_uniform_oq32_hyp(gens, counts, p, m_env, M_env, G)
        ok_lb = (M_env >= G + gens[p] - 1)
        lo = G
        hi = C0 - G
        ok = ok_prog and ok_lb
        if check_beats_oq32:
            ok = ok and (not ok_unif)
        checked_n = 0
        if exhaustive_small and (hi - lo + 1) <= 130:
            sset = subset_sums_k(gens, counts)
            for x in range(lo, hi + 1):
                if x not in sset:
                    ok = False
                    break
                vec = progressive_witness(x, gens, counts, p, w, reps, m_env, G)
                if not valid_witness(vec, gens, counts, x):
                    ok = False
                    break
                checked_n = checked_n + 1
        else:
            mid = int_div(lo + hi, 2)
            for x in (lo, mid, hi):
                vec = progressive_witness(x, gens, counts, p, w, reps, m_env, G)
                if not valid_witness(vec, gens, counts, x):
                    ok = False
                    break
                checked_n = checked_n + 1
        prog_cases = prog_cases + 1
        win_ints = win_ints + checked_n
        record(
            ok,
            name,
            "p=" + str(p) + " G=" + str(G) + " M_env=" + str(M_env)
            + " win=[" + str(lo) + "," + str(hi) + "] beats_oq32=" + str(not ok_unif)
            + " checked=" + str(checked_n),
        )

    # 2. Standardized minimum pivot-optimality checks (+ small-pivot-optimal control)
    exp_11_12_21 = (146, 85, 94) if negative else (147, 85, 94)
    pivot_targets = [
        ("pivot_11_15_18_mid_wins", (11, 15, 18), 1, (162, 94, 97), True),
        ("pivot_11_12_21_mid_wins", (11, 12, 21), 1, exp_11_12_21, True),
        ("pivot_11_16_17_max_wins", (11, 16, 17), 2, (165, 107, 102), True),
        ("pivot_9_16_20_mid_wins", (9, 16, 20), 1, (140, 87, 91), True),
        ("pivot_3_4_5_small_wins", (3, 4, 5), 0, (9, 11, 10), False),
    ]
    for name, gens, exp_best_p, exp_M, expect_beats_small in pivot_targets:
        ms = []
        best_p = 0
        best_M = None
        lb_ok = True
        for p in range(len(gens)):
            _, _, G, _, M_env = compute_apery_pivot_min(gens, p)
            if M_env < G + gens[p] - 1:
                lb_ok = False
            ms.append(M_env)
            if (best_M is None) or (M_env < best_M):
                best_M = M_env
                best_p = p
        ok = (tuple(ms) == exp_M) and (best_p == exp_best_p) and lb_ok
        if expect_beats_small:
            ok = ok and (ms[0] > best_M)
        else:
            ok = ok and (ms[0] == best_M)
        pivot_checks = pivot_checks + 1
        record(ok, name, "M_env=" + str(tuple(ms)) + " best_p=" + str(best_p) + " saving=" + str(ms[0] - best_M))

    # 3. Progressive witness spot checks (exact O(k) query witnesses)
    jp_cases = [
        ("jp_mcnugget_n0_9_m100_A10", (6, 9, 20), (9, 3, 4), 0, 100, 10),
        ("jp_mid_11_15_18_m150_A10", (11, 15, 18), (5, 7, 5), 1, 150, 10),
        ("jp_max_11_16_17_m180_A20", (11, 16, 17), (4, 6, 6), 2, 180, 20),
        ("jp_quad_prog_m110_A10", (6, 10, 15, 17), (6, 3, 2, 2), 0, 110, 10),
    ]
    for name, gens, counts, p, m_r, A in jp_cases:
        w, reps, G, m_env, M_env = compute_apery_pivot_min(gens, p)
        d0_req = m_r - A
        vec = progressive_witness(d0_req, gens, counts, p, w, reps, m_env, G)
        ok = valid_witness(vec, gens, counts, d0_req)
        record(ok, name, "p=" + str(p) + " d0_req=" + str(d0_req) + " witness=" + str(tuple(vec)))

    # 4. Sharpness checks: G-1 missing, unique-representation hole, and McNugget actual threshold
    sharp_gm1 = [
        ("sharp_gm1_11_15_18", (11, 15, 18), 79),
        ("sharp_gm1_11_16_17", (11, 16, 17), 74),
        ("sharp_gm1_9_16_20", (9, 16, 20), 71),
    ]
    for name, gens, target in sharp_gm1:
        sols = count_representations(target, gens)
        ok = (len(sols) == 0)
        sharp_checks = sharp_checks + 1
        record(ok, name, "G-1=" + str(target) + " sols=" + str(len(sols)))

    # Unique hole on McNugget at n_0=11, counts=(11,1,1)
    gens = (6, 9, 20)
    counts = (11, 1, 1)
    target = 49
    _, _, G, _, _ = compute_apery_pivot_min(gens, 0)
    C0 = capacity(gens, counts)
    sset = subset_sums_k(gens, counts)
    sols = count_representations(target, gens)
    ok = (G <= target <= C0 - G) and (target not in sset) and (len(sols) == 1)
    sharp_checks = sharp_checks + 1
    record(ok, "sharp_uniq_mcnugget_n0_11", "target=49 win=[" + str(G) + "," + str(C0 - G) + "] missing=" + str(target not in sset))

    # Actual threshold on McNugget (6,9,20) with surplus (2,2) -> counts (n_0, 3, 4)
    c6 = (6, 3, 4)
    c5 = (5, 3, 4)
    ss6 = subset_sums_k(gens, c6)
    ss5 = subset_sums_k(gens, c5)
    C6 = capacity(gens, c6)
    C5 = capacity(gens, c5)
    miss6 = [x for x in range(G, C6 - G + 1) if x not in ss6]
    miss5 = [x for x in range(G, C5 - G + 1) if x not in ss5]
    ok_th = (len(miss6) == 0) and (miss5 == [54, 63, 74, 83])
    sharp_checks = sharp_checks + 1
    record(ok_th, "sharp_mcnugget_actual_thresh", "n0=6_missing=" + str(len(miss6)) + " n0=5_missing=" + str(miss5))

    # 5. k=4 optimal-pivot tie counterexample: (8, 10, 15, 37)
    gens4 = (8, 10, 15, 37)
    ms4 = []
    lb4_ok = True
    for p4 in range(4):
        _, _, G4, _, M4 = compute_apery_pivot_min(gens4, p4)
        if M4 < G4 + gens4[p4] - 1:
            lb4_ok = False
        ms4.append(M4)
    min4 = min(ms4)
    ties4 = tuple([p4 for p4 in range(4) if ms4[p4] == min4])
    ok_tie4 = (tuple(ms4) == (82, 84, 89, 82)) and (ties4 == (0, 3)) and lb4_ok
    pivot_checks = pivot_checks + 1
    record(ok_tie4, "pivot_8_10_15_37_k4_tie", "M_env=" + str(tuple(ms4)) + " best_pivots=" + str(ties4))

    # 6. Open Question 2 family (2, 2t, 4t+1), t=2..9, p=0, surplus 3 on a_1
    oq2_ok = True
    for t in range(2, 10):
        gf = (2, 2 * t, 4 * t + 1)
        _, _, Gf, mf, Mf = compute_apery_pivot_min(gf, 0)
        if (Gf != 4 * t) or (Mf != 4 * t + 1) or (tuple(mf) != (0, 0, 1)):
            oq2_ok = False
            break
        # Progressive bound requires 2*n0 >= 6t-1, i.e., n0 >= 3t
        ok_3t, _ = check_progressive_hypotheses(gf, (3 * t, 3, 1), 0, mf, Mf, Gf)
        ok_3tm1, _ = check_progressive_hypotheses(gf, (3 * t - 1, 3, 1), 0, mf, Mf, Gf)
        if (not ok_3t) or ok_3tm1:
            oq2_ok = False
            break
        c_full = (t - 1, 3, 1)
        ss_full = subset_sums_k(gf, c_full)
        C_full = capacity(gf, c_full)
        for x in range(Gf, C_full - Gf + 1):
            if x not in ss_full:
                oq2_ok = False
                break
        if not oq2_ok:
            break
        c_fail = (t - 2, 3, 1)
        ss_fail = subset_sums_k(gf, c_fail)
        C_fail = capacity(gf, c_fail)
        witness = 6 * t - 2
        if (witness < Gf) or (witness > C_fail - Gf) or (witness in ss_fail):
            oq2_ok = False
            break
    sharp_checks = sharp_checks + 1
    record(oq2_ok, "oq2_family_2_2t_4tp1_t2_9", "t=2..9 prog_n0=3t true_n0=t-1 miss_witness=6t-2 gap=2t+1")

    print(
        "SUMMARY",
        "PASSED=" + str(passed),
        "FAILED=" + str(failed),
        "PROG_CASES=" + str(prog_cases),
        "WIN_INTS=" + str(win_ints),
        "PIVOT_CHECKS=" + str(pivot_checks),
        "SHARP_CHECKS=" + str(sharp_checks),
    )
    return 0 if failed == 0 else 1


def _egcd(a, b):
    if b == 0:
        return (a, 1, 0)
    g, x1, y1 = _egcd(b, int_mod(a, b))
    return (g, y1, x1 - int_div(a, b) * y1)


def reps_k3(w, b, c, egcd_data=None):
    """All (x, y) >= 0 with x*b + y*c == w, generated at lcm spacing."""
    if egcd_data is None:
        g, x, _y = _egcd(b, c)
        bp = int_div(b, g)
        cp = int_div(c, g)
    else:
        g, x, bp, cp = egcd_data
    if int_mod(w, g) != 0:
        return []
    x0 = int_mod(x * int_div(w, g), cp)
    rem = w - x0 * b
    if rem < 0:
        return []
    sols = []
    xx = x0
    yy = int_div(rem, c)
    while yy >= 0:
        sols.append((xx, yy))
        xx = xx + cp
        yy = yy - bp
    return sols


def min_envelope_k3(gens, p):
    """Exact minimum M_env^(p) and conductor G for k=3 via 2D Pareto sweep."""
    ap = gens[p]
    nonp = [j for j in range(3) if j != p]
    b = gens[nonp[0]]
    c = gens[nonp[1]]
    # Dijkstra for Ap(S; a_p)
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
        for val in (b, c):
            nxt_d = best_d + val
            nxt_r = int_mod(best_r + val, ap)
            if (dist[nxt_r] is None) or (nxt_d < dist[nxt_r]):
                dist[nxt_r] = nxt_d
    w_max = 0
    for r in range(ap):
        if dist[r] > w_max:
            w_max = dist[r]
    G = w_max - ap + 1
    # Collect all non-negative (x, y) with x*b + y*c == dist[r]
    g_bc, x_bc, _y_bc = _egcd(b, c)
    egcd_data = (g_bc, x_bc, int_div(b, g_bc), int_div(c, g_bc))
    reps_list = []
    max_x_global = 0
    for r in range(ap):
        pairs = reps_k3(dist[r], b, c, egcd_data=egcd_data)
        # Keep unique pairs sorted by x ascending
        pairs.sort()
        reps_list.append(pairs)
        for x, _ in pairs:
            if x > max_x_global:
                max_x_global = x
    # Sweep candidate upper bounds M_b from smallest possible max_x
    min_req_b = 0
    for pairs in reps_list:
        if pairs[0][0] > min_req_b:
            min_req_b = pairs[0][0]
    best_M = None
    # Candidate M_b values are distinct x values >= min_req_b
    cand_b = set()
    for pairs in reps_list:
        for x, _ in pairs:
            if x >= min_req_b:
                cand_b.add(x)
    for mb in sorted(cand_b):
        mc = 0
        for pairs in reps_list:
            # Since pairs sorted by x asc, last pair with x <= mb has smallest y
            y_best = None
            for x, y in pairs:
                if x <= mb:
                    y_best = y
                else:
                    break
            if y_best > mc:
                mc = y_best
        cur_M = mb * b + mc * c
        if (best_M is None) or (cur_M < best_M):
            best_M = cur_M
    return G, best_M


def run_scan(limit):
    triples = 0
    pruned = 0
    total_non_smallest = 0
    violations = 0
    ties = 0
    margin1 = 0
    margin2 = 0
    dist = [0, 0, 0]
    e0_zero = 0
    for a0 in range(2, limit + 1):
        for a1 in range(a0 + 1, limit + 1):
            g01 = gcd_pos(a0, a1)
            for a2 in range(a1 + 1, limit + 1):
                if gcd_pos(g01, a2) != 1:
                    continue
                triples = triples + 1
                gens = (a0, a1, a2)
                ms = []
                G_val = 0
                for p_idx in range(3):
                    Gp, Mp = min_envelope_k3(gens, p_idx)
                    ms.append(Mp)
                    G_val = Gp
                min_m = ms[0]
                for v in ms[1:]:
                    if v < min_m:
                        min_m = v
                winners = [p_idx for p_idx in range(3) if ms[p_idx] == min_m]
                if len(winners) > 1:
                    ties = ties + 1
                ordered = sorted(ms)
                margin = ordered[1] - ordered[0]
                if margin == 1:
                    margin1 = margin1 + 1
                elif margin == 2:
                    margin2 = margin2 + 1
                dist[winners[0]] = dist[winners[0]] + 1
                E0 = ms[0] - (G_val + a0 - 1)
                if E0 == 0:
                    e0_zero = e0_zero + 1
                bound = a0 + E0
                for p_idx in (1, 2):
                    total_non_smallest = total_non_smallest + 1
                    if gens[p_idx] > bound:
                        pruned = pruned + 1
                        if ms[p_idx] == min_m:
                            violations = violations + 1
    if limit == 40:
        ok = (
            (triples == 7669)
            and (pruned == 8857)
            and (total_non_smallest == 15338)
            and (violations == 0)
            and (ties == 0)
            and (margin1 == 420)
            and (margin2 == 366)
            and (tuple(dist) == (5975, 1069, 625))
            and (e0_zero == 4257)
        )
        tag = "SCAN40"
    elif limit == 80:
        ok = (
            (triples == 66175)
            and (violations == 0)
            and (ties == 0)
            and (margin1 == 1533)
            and (margin2 == 1315)
            and (tuple(dist) == (46745, 11834, 7596))
        )
        tag = "SCAN80"
    else:
        ok = (violations == 0)
        tag = "SCAN" + str(limit)
    print(
        tag,
        "STATUS=" + ("PASS" if ok else "FAIL"),
        "TRIPLES=" + str(triples),
        "PRUNED=" + str(pruned) + "/" + str(total_non_smallest),
        "VIOLATIONS=" + str(violations),
        "TIES=" + str(ties),
        "MARGIN1=" + str(margin1),
        "MARGIN2=" + str(margin2),
        "DIST=" + str(dist[0]) + "/" + str(dist[1]) + "/" + str(dist[2]),
        "E0_ZERO=" + str(e0_zero),
    )
    return 0 if ok else 1


def run_scan40():
    return run_scan(40)


def run_scan80():
    return run_scan(80)


def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        sys.exit(run_all(negative=True))
    if args == ["--scan40"]:
        sys.exit(run_scan40())
    if args == ["--scan80"]:
        sys.exit(run_scan80())
    if args:
        sys.stderr.write("error: unrecognized argument(s): " + " ".join(args) + "\n")
        sys.exit(2)
    sys.exit(run_all(negative=False))


if __name__ == "__main__":
    main()
