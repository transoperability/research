#!/usr/bin/env python3
"""
Exact pure-integer dual-mode verifier for:
  Pivot-Optimal Apery Envelopes and Progressive-Step Surplus Peeling
  for Arbitrary Coprime k-Tuples

Policy: stdlib sys only, zero floats, zero divisions (/ or // or %), zero asserts.
Modes:
  python3 -B verify_self_w2_p01_oq33.py
  python3 -O verify_self_w2_p01_oq33.py
  python3 verify_self_w2_p01_oq33.py --negative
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


def compute_apery_pivot(gens, p):
    """Compute Ap(S; a_p) and minimal-value witness vectors for arbitrary pivot p."""
    k = len(gens)
    ap = gens[p]
    dist = [None] * ap
    reps = [None] * ap
    visited = [False] * ap
    dist[0] = 0
    reps[0] = [0] * k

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
                new_rep = list(reps[best_r])
                new_rep[j] = new_rep[j] + 1
                reps[nxt_r] = new_rep

    w_max = 0
    m_env = [0] * k
    for r in range(ap):
        if dist[r] > w_max:
            w_max = dist[r]
        for j in range(k):
            if j != p and reps[r][j] > m_env[j]:
                m_env[j] = reps[r][j]
    G = w_max - ap + 1
    M_env = 0
    for j in range(k):
        if j != p:
            M_env = M_env + m_env[j] * gens[j]
    return dist, reps, G, m_env, M_env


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
    k = len(gens)
    order = sorted_nonpivot_indices(gens, p)
    for j in order:
        if counts[j] < m_env[j]:
            return False, order
    C0 = capacity(gens, counts)
    if C0 < 2 * G or C0 < 2 * M_env - 1:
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
        # Peel from highest active index r downward while rem > B_0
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
        ("mcnugget_prog_n1_9", (6, 9, 20), (9, 3, 4), 0, True, True),
        ("mcnugget_prog_n1_10", (6, 9, 20), (10, 3, 3), 0, True, True),
        ("nonprod_4_6_9_prog", (4, 6, 9), (5, 3, 2), 0, False, True),
        ("mid_11_15_18_p1_min", (11, 15, 18), (2, 7, 4), 1, False, False),
        ("mid_11_15_18_p1_surplus", (11, 15, 18), (5, 7, 5), 1, False, False),
        ("mid_9_16_20_p1_surplus", (9, 16, 20), (4, 6, 4), 1, False, False),
        ("max_11_16_17_p2_surplus", (11, 16, 17), (4, 6, 6), 2, False, False),
        ("quad_6_10_15_17_prog", (6, 10, 15, 17), (5, 3, 2, 2), 0, True, True),
        ("quint_6_10_14_15_21_prog", (6, 10, 14, 15, 21), (6, 2, 2, 2, 1), 0, True, True),
    ]

    for name, gens, counts, p, check_beats_oq32, exhaustive_small in cases:
        w, reps, G, m_env, M_env = compute_apery_pivot(gens, p)
        C0 = capacity(gens, counts)
        ok_prog, order = check_progressive_hypotheses(gens, counts, p, m_env, M_env, G)
        ok_unif = check_uniform_oq32_hyp(gens, counts, p, m_env, M_env, G)
        lo = G
        hi = C0 - G
        ok = ok_prog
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
        if name == "mcnugget_prog_n1_9" and negative:
            ok = False
        prog_cases = prog_cases + 1
        win_ints = win_ints + checked_n
        record(
            ok,
            name,
            "p=" + str(p) + " G=" + str(G) + " M_env=" + str(M_env)
            + " win=[" + str(lo) + "," + str(hi) + "] beats_oq32=" + str(not ok_unif)
            + " checked=" + str(checked_n),
        )

    # 2. Pivot-optimality non-monotonicity checks
    pivot_targets = [
        ("pivot_11_15_18_mid_wins", (11, 15, 18), 1, (165, 94, 97)),
        ("pivot_11_12_21_mid_wins", (11, 12, 21), 1, (156, 85, 94)),
        ("pivot_11_16_17_max_wins", (11, 16, 17), 2, (165, 107, 102)),
        ("pivot_9_16_20_mid_wins", (9, 16, 20), 1, (144, 87, 91)),
    ]
    for name, gens, exp_best_p, exp_M in pivot_targets:
        ms = []
        best_p = 0
        best_M = None
        for p in range(len(gens)):
            _, _, _, _, M_env = compute_apery_pivot(gens, p)
            ms.append(M_env)
            if (best_M is None) or (M_env < best_M):
                best_M = M_env
                best_p = p
        ok = (tuple(ms) == exp_M) and (best_p == exp_best_p) and (ms[0] > best_M)
        if name == "pivot_11_15_18_mid_wins" and negative:
            ok = False
        pivot_checks = pivot_checks + 1
        record(ok, name, "M_env=" + str(tuple(ms)) + " best_p=" + str(best_p) + " saving=" + str(ms[0] - best_M))

    # 3. Progressive witness spot checks (exact O(k) witnesses)
    jp_cases = [
        ("jp_mcnugget_n1_9_m100_A10", (6, 9, 20), (9, 3, 4), 0, 100, 10),
        ("jp_mid_11_15_18_m150_A10", (11, 15, 18), (5, 7, 5), 1, 150, 10),
        ("jp_max_11_16_17_m180_A20", (11, 16, 17), (4, 6, 6), 2, 180, 20),
        ("jp_quad_prog_m110_A10", (6, 10, 15, 17), (6, 3, 2, 2), 0, 110, 10),
    ]
    for name, gens, counts, p, m_r, A in jp_cases:
        w, reps, G, m_env, M_env = compute_apery_pivot(gens, p)
        d0_req = m_r - A
        vec = progressive_witness(d0_req, gens, counts, p, w, reps, m_env, G)
        ok = valid_witness(vec, gens, counts, d0_req)
        record(ok, name, "p=" + str(p) + " d0_req=" + str(d0_req) + " witness=" + str(tuple(vec)))

    # 4. Sharpness checks: G-1 missing and unique-representation hole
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

    # Unique hole on McNugget at n_1=9 (same as OQ32 Theorem 2)
    gens = (6, 9, 20)
    counts = (11, 1, 1)
    target = 49
    _, _, G, _, _ = compute_apery_pivot(gens, 0)
    C0 = capacity(gens, counts)
    sset = subset_sums_k(gens, counts)
    sols = count_representations(target, gens)
    ok = (G <= target <= C0 - G) and (target not in sset) and (len(sols) == 1)
    sharp_checks = sharp_checks + 1
    record(ok, "sharp_uniq_mcnugget_n1_11", "target=49 win=[" + str(G) + "," + str(C0 - G) + "] missing=" + str(target not in sset))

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


def main():
    neg = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg = True
    sys.exit(run_all(negative=neg))


if __name__ == "__main__":
    main()
