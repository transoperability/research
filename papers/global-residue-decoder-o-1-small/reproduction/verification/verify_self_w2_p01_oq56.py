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


def decode_residue(t, p, d, x, a, b, h):
    q_t, _ = divmod_exact(t, d)
    k = q_t if q_t < p - 1 else p - 1
    j = t - k * d
    v1 = k * a + j * b
    v2 = (x - t) * h
    best = v1 if v1 < v2 else v2
    if k < p - 1:
        v3 = (k + 1) * a + (d - j) * h
        if v3 < best:
            best = v3
    return best


def frobenius_col(k, p, d, x, a, b, h):
    j_max = d - 1 if k < p - 1 else d + 1
    l_val = k * a
    u_wrap = (x - k * d) * h
    if k < p - 1:
        u_right = (k + 1) * a + d * h
        u_val = u_wrap if u_wrap < u_right else u_right
    else:
        u_val = u_wrap
    diff = u_val - l_val
    z = 0
    if diff > 0:
        z, _ = divmod_exact(diff, 2 * x)
    cands = [0, j_max]
    zc = z
    if zc < 0:
        zc = 0
    elif zc > j_max:
        zc = j_max
    cands.append(zc)
    z1 = z + 1
    if z1 < 0:
        z1 = 0
    elif z1 > j_max:
        z1 = j_max
    cands.append(z1)
    best = 0
    for j in cands:
        w1 = l_val + j * b
        w2 = u_val - j * h
        val = w1 if w1 < w2 else w2
        if val - x > best:
            best = val - x
    return best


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

    # Gates 1-4: Global decoder vs Dijkstra, O(p) Frobenius, O(1) small-d localization, R_B drop
    for p in range(4, 13):
        d_lim = 12 if p <= 7 else (p + 1)
        for d in range(2, d_lim + 1):
            x = p * d + 2
            a = x - d
            b = x - 1
            h = x + 1

            # Gate 1: Global decoder matches Dijkstra on EVERY residue 0..x-1
            dist = compute_apery_dp(x, (a, b, h))
            max_d = 0
            for t in range(x):
                val = decode_residue(t, p, d, x, a, b, h)
                if negative_mode and p == 8 and d == 3 and t == 17:
                    val += 1
                res = mod_exact(-t, x)
                if val != dist[res]:
                    g1_ok = False
                if dist[res] > max_d:
                    max_d = dist[res]
            f_true = max_d - x

            # Gate 2: O(p) column algorithm matches true F(S)
            f_op = 0
            for k in range(p):
                fk = frobenius_col(k, p, d, x, a, b, h)
                if fk > f_op:
                    f_op = fk
            if f_op != f_true:
                g2_ok = False

            # Gate 3: O(1) small-d localization s in {s0-1, s0, s0+1} for 2 <= d < p - 3
            if d < p - 3:
                s0, _ = divmod_exact(p + d - 2, d + 1)
                f_o1 = 0
                for s in (s0 - 1, s0, s0 + 1):
                    k = p - s
                    if 0 <= k < p:
                        fk = frobenius_col(k, p, d, x, a, b, h)
                        if fk > f_o1:
                            f_o1 = fk
                if f_o1 != f_true:
                    g3_ok = False

            # Gate 4: R_B eviction drop = (q*(p-3) + 2*e)*x for ALL p >= 4, ALL d >= 2
            q_dm, _ = divmod_exact(d - 2, p + 1)
            m = q_dm + 1
            for c1 in range(p, p * m + 1):
                q_c, _ = divmod_exact(c1, p)
                for e in (0, 1):
                    w_orig = c1 * a + e * b
                    r_orig = mod_exact(w_orig, x)
                    if (w_orig - dist[r_orig]) != (q_c * (p - 3) + 2 * e) * x:
                        g4_ok = False

            # Gate 5: Even-d erratum W(C) - W(B) == 1 (NOT x)
            _, r_d2 = divmod_exact(d, 2)
            if r_d2 == 0:
                q_d2, _ = divmod_exact(d, 2)
                w_c = (p - 2) * a + q_d2 * b
                w_b = (p - 1) * a + (q_d2 - 1) * h
                if (w_c - w_b) != 1:
                    g5_ok = False

    # Gate 6: Verify O(1) small-d localization for larger p = 13..20, 2 <= d < p - 3 (using exact O(p) ground truth)
    for p in range(13, 21):
        for d in range(2, p - 3):
            x = p * d + 2
            a = x - d
            b = x - 1
            h = x + 1
            f_op = 0
            for k in range(p):
                fk = frobenius_col(k, p, d, x, a, b, h)
                if fk > f_op:
                    f_op = fk
            s0, _ = divmod_exact(p + d - 2, d + 1)
            f_o1 = 0
            for s in (s0 - 1, s0, s0 + 1):
                k = p - s
                if 0 <= k < p:
                    fk = frobenius_col(k, p, d, x, a, b, h)
                    if fk > f_o1:
                        f_o1 = fk
            if f_o1 != f_op:
                g6_ok = False

    # Gate 7: Verify exact small-d benchmarks (p, d) -> F(S)
    benchmarks = [(6, 2, 47), (7, 2, 69), (8, 2, 79), (8, 3, 139), (10, 5, 430), (12, 8, 1190)]
    for p, d, f_exp in benchmarks:
        x = p * d + 2
        a = x - d
        b = x - 1
        h = x + 1
        f_op = 0
        for k in range(p):
            fk = frobenius_col(k, p, d, x, a, b, h)
            if fk > f_op:
                f_op = fk
        if f_op != f_exp:
            g7_ok = False

    # Gate 8: Small-d wrap optimality on R_B (m=1, c=p, t=x-2+e, wrap cost (2-e)*h wins)
    for p in range(6, 15):
        for d in range(2, p - 3):
            x = p * d + 2
            a = x - d
            b = x - 1
            h = x + 1
            for e in (0, 1):
                t = x - 2 + e
                if decode_residue(t, p, d, x, a, b, h) != (2 - e) * h:
                    g8_ok = False

    record(g1_ok, "Gate 1: Global residue decoder matches Dijkstra (p=4..12, all d)")
    record(g2_ok, "Gate 2: O(p) Frobenius algorithm matches exact F(S)")
    record(g3_ok, "Gate 3: O(1) small-d 3-column localization matches exact F(S) (p=4..12)")
    record(g4_ok, "Gate 4: Exact R_B staircase drop across full p>=4, d>=2 domain")
    record(g5_ok, "Gate 5: Even-d erratum W(C) - W(B) == 1 (not x)")
    record(g6_ok, "Gate 6: O(1) small-d 3-column localization for p=13..20")
    record(g7_ok, "Gate 7: Exact small-d benchmark values")
    record(g8_ok, "Gate 8: Small-d R_B wrap optimality (2-e)h")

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
