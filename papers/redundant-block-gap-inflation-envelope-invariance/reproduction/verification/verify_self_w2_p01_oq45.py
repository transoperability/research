import sys

# Strict pure-integer verifier for:
# "Redundant-Block Gap Inflation and Envelope Invariance in Residual Product Grids"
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
    return ap, mx, mx - u, lb, m_lb, m_env, m_env - m_lb, rep_sets


def main():
    negative = ("--negative" in sys.argv)
    passed = 0
    failed = 0
    invariance_checks = 0
    inflation_checks = 0

    def record(name, cond, detail):
        nonlocal passed, failed
        if cond:
            passed = passed + 1
            print("PASS " + name + " " + detail)
        else:
            failed = failed + 1
            print("FAIL " + name + " " + detail)

    # Suite 1: Base semigroup S0 = <7, 2, 3> with redundant scaled block q = 2 -> S = <7, 2, 3, 4, 6>.
    # Expect: Ap, M, F, M_env^* identical; lb drops according to c_g mod 2; gap strictly inflates!
    s0 = [7, 2, 3]
    ap0, m0, f0, lb0, mlb0, env0, g0, rs0 = exact_envelope_gap(s0, 0)
    s1 = [7, 2, 3, 4, 6]
    ap1, m1, f1, lb1, mlb1, env1, g1, _ = exact_envelope_gap(s1, 0)

    # Predicted lb in S1 via c_g mod q formula (q = 2):
    pred_lb1 = [0, 0, 0, 0]
    j = 0
    while j < 2:
        mx_r = 0
        for rs in rs0:
            mn_r = mod_nonneg(rs[0][j], 2)
            t = 1
            while t < len(rs):
                val = mod_nonneg(rs[t][j], 2)
                if val < mn_r:
                    mn_r = val
                t = t + 1
            if mn_r > mx_r:
                mx_r = mn_r
        pred_lb1[j] = mx_r
        j = j + 1

    ok1 = (
        (ap0 == ap1)
        and (m0 == m1)
        and (f0 == f1)
        and (env0 == env1)
        and (lb1 == pred_lb1)
        and (g1 > g0)
        and (g1 - g0 == mlb0 - mlb1)
    )
    if ok1:
        invariance_checks = invariance_checks + 1
        inflation_checks = inflation_checks + 1
    record(
        "REDUNDANT_BLOCK_Q2_S7",
        ok1,
        "lb0=" + str(lb0) + " lb1=" + str(lb1) + " env=" + str(env0) + " g0=" + str(g0) + " g1=" + str(g1) + " dg=" + str(g1 - g0),
    )

    # Suite 2: Larger pivot S0 = <11, 2, 3> with q = 2 -> S = <11, 2, 3, 4, 6>.
    s0_b = [11, 2, 3]
    ap0b, m0b, f0b, lb0b, mlb0b, env0b, g0b, rs0b = exact_envelope_gap(s0_b, 0)
    s1_b = [11, 2, 3, 4, 6]
    ap1b, m1b, f1b, lb1b, mlb1b, env1b, g1b, _ = exact_envelope_gap(s1_b, 0)
    pred_lb1b = [0, 0, 0, 0]
    j = 0
    while j < 2:
        mx_r = 0
        for rs in rs0b:
            mn_r = mod_nonneg(rs[0][j], 2)
            t = 1
            while t < len(rs):
                val = mod_nonneg(rs[t][j], 2)
                if val < mn_r:
                    mn_r = val
                t = t + 1
            if mn_r > mx_r:
                mx_r = mn_r
        pred_lb1b[j] = mx_r
        j = j + 1
    ok2 = (
        (ap0b == ap1b)
        and (m0b == m1b)
        and (env0b == env1b)
        and (lb1b == pred_lb1b)
        and (g1b > g0b)
        and (g1b - g0b == mlb0b - mlb1b)
    )
    if ok2:
        invariance_checks = invariance_checks + 1
        inflation_checks = inflation_checks + 1
    record(
        "REDUNDANT_BLOCK_Q2_S11",
        ok2,
        "lb0=" + str(lb0b) + " lb1=" + str(lb1b) + " env=" + str(env0b) + " g0=" + str(g0b) + " g1=" + str(g1b) + " dg=" + str(g1b - g0b),
    )

    # Suite 3: Scaling by m_I = 5 on S0 = <7, 2, 3>, q = 3 -> S = <7, 10, 15, 30, 45>.
    s0_c = [7, 10, 15]
    ap0c, m0c, f0c, lb0c, mlb0c, env0c, g0c, rs0c = exact_envelope_gap(s0_c, 0)
    s1_c = [7, 10, 15, 30, 45]
    ap1c, m1c, f1c, lb1c, mlb1c, env1c, g1c, _ = exact_envelope_gap(s1_c, 0)
    target_dg = mlb0c - mlb1c
    if negative:
        # Deliberate mutation: alter expected gap inflation by +1.
        target_dg = target_dg + 1
    ok3 = (
        (int_gcd(7, 5) == 1)
        and (ap0c == ap1c)
        and (m0c == m1c)
        and (env0c == env1c)
        and (env0c == 5 * env0)
        and (g1c - g0c == target_dg)
    )
    if ok3:
        invariance_checks = invariance_checks + 1
    record(
        "SCALED_REDUNDANT_Q3_M5",
        ok3,
        "lb0=" + str(lb0c) + " lb1=" + str(lb1c) + " env=" + str(env0c) + " g0=" + str(g0c) + " g1=" + str(g1c) + " dg=" + str(g1c - g0c),
    )

    # Suite 4: Zero-inflation regime (q exceeds max lb_0): S0 = <7, 2, 3>, q = 4 -> S = <7, 2, 3, 8, 12>.
    # Expect: lb_1 = [lb_0, 0, 0], so gap inflation is identically 0!
    s1_d = [7, 2, 3, 8, 12]
    ap1d, m1d, f1d, lb1d, mlb1d, env1d, g1d, _ = exact_envelope_gap(s1_d, 0)
    ok4 = (
        (ap0 == ap1d)
        and (m0 == m1d)
        and (env0 == env1d)
        and (lb1d[0] == lb0[0])
        and (lb1d[1] == lb0[1])
        and (lb1d[2] == 0)
        and (lb1d[3] == 0)
        and (g1d == g0)
    )
    if ok4:
        inflation_checks = inflation_checks + 1
    record(
        "ZERO_INFLATION_LARGE_Q4",
        ok4,
        "lb0=" + str(lb0) + " lb1=" + str(lb1d) + " g0=" + str(g0) + " g1=" + str(g1d),
    )

    # Suite 5: Branch semigroup realization!
    # B0 = <2, 3>, (x0, y0) = (6, 3) -> WAIT: need coprime (x0, y0)!
    # Take B0 = <2, 3>, (x0, y0) = (10, 5)? No, coprime!
    # For a real decoupled product grid, m_{0} = x0 and m_empty = y0 with gcd(x0, y0)=1.
    # Take depth 2: x0 = 4, y0 = 3, x1 = 6, y1 = 5, x2 = 7 (all coprime to each other except via m_I? Wait: m_I = x^I y^{~I}).
    # If x0 = 2 * y0? No, gcd(x0, y0)=1, so m_0/m_empty = x0/y0 cannot be an integer.
    # Instead, test exact residual multi-block invariant on <x, m_I G_0, m_J G_0> with m_I = 5, m_J = 10, x = 7, B0 = <9, 4, 6>!
    b0 = [9, 4, 6]
    s0_e = [7, 5 * 9, 5 * 4, 5 * 6]
    ap0e, m0e, f0e, lb0e, mlb0e, env0e, g0e, _ = exact_envelope_gap(s0_e, 0)
    s1_e = [7, 5 * 9, 5 * 4, 5 * 6, 10 * 9, 10 * 4, 10 * 6]
    ap1e, m1e, f1e, lb1e, mlb1e, env1e, g1e, _ = exact_envelope_gap(s1_e, 0)
    ok5 = (
        (ap0e == ap1e)
        and (m0e == m1e)
        and (env0e == env1e)
        and (g1e >= g0e)
        and (g1e - g0e == mlb0e - mlb1e)
    )
    if ok5:
        invariance_checks = invariance_checks + 1
    record(
        "TRIPLE_GEN_REDUNDANT_M5_M10",
        ok5,
        "lb0=" + str(lb0e) + " lb1=" + str(lb1e) + " env=" + str(env0e) + " g0=" + str(g0e) + " g1=" + str(g1e) + " dg=" + str(g1e - g0e),
    )

    print(
        "SUMMARY PASSED="
        + str(passed)
        + " FAILED="
        + str(failed)
        + " INVARIANCE_CHECKS="
        + str(invariance_checks)
        + " INFLATION_CHECKS="
        + str(inflation_checks)
    )
    if failed != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
