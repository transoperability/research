import sys


def my_mod(a, m):
    r = a
    while r >= m:
        r = r - m
    while r < 0:
        r = r + m
    return r


def my_divmod(a, m):
    q = 0
    r = a
    while r >= m:
        r = r - m
        q = q + 1
    return q, r


def my_gcd(a, b):
    x = a
    y = b
    while y != 0:
        x, y = y, my_mod(x, y)
    return x


def is_in_2gen(n, a, b):
    if n < 0:
        return False
    y = 0
    while y * b <= n:
        if my_mod(n - y * b, a) == 0:
            return True
        y = y + 1
    return False


def apery_2gen_plus_x(x, a, b):
    # Compute Ap(<x, a, b>; x): for each residue r in 0..x-1, minimal w in <a, b> with w == r (mod x).
    # Uses pure-integer iterative relaxation (no heapq, no division, no floats).
    best = [None] * x
    best[0] = 0
    frontier = [0]
    seen = {0}
    count = 1
    while frontier:
        next_front = []
        # Find minimum value in frontier to keep relaxation exact
        min_v = frontier[0]
        for v in frontier:
            if v < min_v:
                min_v = v
        # If all residues filled and min_v exceeds max(best), stop
        if count == x:
            max_b = 0
            for bv in best:
                if bv > max_b:
                    max_b = bv
            if min_v > max_b:
                break
        still = []
        for v in frontier:
            if v == min_v:
                for g in (a, b):
                    nv = v + g
                    if nv not in seen:
                        seen.add(nv)
                        r = my_mod(nv, x)
                        if best[r] is None:
                            best[r] = nv
                            count = count + 1
                            next_front.append(nv)
                        elif nv < best[r]:
                            best[r] = nv
                            next_front.append(nv)
            else:
                still.append(v)
        frontier = still + next_front
    return best


def box_covers(ap_set, Ma, Mb, a, b):
    cov = set()
    i = 0
    while i <= Ma:
        ia = i * a
        j = 0
        while j <= Mb:
            cov.add(ia + j * b)
            j = j + 1
        i = i + 1
    for w in ap_set:
        if w not in cov:
            return False
    return True


def count_tied_2gen(ap_list, a, b):
    tied = 0
    ab = a * b
    for w in ap_list:
        if w >= ab:
            # Count distinct reps (ca, cb) with ca*a + cb*b == w
            reps = 0
            cb = 0
            while cb * b <= w:
                if my_mod(w - cb * b, a) == 0:
                    reps = reps + 1
                cb = cb + 1
            if reps > 1:
                tied = tied + 1
    return tied


def grid_lower_bound(a, b, r, s, pidx):
    gens = [a * r, b * r, a * s, b * s]
    P = gens[pidx]
    other = []
    idx = 0
    while idx < 4:
        if idx != pidx:
            other.append(gens[idx])
        idx = idx + 1
    g0, g1, g2 = other[0], other[1], other[2]
    # Exact Dijkstra-like relaxation via bucket dict (pure int)
    best = [None] * P
    reps = [None] * P
    best[0] = 0
    reps[0] = [(0, 0, 0)]
    filled = 1
    buckets = {0: [(0, 0, 0)]}
    seen = {(0, 0, 0)}
    cur_v = 0
    while buckets:
        if cur_v not in buckets:
            cur_v = min(buckets.keys())
        keys = buckets.pop(cur_v)
        for key in keys:
            c0, c1, c2 = key
            res = my_mod(cur_v, P)
            if cur_v > best[res]:
                continue
            for nxt_v, nxt_k in (
                (cur_v + g0, (c0 + 1, c1, c2)),
                (cur_v + g1, (c0, c1 + 1, c2)),
                (cur_v + g2, (c0, c1, c2 + 1)),
            ):
                if nxt_k in seen:
                    continue
                nr = my_mod(nxt_v, P)
                if best[nr] is None:
                    best[nr] = nxt_v
                    reps[nr] = [nxt_k]
                    filled = filled + 1
                    seen.add(nxt_k)
                    if nxt_v not in buckets:
                        buckets[nxt_v] = []
                    buckets[nxt_v].append(nxt_k)
                elif nxt_v == best[nr]:
                    reps[nr].append(nxt_k)
                    seen.add(nxt_k)
                    if nxt_v not in buckets:
                        buckets[nxt_v] = []
                    buckets[nxt_v].append(nxt_k)
                elif nxt_v < best[nr]:
                    best[nr] = nxt_v
                    reps[nr] = [nxt_k]
                    seen.add(nxt_k)
                    if nxt_v not in buckets:
                        buckets[nxt_v] = []
                    buckets[nxt_v].append(nxt_k)
        if filled == P:
            max_b = 0
            for bv in best:
                if bv > max_b:
                    max_b = bv
            if not buckets or min(buckets.keys()) > max_b:
                break
    mlb = [0, 0, 0]
    for res in range(P):
        rlist = reps[res]
        m0 = rlist[0][0]
        m1 = rlist[0][1]
        m2 = rlist[0][2]
        for tup in rlist:
            if tup[0] < m0:
                m0 = tup[0]
            if tup[1] < m1:
                m1 = tup[1]
            if tup[2] < m2:
                m2 = tup[2]
        if m0 > mlb[0]:
            mlb[0] = m0
        if m1 > mlb[1]:
            mlb[1] = m1
        if m2 > mlb[2]:
            mlb[2] = m2
    M_lb = mlb[0] * g0 + mlb[1] * g1 + mlb[2] * g2
    return mlb, M_lb


def main():
    negative = ("--negative" in sys.argv)
    passed = 0
    failed = 0
    thm1_checks = 0
    thm2_checks = 0
    grid_checks = 0

    def check(label, cond, detail):
        nonlocal passed, failed
        if cond:
            passed = passed + 1
            print("PASS " + label + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + label + " " + detail)

    pairs = [(2, 3), (2, 5), (2, 7), (3, 4), (3, 5), (4, 5)]
    for (a, b) in pairs:
        ab = a * b
        F = ab - a - b
        Mlb_pred = ab + F
        thr = Mlb_pred + 1

        # Theorem 1: check at x = thr and x = thr + 1
        for x in (thr, thr + 1):
            ap = apery_2gen_plus_x(x, a, b)
            ap_set = set(ap)
            w_witness = x + F
            if negative and a == 2 and b == 3 and x == thr:
                # Injected falsification: claim x + F - 1 is optimal
                w_in_ap = (w_witness - 1 in ap_set)
            else:
                w_in_ap = (w_witness in ap_set)
            rem = x - ab
            all_ok = True
            box_count = 0
            db = 0
            while db * b <= rem:
                if my_mod(rem - db * b, a) == 0:
                    da, _ = my_divmod(rem - db * b, a)
                    box_count = box_count + 1
                    if not box_covers(ap_set, b - 1 + da, a - 1 + db, a, b):
                        all_ok = False
                db = db + 1
            ok = (my_gcd(a, b) == 1) and w_in_ap and (box_count > 0) and all_ok
            thm1_checks = thm1_checks + 1
            check(
                f"thm1_{a}_{b}_x{x}",
                ok,
                f"ab={ab} F={F} M_lb={Mlb_pred} M_opt={w_witness} gap={rem} boxes={box_count}",
            )

        # Theorem 2: unique zero at x = ab, strict tie at x = ab + 1
        ap_zero = apery_2gen_plus_x(ab, a, b)
        ties_zero = count_tied_2gen(ap_zero, a, b)
        if negative and a == 2 and b == 5:
            zero_ok = (ties_zero > 0)
        else:
            zero_ok = (ties_zero == 0)
        ap_one = apery_2gen_plus_x(ab + 1, a, b)
        ab_in_ap = (ab in set(ap_one))
        thm2_checks = thm2_checks + 1
        check(
            f"thm2_{a}_{b}",
            zero_ok and ab_in_ap,
            f"ties_at_ab={ties_zero} ab_in_ap_at_ab_plus_1={ab_in_ap}",
        )

    # Theorem 3: General product-grid lower bound formula across 3 higher-order pairs (12 pivots)
    grid_cases = [
        (2, 5, 14, 15),
        (3, 4, 18, 19),
        (3, 5, 23, 24),
    ]
    for (a, b, r, s) in grid_cases:
        Mlb_base = 2 * a * b - a - b
        pivots = [
            (0, a, b, r, s),
            (1, b, a, r, s),
            (2, a, b, s, r),
            (3, b, a, s, r),
        ]
        for (pidx, u, v, x, y) in pivots:
            mlb, M_lb = grid_lower_bound(a, b, r, s, pidx)
            pred_Mlb = (u - 1) * v * x + Mlb_base * y
            grid_checks = grid_checks + 1
            check(
                f"grid_{a}_{b}x{r}_{s}_p{pidx}",
                M_lb == pred_Mlb and mlb[0 if pidx < 2 else 2] == u - 1,
                f"P={u*x} m_lb={mlb} M_lb={M_lb} pred={pred_Mlb} gap_pred={y * (x - a * b)}",
            )

    print(
        f"SUMMARY PASSED={passed} FAILED={failed} THM1_CHECKS={thm1_checks} THM2_CHECKS={thm2_checks} GRID_CHECKS={grid_checks}"
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
