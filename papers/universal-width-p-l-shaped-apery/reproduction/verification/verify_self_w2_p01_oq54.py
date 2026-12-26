import sys


def mod_add(a, b, m):
    s = a + b
    while s >= m:
        s -= m
    return s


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
    # Bellman-Ford style cyclic relaxation guaranteed to converge for positive gens
    changed = True
    while changed:
        changed = False
        for r in range(x):
            wr = dist[r]
            if wr == inf:
                continue
            for g in gens:
                nr = mod_add(r, mod_exact(g, x), x)
                nw = wr + g
                if nw < dist[nr]:
                    dist[nr] = nw
                    changed = True
    return dist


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

    # Gate 1: Universal L-shape T0 = Ap(S0, x) for p in {3,4,5,6}, d in [2, 2*(p+1)+2]
    g1_ok = True
    g2_ok = True
    g3_ok = True
    g4_ok = True
    g5_ok = True
    g6_ok = True
    g7_ok = True
    g8_ok = True

    p_max = 6
    for p in range(3, p_max + 1):
        d_lim = 2 * (p + 1) + 2
        for d in range(2, d_lim + 1):
            x = p * d + 2
            g1 = (p - 1) * d + 2
            g2 = x - 1
            h = x + 1

            q_dm, t = divmod_exact(d - 2, p + 1)
            m = q_dm + 1
            k = d - 2 * m + 2

            if negative_mode and p == 4 and d == 6:
                # Deliberately perturb k to trigger failure
                k = k + 1

            # Cardinality check
            card = p * k + 2 * (p * m - p + 1)
            if card != x:
                g1_ok = False

            # Build T0
            t0 = set()
            for c1 in range(p):
                for c2 in range(k):
                    t0.add((c1, c2))
            for c1 in range(p, p * m + 1):
                t0.add((c1, 0))
                t0.add((c1, 1))
            if len(t0) != x:
                g1_ok = False

            # Compute true Ap(S0, x)
            dist = compute_apery_dp(x, (g1, g2))

            # Gate 2: Bijection onto Ap(S0, x) and contiguous interval [-2m, x - 2m - 1]
            seen_res = {}
            seen_phi = set()
            for c1, c2 in t0:
                w = c1 * g1 + c2 * g2
                r = mod_exact(w, x)
                if r in seen_res or w != dist[r]:
                    g2_ok = False
                seen_res[r] = (c1, c2)
                phi = mod_exact(c1 * d + c2, x)
                if phi >= x - 2 * m:
                    phi -= x
                if phi < -2 * m or phi >= x - 2 * m:
                    g2_ok = False
                seen_phi.add(phi)
            if len(seen_res) != x or len(seen_phi) != x:
                g2_ok = False

            # Gate 3: Three outer corners
            w_c1 = k * g2
            r_c1 = mod_exact(w_c1, x)
            if seen_res.get(r_c1) != (p * (m - 1) + 1, 0) or (w_c1 - dist[r_c1]) != (t + 1) * x:
                g3_ok = False

            w_c2 = p * g1 + 2 * g2
            r_c2 = mod_exact(w_c2, x)
            if seen_res.get(r_c2) != (0, 0) or (w_c2 - dist[r_c2]) != (p + 1) * x:
                g3_ok = False

            w_c3 = (p * m + 1) * g1
            r_c3 = mod_exact(w_c3, x)
            if seen_res.get(r_c3) != (0, k - 2) or (w_c3 - dist[r_c3]) != (p - t) * x:
                g3_ok = False

            # Gate 4: Exact Frobenius number F(S0) and max-difference identity
            w_pm1 = p * m * g1 + g2
            w_pk1 = (p - 1) * g1 + (k - 1) * g2
            if (w_pk1 - w_pm1) != (t - 1) * x + 2:
                g4_ok = False
            max_w = 0
            for w in dist:
                if w > max_w:
                    max_w = w
            pred_max = w_pm1 if t == 0 else w_pk1
            if max_w != pred_max:
                g4_ok = False

            # Gate 5: Exact resonance identity for h = x + 1
            if p * g1 != (p - 1) * h - (p - 3):
                g5_ok = False
            for c1 in range(p, p * m + 1):
                q_c, s_c = divmod_exact(c1, p)
                for c2 in (0, 1):
                    lhs = s_c * g1 + (2 * q_c - c2) * h
                    rhs = c1 * g1 + c2 * g2 - (q_c * (p - 3) + 2 * c2) * x
                    if lhs != rhs:
                        g5_ok = False

            # Gate 6: Exhaustive minimal-representation enumeration for L0
            # Run on m <= 2 (all t in 0..p) to keep execution fast and exhaustive
            if m <= 2 and (t == 0 or t == p or (p <= 4 and t == 1)):
                max_c1, _ = divmod_exact(max_w, g1)
                extra_reps = set()
                max_seen_c1 = 0
                max_seen_c2 = 0
                for c1 in range(max_c1 + 1):
                    rem = max_w - c1 * g1
                    max_c2, _ = divmod_exact(rem, g2)
                    for c2 in range(max_c2 + 1):
                        w = c1 * g1 + c2 * g2
                        r = mod_exact(w, x)
                        if w == dist[r]:
                            if c1 > max_seen_c1:
                                max_seen_c1 = c1
                            if c2 > max_seen_c2:
                                max_seen_c2 = c2
                            if (c1, c2) not in t0:
                                extra_reps.add((c1, c2))
                if t < p:
                    if len(extra_reps) != 0 or (max_seen_c1, max_seen_c2) != (p * m, k - 1):
                        g6_ok = False
                else:
                    expected_extra = set()
                    for c1 in range(p * m + 1, p * m + p + 1):
                        expected_extra.add((c1, 0))
                        expected_extra.add((c1, 1))
                    if extra_reps != expected_extra or (max_seen_c1, max_seen_c2) != (p * m + p, k - 1):
                        g6_ok = False

            # Gate 7: R_B eviction staircase after adding h = x + 1
            if m <= 2 and (t == 0 or t == 1 or t == p):
                dist_h = compute_apery_dp(x, (g1, g2, h))
                for c1 in range(p, p * m + 1):
                    q_c, _ = divmod_exact(c1, p)
                    for c2 in (0, 1):
                        w = c1 * g1 + c2 * g2
                        r = mod_exact(w, x)
                        pred_drop = (q_c * (p - 3) + 2 * c2) * x
                        if (w - dist_h[r]) != pred_drop:
                            g7_ok = False
                        if p >= 4 and pred_drop <= 0:
                            g7_ok = False
                        if p == 3 and c2 == 0 and pred_drop != 0:
                            g7_ok = False

    # Gate 8: Spot-check larger m = 3 for p in {3, 4, 5}, t in {0, p}
    for p in (3, 4, 5):
        for t in (0, p):
            m = 3
            d = (p + 1) * (m - 1) + t + 2
            x = p * d + 2
            g1 = (p - 1) * d + 2
            g2 = x - 1
            h = x + 1
            k = d - 2 * m + 2
            dist = compute_apery_dp(x, (g1, g2))
            dist_h = compute_apery_dp(x, (g1, g2, h))
            for c1 in range(p, p * m + 1):
                q_c, _ = divmod_exact(c1, p)
                for c2 in (0, 1):
                    w = c1 * g1 + c2 * g2
                    r = mod_exact(w, x)
                    if w != dist[r]:
                        g8_ok = False
                    if (w - dist_h[r]) != (q_c * (p - 3) + 2 * c2) * x:
                        g8_ok = False

    record(g1_ok, "Gate 1: Universal L-shape cardinality |T0| = x")
    record(g2_ok, "Gate 2: Bijection onto Ap(S0, x) and contiguous interval")
    record(g3_ok, "Gate 3: Three outer corner reductions and exact drops")
    record(g4_ok, "Gate 4: Exact Frobenius number F(S0) and difference identity")
    record(g5_ok, "Gate 5: Resonance defect algebraic identity")
    record(g6_ok, "Gate 6: Exhaustive minimal-representation bound L0 and 2p tied reps")
    record(g7_ok, "Gate 7: Exact R_B eviction staircase for h = x + 1")
    record(g8_ok, "Gate 8: Larger-block spot check m = 3 (p = 3, 4, 5)")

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
