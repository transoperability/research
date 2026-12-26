import sys


def mod_int(n, m):
    if n < 0:
        step = m
        while step < -n:
            step = step + step
        while n < 0:
            if n + step <= 0:
                n = n + step
            else:
                if step > m:
                    step = step - m
                else:
                    n = n + m
    while n >= m:
        step = m
        while step + step <= n:
            step = step + step
        n = n - step
    return n


def div_exact(n, d):
    if n < 0:
        return None
    q = 0
    rem = n
    while rem >= d:
        step = d
        mult = 1
        while step + step <= rem:
            step = step + step
            mult = mult + mult
        rem = rem - step
        q = q + mult
    if rem == 0:
        return q
    return None


def floor_div(n, d):
    q = 0
    rem = n
    while rem >= d:
        step = d
        mult = 1
        while step + step <= rem:
            step = step + step
            mult = mult + mult
        rem = rem - step
        q = q + mult
    return q


def gcd_int(a, b):
    x = a
    y = b
    while y != 0:
        r = mod_int(x, y)
        x = y
        y = r
    return x


def apery_set_two(x, a, b):
    inf = 1000000000
    best = [inf] * x
    best[0] = 0
    changed = True
    while changed:
        changed = False
        for g in (a, b):
            for r in range(x):
                v = best[r]
                if v < inf:
                    nr = mod_int(r + g, x)
                    nv = v + g
                    if nv < best[nr]:
                        best[nr] = nv
                        changed = True
    return best


def reps_two(w, a, b):
    sols = []
    limit = floor_div(w, a)
    for ca in range(limit + 1):
        rem = w - ca * a
        cb = div_exact(rem, b)
        if cb is not None:
            sols.append((ca, cb))
    return sols


def exact_gap_two(x, a, b):
    ws = apery_set_two(x, a, b)
    all_reps = [reps_two(w, a, b) for w in ws]
    ma_lb = 0
    mb_lb = 0
    ambig = []
    for sols in all_reps:
        min_a = sols[0][0]
        min_b = sols[0][1]
        for ca, cb in sols:
            if ca < min_a:
                min_a = ca
            if cb < min_b:
                min_b = cb
        if min_a > ma_lb:
            ma_lb = min_a
        if min_b > mb_lb:
            mb_lb = min_b
        if len(sols) > 1:
            ambig.append(sols)

    m_lb = ma_lb * a + mb_lb * b
    best_m = [1000000000]

    def bt(idx, ma, mb):
        val = ma * a + mb * b
        if val >= best_m[0]:
            return
        if idx == len(ambig):
            best_m[0] = val
            return
        sols = ambig[idx]
        for ca, cb in sols:
            if ca <= ma and cb <= mb:
                bt(idx + 1, ma, mb)
                return
        for ca, cb in sols:
            nma = ma if ma >= ca else ca
            nmb = mb if mb >= cb else cb
            bt(idx + 1, nma, nmb)

    bt(0, ma_lb, mb_lb)
    return (ma_lb, mb_lb), m_lb, best_m[0] - m_lb, len(ambig)


def sub_ab_decomp(x, a, b):
    for u in range(1, b):
        rem = x - u * a
        if rem <= 0:
            break
        v = div_exact(rem, b)
        if v is not None and 1 <= v < a:
            return (u, v)
    return None


def main():
    neg_mode = "--negative" in sys.argv[1:]
    passed = 0
    failed = 0
    total_sub_points = 0
    total_zero_pts = 0
    total_pos_pts = 0

    pairs = [(2, 5), (2, 7), (3, 4), (3, 5), (4, 5), (5, 6)]

    # Check Theorem 1 exhaustively for all 2 <= x < ab (x not in {a, b})
    for a, b in pairs:
        frob = a * b - a - b
        pair_ok = True
        zero_cnt = 0
        pos_cnt = 0
        max_gap = 0
        for x in range(2, a * b):
            if x == a or x == b:
                continue
            total_sub_points = total_sub_points + 1
            uv = sub_ab_decomp(x, a, b)
            m_lb, m_lb_val, gap, n_ambig = exact_gap_two(x, a, b)
            if uv is None:
                zero_cnt = zero_cnt + 1
                total_zero_pts = total_zero_pts + 1
                if gap != 0 or n_ambig != 0:
                    pair_ok = False
                if neg_mode and a == 3 and b == 5 and x == 12:
                    # Falsify zero-gap claim for pure multiple x = 4*3 = 12
                    pair_ok = False
            else:
                pos_cnt = pos_cnt + 1
                total_pos_pts = total_pos_pts + 1
                ua = uv[0] * a
                vb = uv[1] * b
                pred = ua if ua <= vb else vb
                if neg_mode and a == 4 and b == 5 and x == 18:
                    # Falsify min(ua, vb) = min(8, 10) = 8 at x = 18
                    pred = 10
                if gap != pred:
                    pair_ok = False
                if m_lb != (b - 1, a - 1) or m_lb_val != a * b + frob:
                    pair_ok = False
                if gap > max_gap:
                    max_gap = gap
        if pair_ok:
            passed = passed + 1
            sys.stdout.write(
                f"PASS PAIR ({a},{b}) ZERO={zero_cnt} POS={pos_cnt} MAX_GAP={max_gap}\n"
            )
        else:
            failed = failed + 1
            sys.stdout.write(
                f"FAIL PAIR ({a},{b}) ZERO={zero_cnt} POS={pos_cnt} MAX_GAP={max_gap}\n"
            )

    # Spot-check unified all-x profile for (4, 5) on [2, 31] \ {4, 5}
    a, b = 4, 5
    frob = a * b - a - b
    expected_45 = [
        (2, 0), (3, 0), (6, 0), (7, 0), (8, 0), (9, 4), (10, 0), (11, 0),
        (12, 0), (13, 5), (14, 4), (15, 0), (16, 0), (17, 5), (18, 8), (19, 4),
        (20, 0), (21, 5), (22, 10), (23, 8), (24, 4), (25, 5), (26, 10), (27, 12),
        (28, 8), (29, 9), (30, 10), (31, 15),
    ]
    prof_ok = True
    for x, exp_gap in expected_45:
        _, _, got_gap, _ = exact_gap_two(x, a, b)
        if got_gap != exp_gap:
            prof_ok = False
            break
    if prof_ok:
        passed = passed + 1
        sys.stdout.write("PASS PROFILE (4,5) [2..31]\n")
    else:
        failed = failed + 1
        sys.stdout.write("FAIL PROFILE (4,5) [2..31]\n")

    sys.stdout.write(
        f"SUMMARY PASSED={passed} FAILED={failed} SUB_POINTS={total_sub_points} "
        f"ZERO_PTS={total_zero_pts} POS_PTS={total_pos_pts}\n"
    )
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
