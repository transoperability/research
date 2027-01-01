"""
Pure-integer dual-mode verifier (version 1.0.1):
Exact Gap Factorization and Complete All-Pivot Characterization
for Product Grids {2, 3} x {r, s}.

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


def sort_tuple(vals):
    arr = list(vals)
    n = len(arr)
    for i in range(1, n):
        key = arr[i]
        pos = i - 1
        while pos >= 0 and arr[pos] > key:
            arr[pos + 1] = arr[pos]
            pos = pos - 1
        arr[pos + 1] = key
    return tuple(arr)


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
        for c in reps[r]:
            ok = True
            for j in range(k):
                if j != p and c[j] > cur_m[j]:
                    ok = False
                    break
            if ok:
                bnb_min(idx + 1, cur_m, cur_cost)
                return
        for c in reps[r]:
            added = 0
            nxt = list(cur_m)
            for j in range(k):
                if j != p and c[j] > nxt[j]:
                    added = added + (c[j] - nxt[j]) * a[j]
                    nxt[j] = c[j]
            if cur_cost + added < best[0]:
                bnb_min(idx + 1, nxt, cur_cost + added)

    bnb_min(0, list(m_lb), M_lb)
    M_opt = best[0]
    return {
        "M_lb": M_lb,
        "M_opt": M_opt,
        "gap": M_opt - M_lb,
        "m_lb": tuple(m_lb),
        "m_opt": tuple(best_m[0]),
    }


def f_gap(x, falsify_twelve):
    if x == 5:
        return 2
    if x == 6:
        return 0
    if x == 7:
        return 3
    if falsify_twelve and x == 12:
        return 0
    return x - 6


def find_index(a, target):
    for i in range(len(a)):
        if a[i] == target:
            return i
    return -1


def run_suite(negative):
    passed = 0
    failed = 0
    three_checks = 0
    grid_pairs = 0
    pivot_checks = 0
    zero_gap_pairs = 0

    for x in (5, 6, 7, 8, 9, 10, 11, 12, 13, 14):
        res = solve_minimax((x, 2, 3), 0)
        exp_gap = f_gap(x, False)
        ok = (
            res["M_lb"] == 7
            and res["gap"] == exp_gap
            and res["M_opt"] == 7 + exp_gap
            and res["m_lb"] == (0, 2, 1)
        )
        three_checks = three_checks + 1
        if ok:
            passed = passed + 1
            print(
                "PASS three_x"
                + str(x)
                + " tuple=("
                + str(x)
                + ",2,3)"
                + " M_lb="
                + str(res["M_lb"])
                + " M_opt="
                + str(res["M_opt"])
                + " gap="
                + str(res["gap"])
            )
        else:
            failed = failed + 1
            print("FAIL three_x" + str(x))

    pairs = (
        (5, 6),
        (6, 7),
        (6, 11),
        (6, 13),
        (5, 7),
        (5, 8),
        (5, 9),
        (7, 8),
        (7, 9),
        (7, 11),
        (11, 12),
        (12, 13),
    )

    for r, s in pairs:
        a = sort_tuple((2 * r, 2 * s, 3 * r, 3 * s))
        min_gen = is_minimal_generating(a)
        all_ok = min_gen and (gcd_int(r, s) == 1)
        gaps = []
        lbs = []
        opts = []
        vr_preserved = True

        for u, val, other in ((2, r, s), (3, r, s), (2, s, r), (3, s, r)):
            comp_v = 5 - u
            ap = u * val
            p = find_index(a, ap)
            vp = find_index(a, comp_v * val)
            res = solve_minimax(a, p)
            pred_lb = (u - 1) * comp_v * val + 7 * other
            pred_gap = other * f_gap(val, negative)
            pred_opt = pred_lb + pred_gap
            if res["M_lb"] != pred_lb or res["gap"] != pred_gap or res["M_opt"] != pred_opt:
                all_ok = False
            if res["m_lb"][vp] != u - 1 or res["m_opt"][vp] != u - 1:
                vr_preserved = False
            lbs.append(res["M_lb"])
            opts.append(res["M_opt"])
            gaps.append(res["gap"])
            pivot_checks = pivot_checks + 1

        has_zero = False
        for g in gaps:
            if g == 0:
                has_zero = True
        if has_zero:
            zero_gap_pairs = zero_gap_pairs + 1

        iff_ok = (not has_zero) == ((r != 6) and (s != 6))
        if negative and r == 5 and s == 6:
            iff_ok = not has_zero

        grid_pairs = grid_pairs + 1
        if all_ok and vr_preserved and iff_ok:
            passed = passed + 1
            print(
                "PASS grid_"
                + str(r)
                + "_"
                + str(s)
                + " a="
                + str(a)
                + " lbs="
                + str(tuple(lbs))
                + " opts="
                + str(tuple(opts))
                + " gaps="
                + str(tuple(gaps))
                + " all_pos="
                + str(not has_zero)
            )
        else:
            failed = failed + 1
            print(
                "FAIL grid_"
                + str(r)
                + "_"
                + str(s)
                + " all_ok="
                + str(all_ok)
                + " vr_ok="
                + str(vr_preserved)
                + " iff_ok="
                + str(iff_ok)
            )

    print(
        "SUMMARY PASSED="
        + str(passed)
        + " FAILED="
        + str(failed)
        + " THREE_CHECKS="
        + str(three_checks)
        + " GRID_PAIRS="
        + str(grid_pairs)
        + " PIVOT_CHECKS="
        + str(pivot_checks)
        + " ZERO_GAP_PAIRS="
        + str(zero_gap_pairs)
    )
    return 0 if failed == 0 else 1


def main():
    negative = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            negative = True
        else:
            print("UNKNOWN_ARGUMENT=" + arg)
            return 2
    return run_suite(negative)


if __name__ == "__main__":
    sys.exit(main())
