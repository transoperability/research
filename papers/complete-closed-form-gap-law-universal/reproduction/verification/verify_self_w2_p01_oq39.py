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


def t_star_formula(x, a, b):
    rem = x - a * b
    t = rem
    while True:
        if is_in_2gen(t, a, b) and is_in_2gen(t - rem, a, b):
            return t
        t = t + 1


def apery_2gen_plus_x(x, a, b):
    best = [None] * x
    best[0] = 0
    frontier = [0]
    seen = {0}
    count = 1
    while frontier:
        min_v = frontier[0]
        for v in frontier:
            if v < min_v:
                min_v = v
        if count == x:
            max_b = 0
            for bv in best:
                if bv > max_b:
                    max_b = bv
            if min_v > max_b:
                break
        still = []
        next_front = []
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


def box_set(Ma, Mb, a, b):
    cov = set()
    i = 0
    while i <= Ma:
        ia = i * a
        j = 0
        while j <= Mb:
            cov.add(ia + j * b)
            j = j + 1
        i = i + 1
    return cov


def exact_gap_by_box_search(ap_set, a, b, t_limit):
    # Verify (1) no box with da*a + db*b < t_limit covers ap_set,
    # and (2) every box with da*a + db*b == t_limit covers ap_set.
    t = 0
    while t < t_limit:
        db = 0
        while db * b <= t:
            if my_mod(t - db * b, a) == 0:
                da, _ = my_divmod(t - db * b, a)
                cov = box_set(b - 1 + da, a - 1 + db, a, b)
                ok = True
                for w in ap_set:
                    if w not in cov:
                        ok = False
                        break
                if ok:
                    return t, False
            db = db + 1
        t = t + 1
    # Now check ALL boxes at t == t_limit
    cnt = 0
    all_ok = True
    db = 0
    while db * b <= t_limit:
        if my_mod(t_limit - db * b, a) == 0:
            da, _ = my_divmod(t_limit - db * b, a)
            cnt = cnt + 1
            cov = box_set(b - 1 + da, a - 1 + db, a, b)
            for w in ap_set:
                if w not in cov:
                    all_ok = False
                    break
        db = db + 1
    return t_limit, (cnt > 0 and all_ok)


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
    lemma_checks = 0
    band_checks = 0
    grid_checks = 0

    def check(label, cond, detail):
        nonlocal passed, failed
        if cond:
            passed = passed + 1
            print("PASS " + label + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + label + " " + detail)

    # 1. Universal Box-Coverage Lemma check for u in [0, M - F - 1]
    lemma_cases = [(2, 3, 1, 0), (2, 5, 0, 1), (3, 4, 2, 0), (3, 5, 1, 1)]
    for (a, b, da, db) in lemma_cases:
        F = a * b - a - b
        Ma = b - 1 + da
        Mb = a - 1 + db
        M = Ma * a + Mb * b
        limit = M - F - 1
        cov = box_set(Ma, Mb, a, b)
        ok = True
        u = 0
        while u <= limit:
            if is_in_2gen(u, a, b) and (u not in cov):
                ok = False
                break
            u = u + 1
        if negative and a == 2 and b == 3:
            ok = False
        lemma_checks = lemma_checks + 1
        check(
            f"lemma_{a}_{b}_{da}_{db}",
            ok,
            f"Ma={Ma} Mb={Mb} M={M} limit={limit}",
        )

    # 2. Complete intermediate band + threshold check
    pairs = [(2, 3), (2, 5), (2, 7), (3, 4), (3, 5)]
    for (a, b) in pairs:
        ab = a * b
        F = ab - a - b
        x = ab
        while x <= ab + F + 1:
            t_pred = t_star_formula(x, a, b)
            if negative and a == 3 and b == 5 and x == 19:
                t_pred = 5
            ap_set = set(apery_2gen_plus_x(x, a, b))
            w_in_ap = ((x + F) in ap_set)
            t_found, univ_ok = exact_gap_by_box_search(ap_set, a, b, t_pred)
            ok = (my_gcd(a, b) == 1) and w_in_ap and (t_found == t_pred) and univ_ok
            band_checks = band_checks + 1
            check(
                f"band_{a}_{b}_x{x}",
                ok,
                f"rem={x - ab} t_star={t_found} d={t_found - (x - ab)}",
            )
            x = x + 1

    # 3. Intermediate-band product grid lift: (2, 5) x (11, 13) (all 4 pivots)
    a, b, r, s = 2, 5, 11, 13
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
        t_x = t_star_formula(x, a, b)
        grid_checks = grid_checks + 1
        check(
            f"grid_{a}_{b}x{r}_{s}_p{pidx}",
            M_lb == pred_Mlb and mlb[0 if pidx < 2 else 2] == u - 1,
            f"P={u*x} M_lb={M_lb} t_x={t_x} gap_pred={y * t_x}",
        )

    print(
        f"SUMMARY PASSED={passed} FAILED={failed} LEMMA_CHECKS={lemma_checks} BAND_CHECKS={band_checks} GRID_CHECKS={grid_checks}"
    )
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
