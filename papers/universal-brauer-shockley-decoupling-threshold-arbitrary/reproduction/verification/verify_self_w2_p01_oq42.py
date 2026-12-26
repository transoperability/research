"""Strict pure-integer dual-mode verifier for SELF-W2-P01-OQ42 (1.0.0-rc1).

Theorem 1 (Universal Brauer-Shockley Decoupling Threshold):
  For any numerical semigroup B = <b_0, ..., b_{m-1}> (m >= 2) with pivot b_0 = u,
  Frobenius number F(B), and M_B = max Ap(B; u) = F(B) + u, and any coprime pair
  {x, y} (x, y >= 2) with y >= F(B) + u + 1, the map
    Phi(w0, z) = w0 * x + y * z
  is a representation-preserving bijection from Ap(B; u) x Ap(<x, B>; x)
  onto Ap(B * {x, y}; u * x).

Corollary 1 (Exact Additive Gap Splitting):
  Under Theorem 1,
    gap(B * {x, y}; u * x) = x * gap(B; u) + y * gap(<x, B>; x).
  For m = 2 (B = <u, v>), gap(B; u) = 0 and F(B) + u = (u - 1) * v.

Theorem 2 (Sharpness of Representation Preservation at y = F(B) + u):
  At y = F(B) + u = M_B, for every x in B with gcd(x, y) = 1, the element
  w = M_B * x lies in Ap(B * {x, y}; u * x) and admits two disjoint
  cross-layer representations: one purely in the x-layer (M_B * x) and
  one purely in the y-layer (x * y).

Only stdlib 'sys' is imported. Zero floats, zero /, //, %, zero asserts.
"""

import sys


def igcd(a, b):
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
    _, r = divmod(n, m)
    return r


def idiv_exact(n, d):
    q, r = divmod(n, d)
    return q, r


def compute_ap_set(gens, pivot_idx):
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


def list_max(vals):
    mx = vals[0]
    i = 1
    while i < len(vals):
        if vals[i] > mx:
            mx = vals[i]
        i = i + 1
    return mx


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

    # 1. Exact Universal Apéry-set bijection across 7 base semigroups (3-gen & 4-gen)
    #    including non-pairwise-coprime <4,6,9> and all 3 pivots of <3,4,5>.
    bases = [
        ([3, 4, 5], 0, 2, 5),
        ([3, 4, 5], 1, 2, 6),
        ([3, 4, 5], 2, 2, 7),
        ([3, 5, 7], 0, 4, 7),
        ([4, 5, 7], 0, 6, 10),
        ([4, 6, 9], 0, 11, 15),
        ([5, 6, 7, 8], 0, 9, 14),
    ]
    bij_ok = True
    bij_count = 0
    for (B, p_idx, exp_F, exp_M) in bases:
        u = B[p_idx]
        ap_B = compute_ap_set(B, p_idx)
        max_ap = list_max(ap_B)
        if max_ap != exp_M or (max_ap - u) != exp_F:
            bij_ok = False
        y_star = max_ap + 1
        # Check two x values and two coprime y >= y_star per base semigroup
        xs = [2, 3, 5, 7, 8]
        x_checked = 0
        xi = 0
        while xi < len(xs) and x_checked < 2:
            x = xs[xi]
            if x not in B:
                ap_xB = compute_ap_set([x] + B, 0)
                cnt = 0
                y = y_star
                while cnt < 2:
                    if igcd(x, y) == 1:
                        gens_grid = [u * x]
                        bi = 0
                        while bi < len(B):
                            if bi != p_idx:
                                gens_grid.append(B[bi] * x)
                            bi = bi + 1
                        bi = 0
                        while bi < len(B):
                            gens_grid.append(B[bi] * y)
                            bi = bi + 1
                        ap_grid = set(compute_ap_set(gens_grid, 0))
                        expected = set()
                        wi = 0
                        while wi < len(ap_B):
                            zi = 0
                            while zi < len(ap_xB):
                                expected.add(ap_B[wi] * x + y * ap_xB[zi])
                                zi = zi + 1
                            wi = wi + 1
                        if ap_grid != expected:
                            bij_ok = False
                        bij_count = bij_count + 1
                        cnt = cnt + 1
                    y = y + 1
                x_checked = x_checked + 1
            xi = xi + 1
    record(bij_ok and bij_count == 28, "universal_bijection_28")

    # 2. Exact additive gap law on doubly-active 3-gen case:
    #    B = [4, 6, 9], u = 9 -> F(B) = 11, M_B = 20, y* = 21, x = 10:
    #    gap(B; 9) = 6, gap(<10, 4, 6, 9>; 10) = 4, gap(grid; 90) = 10*6 + 21*4 = 144.
    B_act = [4, 6, 9]
    _, _, _, g_B = solve_gap(B_act, 2)
    _, _, _, g_xB = solve_gap([10, 4, 6, 9], 0)
    _, _, _, g_grid = solve_gap([90, 40, 60, 84, 126, 189], 0)
    expected_144 = 10 * g_B + 21 * g_xB
    if neg:
        expected_144 = expected_144 + 1
    record(g_B == 6 and g_xB == 4 and g_grid == 144 and g_grid == expected_144, "doubly_active_gap_144")

    # 3. Single-active 3-gen check: B = [4, 6, 9], u = 9, x = 2, y = 21:
    #    gap(B; 9) = 6, gap(<2, 4, 6, 9>; 2) = 0, gap(grid; 18) = 2*6 + 21*0 = 12.
    _, _, _, g_xB2 = solve_gap([2, 4, 6, 9], 0)
    _, _, _, g_grid2 = solve_gap([18, 8, 12, 84, 126, 189], 0)
    record(g_xB2 == 0 and g_grid2 == 12 and g_grid2 == 2 * g_B + 21 * g_xB2, "single_active_gap_12")

    # 4. Exact m = 2 reduction check: B = [3, 2], u = 3 -> F = 1, M_B = 4, y* = 5, x = 5:
    #    gap(B; 3) = 0, gap(<5, 3, 2>; 5) = 2, gap(grid; 15) = 5*0 + 6*2 = 12.
    _, _, _, g_B2 = solve_gap([3, 2], 0)
    _, _, _, g_x2 = solve_gap([5, 3, 2], 0)
    _, _, _, g_grid_m2 = solve_gap([15, 10, 18, 12], 0)
    record(g_B2 == 0 and g_x2 == 2 and g_grid_m2 == 12 and g_grid_m2 == 5 * g_B2 + 6 * g_x2, "m2_reduction_oq41")

    # 5. Exact sharpness cross-layer collision checks at y = F(B) + u = M_B:
    #    verify w = M_B * x in Ap(B * {x, y}; u * x) AND w has both x-layer & y-layer reps!
    coll_cases = [
        ([3, 4, 5], 0, 6),   # u=3, y=5, x=6, w=30
        ([3, 4, 5], 0, 7),   # u=3, y=5, x=7, w=35
        ([3, 5, 7], 0, 6),   # u=3, y=7, x=6, w=42
        ([4, 5, 7], 0, 9),   # u=4, y=10, x=9, w=90
        ([4, 6, 9], 0, 13),  # u=4, y=15, x=13, w=195
    ]
    coll_ok = True
    coll_count = 0
    for (B, p_idx, x) in coll_cases:
        u = B[p_idx]
        ap_B = compute_ap_set(B, p_idx)
        m_b = list_max(ap_B)
        y = m_b
        if igcd(x, y) != 1:
            coll_ok = False
        gens_b = [u * x]
        x_layer = []
        bi = 0
        while bi < len(B):
            if bi != p_idx:
                gens_b.append(B[bi] * x)
                x_layer.append(B[bi] * x)
            bi = bi + 1
        y_layer = []
        bi = 0
        while bi < len(B):
            gens_b.append(B[bi] * y)
            y_layer.append(B[bi] * y)
            bi = bi + 1
        w = m_b * x
        ap_grid_b = set(compute_ap_set(gens_b, 0))
        if w not in ap_grid_b:
            coll_ok = False
        # Verify w has >= 1 representation purely in x_layer and >= 1 purely in y_layer
        rx = all_reps(w, x_layer)
        ry = all_reps(w, y_layer)
        if len(rx) == 0 or len(ry) == 0:
            coll_ok = False
        coll_count = coll_count + 1
    record(coll_ok and coll_count == 5, "sharpness_cross_layer_5")

    sys.stdout.write(
        "SUMMARY PASSED=" + str(passed)
        + " FAILED=" + str(failed)
        + " BIJ_CHECKS=" + str(bij_count)
        + " COLL_CHECKS=" + str(coll_count)
        + "\n"
    )
    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
