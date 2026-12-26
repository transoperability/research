import sys

# Strict 5-ZERO pure-integer verifier for:
# "Divisibility-Tower Collapse, Dead-Block Filters, and Partial-Factor Obstructions"
# Stdlib sys only. Zero floats, zero divisions (/, //, %), zero asserts.


def mod_nonneg(a, m):
    if m <= 0:
        raise ValueError("modulus must be positive")
    _, r = divmod(a, m)
    return r


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = divmod(a, b)
        a = b
        b = r
    return a


def divides(a, b):
    # True iff a divides b (a > 0).
    if a <= 0:
        raise ValueError("divisor must be positive")
    _, r = divmod(b, a)
    return r == 0


def apery_min(gens, u):
    inf = 1000000000000000
    dist = [inf] * u
    dist[0] = 0
    changed = True
    while changed:
        changed = False
        r = 0
        while r < u:
            d = dist[r]
            if d != inf:
                i = 0
                while i < len(gens):
                    g = gens[i]
                    if g != u:
                        nr = mod_nonneg(r + g, u)
                        nd = d + g
                        if nd < dist[nr]:
                            dist[nr] = nd
                            changed = True
                    i = i + 1
            r = r + 1
    r = 0
    while r < u:
        if dist[r] == inf:
            raise ValueError("non-finite apery entry")
        r = r + 1
    return dist


def reps_of(w, gens_np):
    k = len(gens_np)
    out = []

    def bt(idx, rem, cur):
        if idx == k:
            if rem == 0:
                out.append(tuple(cur))
            return
        g = gens_np[idx]
        c = 0
        while c * g <= rem:
            cur.append(c)
            bt(idx + 1, rem - c * g, cur)
            cur.pop()
            c = c + 1

    bt(0, w, [])
    return out


def exact_envelope_gap(gens, p_idx):
    u = gens[p_idx]
    gens_np = []
    i = 0
    while i < len(gens):
        if i != p_idx:
            gens_np.append(gens[i])
        i = i + 1
    k = len(gens_np)
    ap = apery_min(gens, u)
    lb = [0] * k
    rep_sets = []
    r = 0
    while r < u:
        rs = reps_of(ap[r], gens_np)
        if len(rs) == 0:
            raise ValueError("empty representation set")
        rep_sets.append(rs)
        j = 0
        while j < k:
            mn = rs[0][j]
            t = 1
            while t < len(rs):
                if rs[t][j] < mn:
                    mn = rs[t][j]
                t = t + 1
            if mn > lb[j]:
                lb[j] = mn
            j = j + 1
        r = r + 1

    m_lb = 0
    j = 0
    while j < k:
        m_lb = m_lb + lb[j] * gens_np[j]
        j = j + 1

    active = []
    r = 0
    while r < u:
        rs = rep_sets[r]
        covered = False
        t = 0
        while t < len(rs):
            ok = True
            j = 0
            while j < k:
                if rs[t][j] > lb[j]:
                    ok = False
                    break
                j = j + 1
            if ok:
                covered = True
                break
            t = t + 1
        if not covered:
            active.append(rs)
        r = r + 1

    best = [1000000000000000]

    def bnb(idx, cur_m):
        val = 0
        jj = 0
        while jj < k:
            val = val + cur_m[jj] * gens_np[jj]
            jj = jj + 1
        if val >= best[0]:
            return
        if idx == len(active):
            best[0] = val
            return
        rs = active[idx]
        tt = 0
        while tt < len(rs):
            ok = True
            jj = 0
            while jj < k:
                if rs[tt][jj] > cur_m[jj]:
                    ok = False
                    break
                jj = jj + 1
            if ok:
                bnb(idx + 1, cur_m)
                return
            tt = tt + 1
        tt = 0
        while tt < len(rs):
            nm = []
            jj = 0
            while jj < k:
                if rs[tt][jj] > cur_m[jj]:
                    nm.append(rs[tt][jj])
                else:
                    nm.append(cur_m[jj])
                jj = jj + 1
            bnb(idx + 1, nm)
            tt = tt + 1

    bnb(0, list(lb))
    mx = ap[0]
    r = 1
    while r < u:
        if ap[r] > mx:
            mx = ap[r]
        r = r + 1
    m_env = best[0]
    return ap, mx, mx - u, m_lb, m_env, m_env - m_lb, rep_sets


def product_grid(gens, x, y):
    out = []
    i = 0
    while i < len(gens):
        out.append(gens[i] * x)
        i = i + 1
    i = 0
    while i < len(gens):
        out.append(gens[i] * y)
        i = i + 1
    return out


def dead_block_mask(xs, ys, x_next):
    # Returns (dead_subsets, live_subsets) as lists of tuples of indices.
    t = len(xs)
    total = 1
    i = 0
    while i < t:
        total = total * 2
        i = i + 1
    dead = []
    live = []
    mask = 0
    while mask < total:
        m_val = 1
        sub = []
        tmp = mask
        i = 0
        while i < t:
            q, bit = divmod(tmp, 2)
            tmp = q
            if bit == 1:
                m_val = m_val * xs[i]
                sub.append(i)
            else:
                m_val = m_val * ys[i]
            i = i + 1
        if divides(x_next, m_val):
            dead.append(tuple(sub))
        else:
            live.append(tuple(sub))
        mask = mask + 1
    return dead, live


def all_dead_zero_in_reps(gens_np, ap, x_next):
    # Verify every generator in gens_np that is a multiple of x_next has coeff 0 in every rep.
    for w in ap:
        rs = reps_of(w, gens_np)
        for rep in rs:
            j = 0
            while j < len(gens_np):
                if divides(x_next, gens_np[j]) and rep[j] != 0:
                    return False
                j = j + 1
    return True


def main():
    negative = ("--negative" in sys.argv)
    passed = 0
    failed = 0
    collapse_checks = 0
    pruning_checks = 0

    def record(name, cond, detail):
        nonlocal passed, failed
        if cond:
            passed = passed + 1
            print("PASS " + name + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + name + " " + detail)

    # Suite 1: Divisibility-tower full collapse (strictly non-constant x!):
    # B0 = <9, 4, 6>, u0 = 9.
    # Step 0: x0 = 10, y0 = 21 (gcd(10,21)=1, y0 >= M0+1 = 21).
    # Step 1: x1 = 5 | x0 = 10 (gcd(5,21)=1). C1 = <5, B1> collapses to 21 * <5, B0>.
    b0 = [9, 4, 6]
    ap0, m0, f0, _, _, g0, _ = exact_envelope_gap(b0, 0)
    b1_a = product_grid(b0, 10, 21)
    c_base_5 = [5] + b0
    ap_base5, m_base5, f_base5, _, _, g_base5, _ = exact_envelope_gap(c_base_5, 0)
    c1_a = [5] + b1_a
    ap_c1a, m_c1a, _, _, _, g_c1a, _ = exact_envelope_gap(c1_a, 0)
    dead_a, live_a = dead_block_mask([10], [21], 5)
    ok_t1 = (
        divides(5, 10)
        and (int_gcd(10, 21) == 1)
        and (int_gcd(5, 21) == 1)
        and (m0 == 20)
        and (dead_a == [(0,)])
        and (live_a == [()])
        and all_dead_zero_in_reps(b1_a, ap_c1a, 5)
        and (sorted(ap_c1a) == sorted([21 * z for z in ap_base5]))
        and (m_c1a == 21 * m_base5)
        and (g_c1a == 21 * g_base5)
    )
    if ok_t1:
        collapse_checks = collapse_checks + 1
    record(
        "DIVISOR_COLLAPSE_10_TO_5",
        ok_t1,
        "M_base=" + str(m_base5) + " M_C1=" + str(m_c1a) + " g_base=" + str(g_base5) + " g_C1=" + str(g_c1a),
    )

    # Suite 2: Second divisibility-tower collapse: x0 = 6, x1 = 3, y0 = 25 on B0 = <9, 4, 6>.
    b1_b = product_grid(b0, 6, 25)
    c_base_3 = [3] + b0
    ap_base3, m_base3, _, _, _, g_base3, _ = exact_envelope_gap(c_base_3, 0)
    c1_b = [3] + b1_b
    ap_c1b, m_c1b, _, _, _, g_c1b, _ = exact_envelope_gap(c1_b, 0)
    dead_b, live_b = dead_block_mask([6], [25], 3)
    ok_t2 = (
        divides(3, 6)
        and (int_gcd(6, 25) == 1)
        and (int_gcd(3, 25) == 1)
        and (dead_b == [(0,)])
        and (live_b == [()])
        and all_dead_zero_in_reps(b1_b, ap_c1b, 3)
        and (sorted(ap_c1b) == sorted([25 * z for z in ap_base3]))
        and (m_c1b == 25 * m_base3)
        and (g_c1b == 25 * g_base3)
    )
    if ok_t2:
        collapse_checks = collapse_checks + 1
    record(
        "DIVISOR_COLLAPSE_6_TO_3",
        ok_t2,
        "M_base=" + str(m_base3) + " M_C1=" + str(m_c1b) + " g_base=" + str(g_base3) + " g_C1=" + str(g_c1b),
    )

    # Suite 3: Downward divisor-chain depth-2 closed form!
    # B0 = <9, 4, 6>, u0 = 9; (x0, y0) = (10, 21); (x1, y1) = (5, 799) -> x1 | x0.
    c0_10 = [10] + b0
    _, m_c0_10, _, _, _, g_c0_10, _ = exact_envelope_gap(c0_10, 0)
    m1_a = 10 * m0 + 21 * m_c0_10
    f1_a = m1_a - 90
    g1_a = 10 * g0 + 21 * g_c0_10
    y1_a = m1_a + 1
    while int_gcd(5, y1_a) != 1:
        y1_a = y1_a + 1
    # Check exact closed form vs tree sum:
    tree_m2 = 50 * m0 + 5 * 21 * m_c0_10 + y1_a * m_c1a
    closed_m2 = 50 * m0 + 5 * 21 * m_c0_10 + (21 * y1_a) * m_base5
    tree_g2 = 50 * g0 + 5 * 21 * g_c0_10 + y1_a * g_c1a
    closed_g2 = 50 * g0 + 5 * 21 * g_c0_10 + (21 * y1_a) * g_base5
    target_g2 = closed_g2
    if negative:
        # Deliberate mutation: perturb closed-form gap by +1.
        target_g2 = closed_g2 + 1
    ok_t3 = (
        (y1_a >= m1_a + 1)
        and (int_gcd(5, y1_a) == 1)
        and (tree_m2 == closed_m2)
        and (tree_g2 == closed_g2)
        and (tree_g2 == target_g2)
        and (m1_a == 10 * 20 + 21 * m_c0_10)
    )
    record(
        "DIVISOR_CHAIN_DEPTH2_CLOSED_FORM",
        ok_t3,
        "M_C0=" + str(m_c0_10) + " M1=" + str(m1_a) + " F1=" + str(f1_a) + " y1=" + str(y1_a) + " M2=" + str(closed_m2) + " g2=" + str(closed_g2) + " parts=" + str(50 * g0) + "+" + str(5 * 21 * g_c0_10) + "+" + str(21 * y1_a * g_base5),
    )

    # Suite 4: Synergistic multi-step dead-block pruning!
    # x0 = 6, x1 = 10, x2 = 4: 4 does NOT divide 6 or 10, yet 4 DOES divide 6*10 = 60.
    # Choose y0 = 5, y1 = 7 (both coprime to 4).
    dead_s4, live_s4 = dead_block_mask([6, 10], [5, 7], 4)
    # Build concrete B2 from B0 = <2, 3> with (6,5) and (10,7), then form C2 = <4, B2>.
    b2_s4 = product_grid(product_grid([2, 3], 6, 5), 10, 7)
    ap_c2_s4 = apery_min([4] + b2_s4, 4)
    zero_ok_s4 = all_dead_zero_in_reps(b2_s4, ap_c2_s4, 4)
    ok_t4 = (
        (not divides(4, 6))
        and (not divides(4, 10))
        and divides(4, 6 * 10)
        and (dead_s4 == [(0, 1)])
        and (live_s4 == [(), (0,), (1,)])
        and zero_ok_s4
    )
    if ok_t4:
        pruning_checks = pruning_checks + 1
    record(
        "SYNERGISTIC_DEAD_BLOCK_6_10_4",
        ok_t4,
        "dead=" + str(dead_s4) + " live=" + str(live_s4) + " Ap=" + str(ap_c2_s4),
    )

    # Suite 5: Partial-factor non-collapse witness!
    # B0 = <2, 3>, x0 = 6, y0 = 5, x1 = 4 -> gcd(6, 4) = 2 (strictly between 1 and 4).
    # Naive collapse y0 * <4, B0> has Ap(y0 * <4,2,3>; 4) = [0, 15, 10, 25], M = 25.
    # True C1 = <4, B1> has generator 6*2 = 12 (dead), 6*3 = 18 == 2 (mod 4) (live!), 5*2 = 10, 5*3 = 15.
    # Also test x0 = 6, y0 = 11, x1 = 4 where 18 < 22 = 11*2 strictly improves Ap(C1; 4)[2]!
    b0_s5 = [2, 3]
    b1_s5 = product_grid(b0_s5, 6, 11)
    ap_c1_s5 = apery_min([4] + b1_s5, 4)
    ap_naive_raw = [11 * z for z in apery_min([4] + b0_s5, 4)]
    ap_naive_s5 = sorted(ap_naive_raw)
    dead_s5, live_s5 = dead_block_mask([6], [11], 4)
    ok_t5 = (
        (int_gcd(6, 4) == 2)
        and (not divides(4, 6))
        and (int_gcd(4, 11) == 1)
        and (dead_s5 == [])
        and (live_s5 == [(), (0,)])
        and (sorted(ap_c1_s5) != ap_naive_s5)
        and (max(ap_c1_s5) < max(ap_naive_s5))
        and (ap_c1_s5[2] == 18)
        and (ap_naive_raw[2] == 22)
        and (ap_c1_s5[3] == 51)
        and (ap_naive_raw[1] == 55)
    )
    if ok_t5:
        pruning_checks = pruning_checks + 1
    record(
        "PARTIAL_FACTOR_NON_COLLAPSE",
        ok_t5,
        "gcd=2 Ap_true=" + str(ap_c1_s5) + " Ap_naive=" + str(ap_naive_s5) + " M_true=" + str(max(ap_c1_s5)) + " M_naive=" + str(max(ap_naive_s5)),
    )

    print(
        "SUMMARY PASSED="
        + str(passed)
        + " FAILED="
        + str(failed)
        + " COLLAPSE_CHECKS="
        + str(collapse_checks)
        + " PRUNING_CHECKS="
        + str(pruning_checks)
    )
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
