import sys


def divmod_exact(a, b):
    q = 0
    r = a
    while r >= b:
        r -= b
        q += 1
    return q, r


def mod_exact(a, m):
    r = a
    while r >= m:
        r -= m
    while r < 0:
        r += m
    return r


def abs_int(a):
    if a < 0:
        return -a
    return a


def compute_apery_dp(x, gens):
    inf = 1000000000000000000
    dist = [inf] * x
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(x):
            wr = dist[r]
            if wr == inf:
                continue
            for g in gens:
                gm = mod_exact(g, x)
                nr = r + gm
                if nr >= x:
                    nr -= x
                nw = wr + g
                if nw < dist[nr]:
                    dist[nr] = nw
                    changed = True
    return dist


def weight_cu(c1, u, g1, g2, h):
    if u < 0:
        return c1 * g1 + (-u) * g2
    return c1 * g1 + u * h


def run_checks(negative_mode):
    passed = 0
    failed = 0

    def record(ok, label):
        nonlocal passed, failed
        if ok:
            passed += 1
        else:
            failed += 1
            sys.stdout.write("FAIL: " + label + "\n")

    g1_ok = True
    g2_ok = True
    g3_ok = True
    g4_ok = True
    g5_ok = True
    g6_ok = True
    g7_ok = True
    g8_ok = True

    for p in range(4, 11):
        d_min = 2 if p - 3 < 2 else p - 3
        d_max = 14 if p <= 5 else (d_min + 7)
        for d in range(d_min, d_max + 1):
            x = p * d + 2
            g1 = (p - 1) * d + 2
            g2 = x - 1
            h = x + 1

            q_d2, r_d2 = divmod_exact(d, 2)
            q_dm12, _ = divmod_exact(d - 1, 2)
            q_dp2, _ = divmod_exact(d + p, 2)
            if d - p + 3 >= 0:
                q_last, _ = divmod_exact(d - p + 3, 2)
                lo_last = -q_last
            else:
                q_last, r_last = divmod_exact(p - d - 3, 2)
                lo_last = q_last + (1 if r_last > 0 else 0)

            if negative_mode and p == 5 and d == 8:
                q_dp2 += 1

            # Gate 1: Cardinality and exact bijection of T_S in (c1, u)
            dist = compute_apery_dp(x, (g1, g2, h))
            t_set = set()
            seen = {}
            for c1 in range(p):
                lo = -q_d2 if c1 < p - 1 else lo_last
                hi = q_dm12 if c1 > 0 else q_dp2
                if lo > 0 or hi < 0:
                    g1_ok = False
                for u in range(lo, hi + 1):
                    t_set.add((c1, u))
                    w = weight_cu(c1, u, g1, g2, h)
                    r = mod_exact(w, x)
                    # Gate 2: signed weight formula W(c1, u) = (c1 + |u|)x + (u - c1*d)
                    if w != (c1 + abs_int(u)) * x + (u - c1 * d):
                        g2_ok = False
                    if r in seen or w != dist[r]:
                        g1_ok = False
                    seen[r] = (c1, u)
            if len(t_set) != x or len(seen) != x:
                g1_ok = False

            # Gate 3: Fundamental lattice relation g2 + h = 2x and shift (p, -2) non-negative
            if g2 + h != 2 * x:
                g3_ok = False
            for u_test in (-3, -1, 0, 1, 2, 5):
                delta = (p - 1 + abs_int(u_test - 2) - abs_int(u_test)) * x
                if weight_cu(p, u_test - 2, g1, g2, h) - weight_cu(0, u_test, g1, g2, h) != delta:
                    g3_ok = False
                if delta <= 0:
                    g3_ok = False

            # Gate 4: Exact Frobenius number F(S) = max Ap(S, x) - x
            max_w = 0
            for w in dist:
                if w > max_w:
                    max_w = w
            if r_d2 == 1:
                pred_max = weight_cu(p - 1, q_dm12, g1, g2, h)
            elif p == 4:
                pred_max = weight_cu(0, q_d2 + 2, g1, g2, h)
            else:
                pred_max = weight_cu(p - 2, -q_d2, g1, g2, h)
            if max_w != pred_max:
                g4_ok = False

            # Gate 5: Analytic condition 2m <= floor((d-1)/2) for R_B optimality
            # For d - 2 = (p+1)*(m-1) + t
            q_dm, t = divmod_exact(d - 2, p + 1)
            m = q_dm + 1
            # Exact universal inequalities for ALL p >= 4, ALL m >= 1, ALL d >= 2:
            # s = 0 (q <= m): 2m <= floor((d+p)/2) <=> 4m <= d + p
            # s >= 1 (q <= m-1): 2(m-1) <= floor((d-1)/2) <=> 4m - 4 <= d - 1
            if 4 * m > d + p or 4 * m - 4 > d - 1:
                g5_ok = False
            if m >= 1:
                # Verify (s, 2*q - c2) lies strictly inside T_S for all (c1, c2) in R_B
                for c1 in range(p, p * m + 1):
                    q_c, s_c = divmod_exact(c1, p)
                    for c2 in (0, 1):
                        u_red = 2 * q_c - c2
                        lo_s = -q_d2 if s_c < p - 1 else lo_last
                        hi_s = q_dm12 if s_c > 0 else q_dp2
                        if u_red < lo_s or u_red > hi_s:
                            g6_ok = False
                        # Gate 6: exact drop = (q*(p-3) + 2*c2)*x
                        w_orig = weight_cu(c1, -c2, g1, g2, h)
                        r_orig = mod_exact(w_orig, x)
                        if (w_orig - dist[r_orig]) != (q_c * (p - 3) + 2 * c2) * x:
                            g6_ok = False

    # Gate 7: Verify exact Diophantine obstruction p*g1 = (p-1)*(x + r) <=> (p-1)*r = 2
    for p in (3, 4, 5, 6, 7):
        d = 7
        x = p * d + 2
        g1 = (p - 1) * d + 2
        sols = []
        for r in range(1, 20):
            if p * g1 == (p - 1) * (x + r):
                sols.append(r)
        if p == 3 and sols != [1]:
            g7_ok = False
        if p >= 4 and len(sols) != 0:
            g7_ok = False

    # Gate 8: Sporadic uniform R_B shifts check for p = 4, d = 8 (r = 9)
    p4, d8 = 4, 8
    x4 = p4 * d8 + 2
    g1_4 = (p4 - 1) * d8 + 2
    g2_4 = x4 - 1
    dist_r9 = compute_apery_dp(x4, (g1_4, g2_4, x4 + 9))
    drops0 = set()
    drops1 = set()
    for c1 in range(p4, 2 * p4 + 1):
        w0 = c1 * g1_4
        w1 = c1 * g1_4 + g2_4
        d0, _ = divmod_exact(w0 - dist_r9[mod_exact(w0, x4)], x4)
        d1, _ = divmod_exact(w1 - dist_r9[mod_exact(w1, x4)], x4)
        drops0.add(d0)
        drops1.add(d1)
    if drops0 != set([0]) or drops1 != set([2]):
        g8_ok = False

    # Small-d boundary witness confirming necessity of d >= max(2, p - 3):
    # At (p, d) = (8, 3), x = 26, true max Ap(S, x) - x = 139 < Corollary 1's 162.
    p8, d3 = 8, 3
    x8 = p8 * d3 + 2
    g1_8 = (p8 - 1) * d3 + 2
    dist_83 = compute_apery_dp(x8, (g1_8, x8 - 1, x8 + 1))
    max_83 = 0
    for w_val in dist_83:
        if w_val > max_83:
            max_83 = w_val
    if max_83 - x8 != 139:
        g7_ok = False

    record(g1_ok, "Gate 1: Cardinality, bijection, and lo<=0<=hi for p=4..10, d>=max(2,p-3)")
    record(g2_ok, "Gate 2: Signed weight identity W(c1, u) = (c1 + |u|)x + (u - c1*d)")
    record(g3_ok, "Gate 3: Relation g2 + h = 2x and positivity of (p, -2) shift")
    record(g4_ok, "Gate 4: Exact closed-form Frobenius number F(S) with p=4 vs p>=5 transition")
    record(g5_ok, "Gate 5: Analytic inequalities 4m <= d+p and 4m-4 <= d-1 for all p >= 4, m >= 1")
    record(g6_ok, "Gate 6: R_B reduced images inside T_S and exact staircase drops")
    record(g7_ok, "Gate 7: Exact obstruction (p-1)r=2 and small-d witness (p,d)=(8,3)")
    record(g8_ok, "Gate 8: Sporadic uniform shift witness (p=4, d=8, r=9)")

    sys.stdout.write("SUMMARY: " + str(passed) + "/" + str(passed + failed) + " PASS\n")
    if failed > 0:
        sys.exit(1)


def main():
    neg = False
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        neg = True
    run_checks(neg)


if __name__ == "__main__":
    main()
