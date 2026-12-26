"""Strict pure-integer dual-mode verifier for Sharp Decoupling Threshold and Exact Product-Grid Apery Bijection (Version 1.0.3).

Theorem 1 (Exact Product-Grid Apery Bijection & Sharp Decoupling Threshold):
  For coprime pairs {u, v} and {x, y} (u, v, x, y >= 2) and y >= (u - 1) * v + 1,
  the map (c1, z) -> c1 * v * x + y * z is a bijection from
    {0, ..., u - 1} x Ap(<x, u, v>; x)
  onto Ap(<u*x, v*x, u*y, v*y>; u*x), preserving every representation:
    R(c1 * v * x + y * z) = {(c1, c2, c3) : c2 * u + c3 * v = z}.

Corollary 1 (Closed-Form Product-Grid Gap Law):
  Under the same hypotheses,
    m_lb(u*x) = (u - 1, m_u_lb(x), m_v_lb(x)),
    M_lb(u*x) = (u - 1) * v * x + y * M_lb_{u,v}(x),
    gap(u*x) = y * gap_{u,v}(x).

Theorem 2 (Sharpness at y = (u - 1) * v):
  When y = (u - 1) * v, gcd(x, y) = 1, and x in <u, v>, the collision
  (u - 1) * v * x = x * y defeats representation preservation (not injectivity on the
  restricted domain); at x = u, gap(u^2) > 0 = y * gap_{u,v}(u) closes universal-in-x sharpness.

Only stdlib 'sys' is imported. Zero floats, zero /, //, %, zero asserts.
"""

import sys


def igcd(a, b):
    """Euclidean GCD using repeated subtraction (zero %, //, /)."""
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while a != 0 and b != 0:
        if a > b:
            while a >= b:
                a = a - b
        else:
            while b >= a:
                b = b - a
    return a if a != 0 else b


def imod(n, m):
    """Nonnegative remainder using divmod (zero % operator)."""
    _, r = divmod(n, m)
    return r


def idiv_exact(n, d):
    """Exact quotient and remainder using divmod (zero //, / operators)."""
    q, r = divmod(n, d)
    return q, r


def compute_ap_set(gens, pivot_idx):
    """Compute Ap(<gens>; gens[pivot_idx]) by exact integer Bellman-Ford/relaxation."""
    ap = gens[pivot_idx]
    other = []
    i = 0
    while i < len(gens):
        if i != pivot_idx:
            other.append(gens[i])
        i = i + 1
    inf = 1000000000000
    dist = [inf] * ap
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        r = 0
        while r < ap:
            d = dist[r]
            if d < inf:
                gi = 0
                while gi < len(other):
                    nd = d + other[gi]
                    nr = imod(nd, ap)
                    if nd < dist[nr]:
                        dist[nr] = nd
                        changed = True
                    gi = gi + 1
            r = r + 1
    return dist


def all_reps(target, other):
    """Return all nonnegative integer tuples c with sum c_j * other[j] == target."""
    res = []
    k = len(other)

    def rec(idx, rem, cur):
        if idx == k - 1:
            q, r = idiv_exact(rem, other[idx])
            if r == 0:
                res.append(tuple(cur + [q]))
            return
        g = other[idx]
        c = 0
        val = 0
        while val <= rem:
            rec(idx + 1, rem - val, cur + [c])
            c = c + 1
            val = val + g

    rec(0, target, [])
    return res


def solve_gap(gens, pivot_idx):
    """Exact m_lb, M_lb, M_opt, gap for <gens> at pivot pivot_idx."""
    other = []
    i = 0
    while i < len(gens):
        if i != pivot_idx:
            other.append(gens[i])
        i = i + 1
    k = len(other)
    dist = compute_ap_set(gens, pivot_idx)
    rep_sets = []
    i = 0
    while i < len(dist):
        rep_sets.append(all_reps(dist[i], other))
        i = i + 1

    m_lb = []
    j = 0
    while j < k:
        mx = 0
        i = 0
        while i < len(rep_sets):
            rs = rep_sets[i]
            mn = rs[0][j]
            ri = 1
            while ri < len(rs):
                if rs[ri][j] < mn:
                    mn = rs[ri][j]
                ri = ri + 1
            if mn > mx:
                mx = mn
            i = i + 1
        m_lb.append(mx)
        j = j + 1

    m_lb_val = 0
    j = 0
    while j < k:
        m_lb_val = m_lb_val + m_lb[j] * other[j]
        j = j + 1

    ambig = []
    i = 0
    while i < len(rep_sets):
        if len(rep_sets[i]) > 1:
            ambig.append(rep_sets[i])
        i = i + 1

    if len(ambig) == 0:
        return tuple(m_lb), m_lb_val, m_lb_val, 0

    best = [1000000000000]

    def dfs(cur):
        val = 0
        jj = 0
        while jj < k:
            val = val + cur[jj] * other[jj]
            jj = jj + 1
        if val >= best[0]:
            return
        found = -1
        ai = 0
        while ai < len(ambig):
            rs = ambig[ai]
            ok = False
            ri = 0
            while ri < len(rs):
                c = rs[ri]
                fits = True
                jj = 0
                while jj < k:
                    if c[jj] > cur[jj]:
                        fits = False
                    jj = jj + 1
                if fits:
                    ok = True
                    break
                ri = ri + 1
            if not ok:
                found = ai
                break
            ai = ai + 1
        if found == -1:
            best[0] = val
            return
        rs = ambig[found]
        ri = 0
        while ri < len(rs):
            c = rs[ri]
            nxt = []
            jj = 0
            while jj < k:
                nxt.append(c[jj] if c[jj] > cur[jj] else cur[jj])
                jj = jj + 1
            dfs(nxt)
            ri = ri + 1

    dfs(m_lb)
    return tuple(m_lb), m_lb_val, best[0], best[0] - m_lb_val


def gap_uv_oq40(u, v, x):
    """Exact closed-form gap_{u,v}(x) from the unified all-x law (OQ40)."""
    a = u if u < v else v
    b = v if u < v else u
    ab = a * b
    if x < ab:
        ca = 1
        while ca < b:
            rem = x - ca * a
            if rem > 0:
                cb, r = idiv_exact(rem, b)
                if r == 0 and cb >= 1:
                    p1 = ca * a
                    p2 = cb * b
                    return p1 if p1 < p2 else p2
            ca = ca + 1
        return 0
    # x >= ab: min t in <a, b> such that t - (x - ab) in <a, b>
    limit = x + b + b
    in_s = set()
    ca = 0
    while ca * a <= limit:
        cb = 0
        while ca * a + cb * b <= limit:
            in_s.add(ca * a + cb * b)
            cb = cb + 1
        ca = ca + 1
    t = x - ab
    while True:
        if (t in in_s) and ((t - (x - ab)) in in_s):
            return t
        t = t + 1


def repr_in_uv(x, u, v):
    """Return (alpha, beta) >= 0 with alpha * u + beta * v == x, or None."""
    alpha = 0
    while alpha * u <= x:
        rem = x - alpha * u
        beta, r = idiv_exact(rem, v)
        if r == 0:
            return (alpha, beta)
        alpha = alpha + 1
    return None


def main():
    neg = False
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        neg = True

    passed = 0
    failed = 0

    def record(ok, label):
        nonlocal passed, failed
        if ok:
            passed = passed + 1
        else:
            failed = failed + 1
            sys.stdout.write("FAIL " + label + "\n")

    # 1. Exact Apéry-set bijection checks across 4 coprime base pairs (both orientations)
    #    at y* = (u-1)v + 1 and y* + 1 (or next coprime integer), for representative x (sub-ab & >= ab).
    base_pairs = [(2, 3), (2, 5), (3, 4), (3, 5)]
    bij_checks = 0
    bij_ok = True
    for (a, b) in base_pairs:
        ab = a * b
        for (u, v) in [(a, b), (b, a)]:
            thresh = (u - 1) * v + 1
            if neg and u == 3 and v == 2:
                # Negative control: drop threshold by 1 to y = (u - 1) * v = 4
                y_start = thresh - 1
            else:
                y_start = thresh
            xs = [ab - 1, ab + 1]
            for x in xs:
                if x <= 1 or x == a or x == b:
                    continue
                found_ys = 0
                y = y_start
                while found_ys < 2:
                    if igcd(x, y) == 1:
                        ap_grid = set(compute_ap_set([u * x, v * x, u * y, v * y], 0))
                        ap_base = compute_ap_set([x, u, v], 0)
                        expected = set()
                        c1 = 0
                        while c1 < u:
                            zi = 0
                            while zi < len(ap_base):
                                expected.add(c1 * v * x + y * ap_base[zi])
                                zi = zi + 1
                            c1 = c1 + 1
                        if ap_grid != expected:
                            bij_ok = False
                        bij_checks = bij_checks + 1
                        found_ys = found_ys + 1
                    y = y + 1
    record(bij_ok and bij_checks == 32, "bijection_threshold_32")

    # 2. Exact gap factorization checks for Figure 1 profile:
    #    (a, b) = (2, 3), u = 3, v = 2, x = 5, threshold y* = 5.
    fig1_expected = [
        (2, 18),
        (3, 6),
        (4, 16),
        (6, 12),
        (7, 14),
        (8, 16),
        (9, 18),
        (11, 22),
        (12, 24),
    ]
    fig1_ok = True
    for (y, exp_gap) in fig1_expected:
        if neg and y == 6:
            exp_gap = exp_gap + 1
        _, _, _, gap = solve_gap([15, 10, 3 * y, 2 * y], 0)
        if gap != exp_gap:
            fig1_ok = False
        if y >= 5:
            if gap != y * gap_uv_oq40(3, 2, 5):
                fig1_ok = False
    record(fig1_ok, "fig1_profile_9")

    # 3. Exact product-grid gap factorization across sub-ab and >= ab points
    #    with y >= (u - 1) * v + 1 (verified directly against OQ40 formula).
    grid_cases = [
        (2, 3, 2, 3, 4, 5),
        (2, 3, 2, 3, 5, 6),
        (2, 3, 3, 2, 5, 6),
        (2, 3, 2, 3, 7, 4),
        (2, 3, 3, 2, 7, 5),
        (2, 5, 2, 5, 7, 6),
        (2, 5, 5, 2, 7, 9),
        (2, 5, 2, 5, 9, 7),
        (2, 5, 2, 5, 11, 6),
        (3, 4, 3, 4, 7, 9),
        (3, 4, 4, 3, 7, 10),
        (3, 4, 3, 4, 11, 9),
    ]
    grid_ok = True
    for (a, b, u, v, x, y) in grid_cases:
        _, _, _, gap = solve_gap([u * x, v * x, u * y, v * y], 0)
        exp_gap = y * gap_uv_oq40(u, v, x)
        if gap != exp_gap:
            grid_ok = False
    record(grid_ok, "grid_factorization_12")

    # 4. Exact sharpness collision check at y = (u - 1) * v for all 8 orientations:
    #    pick smallest x > F_{u,v} with gcd(x, y) = 1; verify x in <u, v> and (u-1)vx = xy.
    coll_ok = True
    coll_checks = 0
    for (a, b) in base_pairs:
        f_ab = a * b - a - b
        for (u, v) in [(a, b), (b, a)]:
            y = (u - 1) * v
            x = f_ab + 1
            while igcd(x, y) != 1:
                x = x + 1
            ab_rep = repr_in_uv(x, u, v)
            if ab_rep is None:
                coll_ok = False
            else:
                alpha, beta = ab_rep
                lhs = (u - 1) * v * x
                rhs = alpha * u * y + beta * v * y
                if lhs != rhs or lhs != x * y:
                    coll_ok = False
            coll_checks = coll_checks + 1
    record(coll_ok and coll_checks == 8, "sharpness_collision_8")

    # 5. Table 1 exact failure counts right at y = (u - 1) * v for (2, 3) orientations
    #    (2, 3, u=2, v=3, y=3): x in {4, 5, 7, 8, 10, 11} -> 6/6 fail gap(ux) == y*gap_{a,b}(x)
    t1_fail_23 = 0
    for x in [4, 5, 7, 8, 10, 11]:
        _, _, _, gap = solve_gap([2 * x, 3 * x, 6, 9], 0)
        if gap != 3 * gap_uv_oq40(2, 3, x):
            t1_fail_23 = t1_fail_23 + 1
    record(t1_fail_23 == 6, "table1_23_u2_boundary_6")

    #    (2, 3, u=3, v=2, y=4): x in {5, 7, 9, 11} -> 4/4 fail gap(ux) == y*gap_{a,b}(x)
    t1_fail_32 = 0
    for x in [5, 7, 9, 11]:
        _, _, _, gap = solve_gap([3 * x, 2 * x, 12, 8], 0)
        if gap != 4 * gap_uv_oq40(3, 2, x):
            t1_fail_32 = t1_fail_32 + 1
    record(t1_fail_32 == 4, "table1_23_u3_boundary_4")

    # 6. Check that m_lb(u*x) matches (u-1, m_u_lb(x), m_v_lb(x)) for (2, 3), x=5, y=7 (both u)
    m_lb_25, _, _, g_25 = solve_gap([10, 15, 14, 21], 0)
    m_lb_35, _, _, g_35 = solve_gap([15, 10, 21, 14], 0)
    record(m_lb_25 == (1, 2, 1) and g_25 == 14 and m_lb_35 == (2, 1, 2) and g_35 == 14, "mlb_structure_23_x5_y7")

    # 7. Check all 8 orientations at x = u, y = (u - 1) * v: gap == u * v > 0 == y * gap_{u,v}(u)
    xu_ok = True
    xu_checks = 0
    for (a, b) in base_pairs:
        for (u, v) in [(a, b), (b, a)]:
            y = (u - 1) * v
            x = u
            if igcd(x, y) != 1:
                xu_ok = False
            _, _, _, gap = solve_gap([u * x, v * x, u * y, v * y], 0)
            if gap != u * v or gap <= 0:
                xu_ok = False
            xu_checks = xu_checks + 1
    record(xu_ok and xu_checks == 8, "gap_sharpness_xu_8")

    # 8. Individual non-necessity witness: (u, v, x, y) = (2, 5, 3, 5) satisfies gap == 0 == y * gap_{2,5}(3)
    _, _, _, gap_nn = solve_gap([6, 15, 10, 25], 0)
    record(gap_nn == 0 and gap_nn == 5 * gap_uv_oq40(2, 5, 3), "non_necessity_2535")

    sys.stdout.write(
        "SUMMARY PASSED=" + str(passed)
        + " FAILED=" + str(failed)
        + " BIJ_CHECKS=" + str(bij_checks)
        + " FIG1_PTS=" + str(len(fig1_expected))
        + " GRID_CASES=" + str(len(grid_cases))
        + " COLL_CHECKS=" + str(coll_checks)
        + " XU_CHECKS=" + str(xu_checks)
        + "\n"
    )
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
