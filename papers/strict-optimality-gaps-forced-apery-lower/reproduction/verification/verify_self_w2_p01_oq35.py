"""
Pure-integer dual-mode verifier for SELF-W2-P01-OQ35 (1.0.0-rc1):
Strict Optimality Gaps of the Forced Apéry Lower Bound and Infinite
(a_1, 2q, 3q) Families for Arbitrary Coprime k-Tuples.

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

    # Sort residues by nondecreasing w[r] via simple insertion sort
    order = list(range(ap))
    for i in range(1, ap):
        key_r = order[i]
        key_w = w[key_r]
        pos = i - 1
        while pos >= 0 and w[order[pos]] > key_w:
            order[pos + 1] = order[pos]
            pos = pos - 1
        order[pos + 1] = key_r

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
    G = 0
    for r in range(ap):
        if w[r] > G:
            G = w[r]
    G = G - ap + 1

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

    # Sort active residues by number of representations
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
    worst = [0]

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

    def bnb_max(idx, cur_m, cur_cost):
        if idx == len(active):
            if cur_cost > worst[0]:
                worst[0] = cur_cost
            return
        r = active[idx]
        for c in reps[r]:
            nm = list(cur_m)
            add = 0
            for j in range(k):
                if j != p and c[j] > nm[j]:
                    add = add + (c[j] - nm[j]) * a[j]
                    nm[j] = c[j]
            bnb_max(idx + 1, nm, cur_cost + add)

    if len(active) == 0:
        best[0] = M_lb
        worst[0] = M_lb
    else:
        bnb_min(0, m_lb, M_lb)
        bnb_max(0, m_lb, M_lb)

    return {
        "G": G,
        "M_lb": M_lb,
        "M_opt": best[0],
        "M_worst": worst[0],
        "gap": best[0] - M_lb,
        "m_lb": tuple(m_lb),
        "m_opt": tuple(best_m[0]),
        "active_count": len(active),
    }


def check_window_coverage(a, min_counts):
    k = len(a)
    # Build reachable sums using exact bounded DP up to C0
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
    strict_cases = 0
    win_ints = 0
    pivot_escapes = 0

    def record(name, ok, detail):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
            print("PASS " + name + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + name + " " + detail)

    # 1. Exact Theorem 1: S_{5,q} = (5, 2q, 3q) for q in {3, 4, 6, 7}
    for q in [3, 4, 6, 7]:
        a = (5, 2 * q, 3 * q)
        is_min = is_minimal_generating(a)
        res = solve_minimax(a, 0)
        exp_lb = 7 * q
        exp_opt = 9 * q
        exp_gap = 2 * q
        if neg_mode and q == 3:
            # Injected falsification: claim zero gap for (5,6,9)
            exp_opt = 7 * q
        ok = (
            is_min
            and res["M_lb"] == exp_lb
            and res["M_opt"] == exp_opt
            and res["gap"] == exp_gap
            and res["m_lb"] == (0, 2, 1)
            and res["m_opt"] == (0, 3, 1)
            and 7 * res["gap"] == 2 * res["M_lb"]
        )
        if res["gap"] > 0:
            strict_cases = strict_cases + 1
        record(
            "fam_5_" + str(q),
            ok,
            "a=" + str(a) + " G=" + str(res["G"]) + " M_lb=" + str(res["M_lb"])
            + " M_opt=" + str(res["M_opt"]) + " gap=" + str(res["gap"]),
        )

    # 2. Exact Theorem 2: S_{7,q} = (7, 2q, 3q) for q in {4, 5, 6, 8}
    for q in [4, 5, 6, 8]:
        a = (7, 2 * q, 3 * q)
        is_min = is_minimal_generating(a)
        res = solve_minimax(a, 0)
        exp_lb = 7 * q
        exp_opt = 10 * q
        exp_gap = 3 * q
        if neg_mode and q == 4:
            # Injected falsification: claim 2q gap instead of 3q for (7,8,12)
            exp_gap = 2 * q
        ok = (
            is_min
            and res["M_lb"] == exp_lb
            and res["M_opt"] == exp_opt
            and res["gap"] == exp_gap
            and res["m_lb"] == (0, 2, 1)
            and res["m_opt"] == (0, 2, 2)
            and 7 * res["gap"] == 3 * res["M_lb"]
        )
        if res["gap"] > 0:
            strict_cases = strict_cases + 1
        record(
            "fam_7_" + str(q),
            ok,
            "a=" + str(a) + " G=" + str(res["G"]) + " M_lb=" + str(res["M_lb"])
            + " M_opt=" + str(res["M_opt"]) + " M_worst=" + str(res["M_worst"])
            + " gap=" + str(res["gap"]),
        )

    # 3. Minimal k=4 strict-gap witnesses
    k4_cases = [
        ((7, 8, 11, 12), 0, 39, 47, 8),
        ((7, 8, 12, 13), 0, 41, 49, 8),
        ((8, 9, 10, 15), 0, 44, 54, 10),
        ((9, 10, 14, 15), 0, 49, 64, 15),
    ]
    for a, p, exp_lb, exp_opt, exp_gap in k4_cases:
        is_min = is_minimal_generating(a)
        res = solve_minimax(a, p)
        ok = (
            is_min
            and res["M_lb"] == exp_lb
            and res["M_opt"] == exp_opt
            and res["gap"] == exp_gap
        )
        if res["gap"] > 0:
            strict_cases = strict_cases + 1
        record(
            "k4_" + "_".join(str(x) for x in a),
            ok,
            "G=" + str(res["G"]) + " M_lb=" + str(res["M_lb"])
            + " M_opt=" + str(res["M_opt"]) + " gap=" + str(res["gap"])
            + " m_lb=" + str(res["m_lb"]) + " m_opt=" + str(res["m_opt"]),
        )

    # 4. Pivot-escape checks: switching pivot restores zero gap (gap=0)
    pivot_cases = [
        ((5, 6, 9), 1, 19),
        ((7, 8, 12), 1, 33),
        ((7, 10, 15), 1, 43),
        ((7, 8, 11, 12), 1, 44),
    ]
    for a, p, exp_m in pivot_cases:
        res = solve_minimax(a, p)
        ok = (res["gap"] == 0 and res["M_lb"] == exp_m and res["M_opt"] == exp_m)
        if ok:
            pivot_escapes = pivot_escapes + 1
        record(
            "pivot_escape_" + "_".join(str(x) for x in a) + "_p" + str(p),
            ok,
            "M_lb=" + str(res["M_lb"]) + " M_opt=" + str(res["M_opt"]) + " gap=" + str(res["gap"]),
        )

    # 5. Window coverage check on (5,6,9) with optimal table (0,3,1) and (7,8,12) with (0,2,2)
    win_cases = [
        ((5, 6, 9), (8, 3, 1), 14),
        ((7, 8, 12), (9, 2, 2), 26),
        ((7, 8, 11, 12), (10, 3, 1, 1), 32),
    ]
    for a, counts, exp_G in win_cases:
        dp, C0 = check_window_coverage(a, counts)
        lo = exp_G
        hi = C0 - exp_G
        cnt = 0
        all_ok = True
        s = lo
        while s <= hi:
            if not dp[s]:
                all_ok = False
                break
            cnt = cnt + 1
            s = s + 1
        if all_ok:
            win_ints = win_ints + cnt
        record(
            "win_" + "_".join(str(x) for x in a),
            all_ok and cnt > 0,
            "counts=" + str(counts) + " C0=" + str(C0) + " interval=[" + str(lo) + "," + str(hi) + "] ints=" + str(cnt),
        )

    # 6. Conductor sharpness check on (5,6,9): G-1=13 is NOT representable
    dp_s, _ = check_window_coverage((5, 6, 9), (3, 3, 3))
    missing = not dp_s[13]
    record("sharp_gm1_5_6_9", missing, "G-1=13 missing=" + str(missing))

    print(
        "SUMMARY PASSED=" + str(passed)
        + " FAILED=" + str(failed)
        + " STRICT_CASES=" + str(strict_cases)
        + " PIVOT_ESCAPES=" + str(pivot_escapes)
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
