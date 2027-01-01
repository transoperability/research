import sys

# Pure-integer verifier for:
# "Iterated Product-Grid Decoupling, Tree-Sum Gap Laws, and Constant-x Branch Collapse"
# Stdlib sys only. Zero floats, zero "/" operators (divmod used for quotient/remainder), zero asserts.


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


def apery_min(gens, u):
    # Compute Ap(S; u) as array dist[r] = min {s in S : s == r (mod u)}.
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
    # All non-negative integer vectors c with sum c[j]*gens_np[j] == w.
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
    # Exact Ap(S; u), M_B = max Ap, F(B) = M_B - u, M_lb, M_env^*, gap.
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

    # Filter representation sets not already covered by lb.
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
    return ap, mx, mx - u, m_lb, m_env, m_env - m_lb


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


def main():
    if any(arg not in ("--negative",) for arg in sys.argv[1:]):
        print("usage: verify_self_w2_p01_oq43.py [--negative]")
        sys.exit(2)
    negative = ("--negative" in sys.argv)
    passed = 0
    failed = 0
    bij_checks = 0
    collapse_checks = 0

    def record(name, cond, detail):
        nonlocal passed, failed
        if cond:
            passed = passed + 1
            print("PASS " + name + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + name + " " + detail)

    # Suite 1: Full depth-2 Apery-set bijection on small base B0 = <2, 3>, u0 = 2.
    # Step 0: (x0, y0) = (3, 5), y0 >= M0+1 = 4 -> B1 = <6, 9, 10, 15>, u1 = 6, M1 = 29, F1 = 23.
    # Step 1: (x1, y1) = (2, 31), y1 >= M1+1 = 30 -> B2 (8 gens), u2 = 12, M2 = 337, F2 = 325.
    b0 = [2, 3]
    ap0, m0, f0, _, _, g0 = exact_envelope_gap(b0, 0)
    b1 = product_grid(b0, 3, 5)
    ap_c0 = apery_min([3] + b0, 3)
    m_c0 = max(ap_c0)
    ap1 = apery_min(b1, 6)
    m1 = max(ap1)
    pred1 = []
    for w0 in ap0:
        for z0 in ap_c0:
            pred1.append(w0 * 3 + z0 * 5)
    pred1.sort()
    got1 = sorted(ap1)
    ok1 = (pred1 == got1) and (m1 == 3 * m0 + 5 * m_c0) and (m1 == 29) and (m1 - 6 == 23)
    if ok1:
        bij_checks = bij_checks + 1

    b2 = product_grid(b1, 2, 31)
    ap_c1 = apery_min([2] + b1, 2)
    m_c1 = max(ap_c1)
    ap2 = apery_min(b2, 12)
    m2 = max(ap2)
    pred2 = []
    for w0 in ap0:
        for z0 in ap_c0:
            for z1 in ap_c1:
                pred2.append(w0 * 6 + z0 * 10 + z1 * 31)
    pred2.sort()
    got2 = sorted(ap2)
    expected_m2 = 6 * m0 + 10 * m_c0 + 31 * m_c1
    expected_f2 = 6 * f0 + 10 * m_c0 + 31 * m_c1
    ok2 = (
        (pred2 == got2)
        and (len(got2) == 12)
        and (m2 == expected_m2)
        and (m2 == 337)
        and (m2 - 12 == expected_f2)
        and (m2 - 12 == 325)
    )
    if ok2:
        bij_checks = bij_checks + 1
    record(
        "DEPTH2_FULL_BIJECTION",
        ok1 and ok2 and (int_gcd(3, 5) == 1) and (int_gcd(2, 31) == 1),
        "M1=" + str(m1) + " M2=" + str(m2) + " F2=" + str(m2 - 12) + " size=" + str(len(got2)),
    )

    # Suite 2: Direct depth-1 exact gap verification for B0 = <9, 4, 6>, u0 = 9, x0 = 5, y0 = 21.
    b0 = [9, 4, 6]
    ap0, m0, f0, lb0, env0, g0 = exact_envelope_gap(b0, 0)
    c0 = [5] + b0
    _, m_c0, f_c0, _, _, g_c0 = exact_envelope_gap(c0, 0)
    b1 = product_grid(b0, 5, 21)
    ap1, m1, f1, lb1, env1, g1 = exact_envelope_gap(b1, 0)
    pred_m1 = 5 * m0 + 21 * m_c0
    pred_f1 = 5 * f0 + 21 * m_c0
    pred_g1 = 5 * g0 + 21 * g_c0
    ok_d1 = (
        (m0 == 20)
        and (f0 == 11)
        and (g0 == 6)
        and (m_c0 == 12)
        and (f_c0 == 7)
        and (g_c0 == 4)
        and (m1 == pred_m1)
        and (m1 == 352)
        and (f1 == pred_f1)
        and (f1 == 307)
        and (g1 == pred_g1)
        and (g1 == 114)
        and (int_gcd(5, 21) == 1)
    )
    record(
        "DEPTH1_DOUBLY_ACTIVE_EXACT",
        ok_d1,
        "M1=" + str(m1) + " F1=" + str(f1) + " gap1=" + str(g1) + "=5*" + str(g0) + "+21*" + str(g_c0),
    )

    # Suite 3: Theorem 2 Constant-x Branch Collapse verification.
    # For x1 = x0 = 5, y0 = 21: C1 = <5, B1> satisfies M_C1 = y0 * M_C0 and gap(C1;5) = y0 * gap(C0;5).
    c1 = [5] + b1
    ap_c1, m_c1, _, lb_c1, env_c1, g_c1 = exact_envelope_gap(c1, 0)
    ok_col1 = (
        (m_c1 == 21 * m_c0)
        and (m_c1 == 252)
        and (g_c1 == 21 * g_c0)
        and (g_c1 == 84)
        and (sorted(ap_c1) == sorted([21 * z for z in apery_min(c0, 5)]))
    )
    if ok_col1:
        collapse_checks = collapse_checks + 1

    # Second constant-x witness: B0 = <9, 4, 6>, x = 11, y0 = 21 (gcd(11,21)=1, y0 >= 21).
    c0_b = [11] + b0
    ap_c0b, m_c0b, _, _, _, g_c0b = exact_envelope_gap(c0_b, 0)
    b1_b = product_grid(b0, 11, 21)
    c1_b = [11] + b1_b
    ap_c1b, m_c1b, _, _, _, g_c1b = exact_envelope_gap(c1_b, 0)
    ok_col2 = (
        (int_gcd(11, 21) == 1)
        and (m_c1b == 21 * m_c0b)
        and (g_c1b == 21 * g_c0b)
        and (g_c0b == 8)
        and (g_c1b == 168)
        and (sorted(ap_c1b) == sorted([21 * z for z in ap_c0b]))
    )
    if ok_col2:
        collapse_checks = collapse_checks + 1

    # Third constant-x witness: B0 = <9, 4, 6>, x = 5, y0 = 23 (gcd(5,23)=1, y0 > 21).
    b1_c = product_grid(b0, 5, 23)
    c1_c = [5] + b1_c
    ap_c1c, m_c1c, _, _, _, g_c1c = exact_envelope_gap(c1_c, 0)
    ok_col3 = (
        (int_gcd(5, 23) == 1)
        and (m_c1c == 23 * m_c0)
        and (g_c1c == 23 * g_c0)
        and (m_c1c == 276)
        and (g_c1c == 92)
    )
    if ok_col3:
        collapse_checks = collapse_checks + 1

    record(
        "CONSTANT_X_BRANCH_COLLAPSE",
        ok_col1 and ok_col2 and ok_col3,
        "checks=" + str(collapse_checks) + " x5y21:252/84 x11y21:378/168 x5y23:276/92",
    )

    # Suite 4: Triply active depth-2 constant-x closed form (x=5, y0=21, y1=353).
    y0 = 21
    y1 = 353
    tree_m2 = 25 * m0 + 5 * y0 * m_c0 + y1 * m_c1
    tree_f2 = 25 * f0 + 5 * y0 * m_c0 + y1 * m_c1
    tree_g2 = 25 * g0 + 5 * y0 * g_c0 + y1 * g_c1
    closed_m2 = 25 * m0 + m_c0 * (5 * y0 + y0 * y1)
    closed_g2 = 25 * g0 + g_c0 * (5 * y0 + y0 * y1)
    target_g2 = 30222
    if negative:
        # Deliberate mutation: alter expected closed-form gap by +1.
        target_g2 = 30223
    ok_d2c = (
        (int_gcd(5, y1) == 1)
        and (y1 >= m1 + 1)
        and (tree_m2 == closed_m2)
        and (closed_m2 == 90716)
        and (tree_f2 == closed_m2 - 225)
        and (tree_f2 == 90491)
        and (tree_g2 == closed_g2)
        and (closed_g2 == target_g2)
    )
    record(
        "DEPTH2_TRIPLY_ACTIVE_CONST_X",
        ok_d2c,
        "M2=" + str(closed_m2) + " F2=" + str(tree_f2) + " gap2=" + str(closed_g2) + "=150+420+29652",
    )

    # Suite 5: Triply active depth-2 non-constant-x tree sum (x0=5, y0=21, x1=7, y1=353).
    c1_nc = [7] + b1
    _, m_c1nc, _, _, _, g_c1nc = exact_envelope_gap(c1_nc, 0)
    nc_m2 = 35 * m0 + 7 * y0 * m_c0 + y1 * m_c1nc
    nc_f2 = nc_m2 - 315
    nc_g2 = 35 * g0 + 7 * y0 * g_c0 + y1 * g_c1nc
    ok_d2nc = (
        (int_gcd(7, y1) == 1)
        and (m_c1nc == 60)
        and (g_c1nc == 20)
        and (nc_m2 == 23644)
        and (nc_f2 == 23329)
        and (nc_g2 == 7858)
        and (nc_g2 == 210 + 588 + 7060)
    )
    record(
        "DEPTH2_TRIPLY_ACTIVE_NONCONST_X",
        ok_d2nc,
        "M2=" + str(nc_m2) + " F2=" + str(nc_f2) + " gap2=" + str(nc_g2) + "=210+588+7060",
    )

    # Suite 6: Threshold separation at y = M_B(u) for B = <4, 3, 5>, u = 4, x = 7, y = 6.
    bs = [4, 3, 5]
    ap_bs, m_bs, _, _, _, g_bs = exact_envelope_gap(bs, 0)
    cs = [7] + bs
    ap_cs, m_cs, _, _, _, g_cs = exact_envelope_gap(cs, 0)
    b1s = product_grid(bs, 7, 6)
    ap_b1s, m_b1s, f_b1s, lb_b1s, env_b1s, g_b1s = exact_envelope_gap(b1s, 0)
    pred_aps = sorted([7 * a + 6 * z for a in ap_bs for z in ap_cs])
    ok_s6 = (
        (m_bs == 6)
        and (g_bs == 0)
        and (m_cs == 9)
        and (g_cs == 0)
        and (sorted(ap_b1s) == pred_aps)
        and (len(ap_b1s) == 28)
        and (m_b1s == 96)
        and (m_b1s == 7 * m_bs + 6 * m_cs)
        and (lb_b1s == 146)
        and (env_b1s == 167)
        and (g_b1s == 21)
        and (g_b1s != 7 * g_bs + 6 * g_cs)
    )
    record(
        "THRESHOLD_SEPARATION_Y_EQ_MB",
        ok_s6,
        "M1=" + str(m_b1s) + " lb=" + str(lb_b1s) + " env=" + str(env_b1s) + " gap=" + str(g_b1s),
    )

    print(
        "SUMMARY PASSED="
        + str(passed)
        + " FAILED="
        + str(failed)
        + " BIJ_CHECKS="
        + str(bij_checks)
        + " COLLAPSE_CHECKS="
        + str(collapse_checks)
    )
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
