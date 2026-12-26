"""
Pure-integer dual-mode verifier for SELF-W2-P01-OQ36 (1.0.1):
Unbounded Optimality-Gap Ratios and All-Pivot Strict-Gap Counterexamples
to the Forced Apery Lower Bound.

Policy: stdlib sys only, zero floats, zero divisions (no /, //, %), zero asserts.
"""
import sys


def mod_nonneg(x, m):
    if x < 0:
        while x < 0:
            x = x + m
    while x >= m:
        x = x - m
    return x


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        r = mod_nonneg(a, b)
        a = b
        b = r
    return a


def gcd_list(vals):
    g = 0
    for v in vals:
        g = gcd_int(g, v)
    return g


def is_minimal_generating(a):
    if gcd_list(a) != 1:
        return False
    n = len(a)
    for i in range(n):
        target = a[i]
        dp = [False] * (target + 1)
        dp[0] = True
        for j in range(n):
            if j == i:
                continue
            v = a[j]
            s = v
            while s <= target:
                if dp[s - v]:
                    dp[s] = True
                s = s + 1
        if dp[target]:
            return False
    return True


def compute_apery_and_reps(a, p):
    k = len(a)
    ap = a[p]
    INF = 1000000000
    w = [INF] * ap
    visited = [False] * ap
    w[0] = 0
    for _ in range(ap):
        best_r = -1
        best_d = INF
        for r in range(ap):
            if not visited[r] and w[r] < best_d:
                best_d = w[r]
                best_r = r
        if best_r < 0:
            break
        visited[best_r] = True
        for j in range(k):
            if j == p:
                continue
            nr = mod_nonneg(best_r + a[j], ap)
            nd = best_d + a[j]
            if nd < w[nr]:
                w[nr] = nd

    order = list(range(ap))
    for i in range(1, ap):
        kr = order[i]
        kw = w[kr]
        pos = i - 1
        while pos >= 0 and w[order[pos]] > kw:
            order[pos + 1] = order[pos]
            pos = pos - 1
        order[pos + 1] = kr

    reps = [[] for _ in range(ap)]
    reps[0] = [tuple([0] * k)]
    for r in order:
        if r == 0:
            continue
        seen = set()
        for j in range(k):
            if j == p:
                continue
            if w[r] >= a[j]:
                pr = mod_nonneg(r - a[j], ap)
                if w[pr] + a[j] == w[r]:
                    for c in reps[pr]:
                        nc = list(c)
                        nc[j] = nc[j] + 1
                        seen.add(tuple(nc))
        reps[r] = sorted(seen)
    return w, reps


def solve_minimax(a, p):
    k = len(a)
    ap = a[p]
    w, reps = compute_apery_and_reps(a, p)
    wmax = 0
    for r in range(ap):
        if w[r] > wmax:
            wmax = w[r]
    G = wmax - ap + 1

    m_lb = [0] * k
    for j in range(k):
        if j == p:
            continue
        mx = 0
        for r in range(ap):
            mn = reps[r][0][j]
            for c in reps[r]:
                if c[j] < mn:
                    mn = c[j]
            if mn > mx:
                mx = mn
        m_lb[j] = mx

    M_lb = 0
    for j in range(k):
        if j != p:
            M_lb = M_lb + m_lb[j] * a[j]

    active = []
    for r in range(ap):
        if len(reps[r]) <= 1:
            continue
        covered = False
        for c in reps[r]:
            ok = True
            for j in range(k):
                if j != p and c[j] > m_lb[j]:
                    ok = False
                    break
            if ok:
                covered = True
                break
        if not covered:
            active.append(r)

    for i in range(1, len(active)):
        kr = active[i]
        kl = len(reps[kr])
        pos = i - 1
        while pos >= 0 and len(reps[active[pos]]) > kl:
            active[pos + 1] = active[pos]
            pos = pos - 1
        active[pos + 1] = kr

    best = [1000000000]
    best_m = [list(m_lb)]

    def bnb_min(idx, cur_m, cur_cost):
        if cur_cost >= best[0]:
            return
        if idx == len(active):
            best[0] = cur_cost
            best_m[0] = list(cur_m)
            return
        r = active[idx]
        cands = []
        for c in reps[r]:
            add = 0
            for j in range(k):
                if j != p and c[j] > cur_m[j]:
                    add = add + (c[j] - cur_m[j]) * a[j]
            cands.append((add, c))
        cands.sort()
        for add, c in cands:
            if cur_cost + add >= best[0]:
                break
            nm = list(cur_m)
            for j in range(k):
                if j != p and c[j] > nm[j]:
                    nm[j] = c[j]
            bnb_min(idx + 1, nm, cur_cost + add)

    if len(active) == 0:
        best[0] = M_lb
    else:
        bnb_min(0, m_lb, M_lb)

    return {
        "G": G,
        "wmax": wmax,
        "M_lb": M_lb,
        "M_opt": best[0],
        "gap": best[0] - M_lb,
        "m_lb": tuple(m_lb),
        "m_opt": tuple(best_m[0]),
    }


def check_window_coverage(a, min_counts):
    k = len(a)
    C0 = 0
    for j in range(k):
        C0 = C0 + min_counts[j] * a[j]
    dp = [False] * (C0 + 1)
    dp[0] = True
    for j in range(k):
        val = a[j]
        cnt = min_counts[j]
        for _ in range(cnt):
            s = C0
            while s >= val:
                if dp[s - val]:
                    dp[s] = True
                s = s - 1
    return dp, C0


def run_suite(neg_mode):
    passed = 0
    failed = 0
    unbounded_checks = 0
    all_pivot_cases = 0
    win_ints = 0

    def record(name, ok, detail):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
            print("PASS " + name + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + name + " " + detail)

    # 1. Theorem 1: Unbounded gap ratio on (a1, 2, 3) for a1 in {8, 9, 10, 11, 13, 15, 17, 18}
    #    Claim: M_lb = 7, M_opt = a1 + 1, gap = a1 - 6, exact ratio = (a1 - 6)/7.
    for a1 in [8, 9, 10, 11, 13, 15, 17, 18]:
        res = solve_minimax((a1, 2, 3), 0)
        exp_lb = 7
        exp_opt = a1 + 1
        exp_gap = a1 - 6
        if neg_mode and a1 == 13:
            # Injected falsification: claim gap < M_lb for a1=13
            exp_gap = 6
        ok = (
            res["M_lb"] == exp_lb
            and res["M_opt"] == exp_opt
            and res["gap"] == exp_gap
            and res["m_lb"] == (0, 2, 1)
            and res["wmax"] == a1 + 1
            and 7 * res["gap"] == (a1 - 6) * res["M_lb"]
        )
        if ok:
            unbounded_checks = unbounded_checks + 1
        record(
            "unb_a1_" + str(a1),
            ok,
            "M_lb=" + str(res["M_lb"]) + " M_opt=" + str(res["M_opt"])
            + " gap=" + str(res["gap"]) + " m_opt=" + str(res["m_opt"]),
        )

    # 2. Scaled irreducible realization of Theorem 1: (a1, 2q, 3q) with 2q > a1, gcd(a1, q) = 1
    scaled_cases = [
        (13, 7),  # (13, 14, 21): ratio = 7/7 = 1.00 (100% gap!)
        (15, 8),  # (15, 16, 24): ratio = 9/7 = 1.29
    ]
    for a1, q in scaled_cases:
        a = (a1, 2 * q, 3 * q)
        is_min = is_minimal_generating(a)
        res = solve_minimax(a, 0)
        ok = (
            is_min
            and res["M_lb"] == 7 * q
            and res["M_opt"] == (a1 + 1) * q
            and res["gap"] == (a1 - 6) * q
        )
        record(
            "scaled_" + str(a1) + "_q" + str(q),
            ok,
            "a=" + str(a) + " M_lb=" + str(res["M_lb"]) + " M_opt=" + str(res["M_opt"])
            + " gap=" + str(res["gap"]),
        )

    # 3. Theorem 2: All-pivot strict-gap family {2, 3} x {r, s}
    grid_cases = [
        ((5, 7), (10, 14, 15, 21), (64, 56, 69, 63), (78, 71, 83, 78), (14, 15, 14, 15)),
        ((5, 8), (10, 15, 16, 24), (71, 76, 59, 67), (87, 92, 69, 77), (16, 16, 10, 10)),
        ((5, 9), (10, 15, 18, 27), (78, 83, 62, 71), (96, 101, 77, 86), (18, 18, 15, 15)),
        ((7, 8), (14, 16, 21, 24), (77, 73, 84, 81), (101, 87, 108, 95), (24, 14, 24, 14)),
        ((7, 9), (14, 18, 21, 27), (84, 76, 91, 85), (111, 97, 118, 106), (27, 21, 27, 21)),
        ((7, 11), (14, 21, 22, 33), (98, 105, 82, 93), (131, 138, 117, 128), (33, 33, 35, 35)),
    ]
    for rs, a, exp_lbs, exp_opts, exp_gaps in grid_cases:
        is_min = is_minimal_generating(a)
        lbs = []
        opts = []
        gaps = []
        for p in range(4):
            r = solve_minimax(a, p)
            lbs.append(r["M_lb"])
            opts.append(r["M_opt"])
            gaps.append(r["gap"])
        check_gaps = tuple(gaps)
        if neg_mode and rs == (5, 7):
            # Injected falsification: claim pivot 0 escapes to zero gap
            check_gaps = (0, 15, 14, 15)
        all_pos = True
        for g in check_gaps:
            if g <= 0:
                all_pos = False
        ok = (
            is_min
            and tuple(lbs) == exp_lbs
            and tuple(opts) == exp_opts
            and check_gaps == exp_gaps
            and all_pos
        )
        if ok:
            all_pivot_cases = all_pivot_cases + 1
        record(
            "grid_" + str(rs[0]) + "_" + str(rs[1]),
            ok,
            "a=" + str(a) + " M_lb=" + str(tuple(lbs)) + " M_opt=" + str(tuple(opts))
            + " gaps=" + str(tuple(gaps)),
        )

    # 4. Window coverage on (13, 14, 21) with optimal table (0, 4, 2)
    dp_w, C0_w = check_window_coverage((13, 14, 21), (16, 4, 2))
    G_w = 86
    lo_w = G_w
    hi_w = C0_w - G_w
    cnt_w = 0
    ok_w = True
    s = lo_w
    while s <= hi_w:
        if not dp_w[s]:
            ok_w = False
            break
        cnt_w = cnt_w + 1
        s = s + 1
    if ok_w:
        win_ints = win_ints + cnt_w
    record(
        "win_13_14_21",
        ok_w and cnt_w > 0,
        "counts=(16,4,2) C0=" + str(C0_w) + " interval=[" + str(lo_w) + "," + str(hi_w) + "] ints=" + str(cnt_w),
    )

    print(
        "SUMMARY PASSED=" + str(passed)
        + " FAILED=" + str(failed)
        + " UNBOUNDED_CHECKS=" + str(unbounded_checks)
        + " ALL_PIVOT_CASES=" + str(all_pivot_cases)
        + " WIN_INTS=" + str(win_ints)
    )
    if failed > 0:
        return 1
    return 0


def main():
    neg_mode = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg_mode = True
    rc = run_suite(neg_mode)
    sys.exit(rc)


if __name__ == "__main__":
    main()
