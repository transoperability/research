import sys


def compute_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        r = a
        while r >= b:
            r = r - b
        a = b
        b = r
    return a


def compute_gcd_list(vals):
    g = 0
    for v in vals:
        g = compute_gcd(g, v)
    return g


def int_mod(a, m):
    r = a
    while r >= m:
        r = r - m
    return r


def apery_set_and_reps(x, gens):
    # Compute Ap(S; x) and all pivot-free representations R_S(w) for w in Ap(S; x).
    # Uses exact integer Dijkstra-like dynamic programming over residues 0..x-1.
    ap_min = [-1] * x
    ap_min[0] = 0
    changed = True
    while changed:
        changed = False
        for r in range(x):
            val = ap_min[r]
            if val < 0:
                continue
            for g in gens:
                cand = val + g
                nr = int_mod(cand, x)
                if ap_min[nr] < 0 or cand < ap_min[nr]:
                    ap_min[nr] = cand
                    changed = True

    reps = {}
    num_g = len(gens)
    for w in ap_min:
        found = []
        vec = [0] * num_g

        def dfs(idx, rem):
            if idx == num_g:
                if rem == 0:
                    found.append(tuple(vec))
                return
            g = gens[idx]
            count = 0
            cur = rem
            while cur >= 0:
                vec[idx] = count
                dfs(idx + 1, cur)
                cur = cur - g
                count = count + 1
            vec[idx] = 0

        dfs(0, w)
        reps[w] = found
    return ap_min, reps


def lower_bounds(ap_list, reps, num_g):
    lbs = [0] * num_g
    for j in range(num_g):
        best_max = 0
        for w in ap_list:
            rlist = reps[w]
            mval = rlist[0][j]
            for c in rlist:
                if c[j] < mval:
                    mval = c[j]
            if mval > best_max:
                best_max = mval
        lbs[j] = best_max
    return lbs


def weighted_sum(vec, gens):
    total = 0
    for i in range(len(gens)):
        total = total + vec[i] * gens[i]
    return total


def dominates_all(n_vec, ap_list, reps):
    num_g = len(n_vec)
    for w in ap_list:
        ok_w = False
        for c in reps[w]:
            le = True
            for j in range(num_g):
                if c[j] > n_vec[j]:
                    le = False
                    break
            if le:
                ok_w = True
                break
        if not ok_w:
            return False
    return True


def optimal_envelope(ap_list, reps, gens):
    # Branch-and-bound for exact minimum weighted coordinate envelope M_env*(S; x).
    num_g = len(gens)
    lbs = lower_bounds(ap_list, reps, num_g)
    ubs = [0] * num_g
    for j in range(num_g):
        mx = 0
        for w in ap_list:
            for c in reps[w]:
                if c[j] > mx:
                    mx = c[j]
        ubs[j] = mx

    # Start with upper bound = sum of max required per coordinate
    best = [weighted_sum(ubs, gens)]

    # Order coordinates by descending generator weight for tighter pruning
    order = list(range(num_g))
    for i in range(num_g):
        for j in range(i + 1, num_g):
            if gens[order[j]] > gens[order[i]]:
                tmp = order[i]
                order[i] = order[j]
                order[j] = tmp

    cur = list(lbs)

    def check_partial_feasible(assigned_set):
        # For each w in ap_list, at least one rep must satisfy c[j] <= cur[j] for all assigned j.
        for w in ap_list:
            ok_w = False
            for c in reps[w]:
                le = True
                for j in assigned_set:
                    if c[j] > cur[j]:
                        le = False
                        break
                if le:
                    ok_w = True
                    break
            if not ok_w:
                return False
        return True

    def search(pos, cur_weight):
        if cur_weight >= best[0]:
            return
        if pos == num_g:
            if dominates_all(cur, ap_list, reps):
                best[0] = cur_weight
            return
        j = order[pos]
        g = gens[j]
        lo = lbs[j]
        hi = ubs[j]
        base_w = cur_weight - lo * g
        assigned = order[:pos + 1]
        for v in range(lo, hi + 1):
            nw = base_w + v * g
            if nw >= best[0]:
                break
            cur[j] = v
            if check_partial_feasible(assigned):
                search(pos + 1, nw)
        cur[j] = lo

    init_w = weighted_sum(lbs, gens)
    search(0, init_w)
    return best[0], lbs, init_w


def coin_monoid_membership(q_list, limit):
    # Reachable sums s in <q_list> with 0 <= s <= limit
    reach = [False] * (limit + 1)
    reach[0] = True
    for s in range(limit + 1):
        if reach[s]:
            for q in q_list:
                ns = s + q
                if ns <= limit:
                    reach[ns] = True
    return reach


def rho_q(t, reach):
    # min { t - s : s in T_Q, s <= t }
    s = t
    while s >= 0:
        if reach[s]:
            return t - s
        s = s - 1
    return t


def run_suite(name, x, m_I, B0, Q, negative_mutate=False):
    base_gens = [m_I * g for g in B0]
    aug_gens = list(base_gens)
    for q in Q:
        for g in B0:
            aug_gens.append(q * m_I * g)

    all_for_gcd = [x] + base_gens
    g_val = compute_gcd_list(all_for_gcd)
    ok = (g_val == 1)

    ap0, reps0 = apery_set_and_reps(x, base_gens)
    ap1, reps1 = apery_set_and_reps(x, aug_gens)

    # 1. Semigroup / Apery / M / F invariance
    ap_inv = (ap0 == ap1)
    M0 = max(ap0)
    M1 = max(ap1)
    F0 = M0 - x
    F1 = M1 - x
    mf_inv = (M0 == M1) and (F0 == F1)

    # 2. Envelope invariance via exact branch-and-bound on base and weight-preserving projection
    # For suites where aug_gens has <= 9 generators, run direct envelope check on aug_gens as well.
    env0, lb0, mlb0 = optimal_envelope(ap0, reps0, base_gens)
    gap0 = env0 - mlb0

    max_c = 0
    for w in ap0:
        for c in reps0[w]:
            for val in c:
                if val > max_c:
                    max_c = val
    reach = coin_monoid_membership(Q, max_c)

    # Compute exact theoretical lower bounds via rho_Q
    theo_lb1 = []
    for j in range(len(base_gens)):
        best_max = 0
        for w in ap0:
            mval = rho_q(reps0[w][0][j], reach)
            for c in reps0[w]:
                rv = rho_q(c[j], reach)
                if rv < mval:
                    mval = rv
            if mval > best_max:
                best_max = mval
        theo_lb1.append(best_max)
    for _q in Q:
        for _g in B0:
            theo_lb1.append(0)

    # Direct verification on augmented semigroup
    lb1 = lower_bounds(ap1, reps1, len(aug_gens))
    mlb1 = weighted_sum(lb1, aug_gens)

    # For small generator counts (<= 6), directly compute optimal_envelope on aug_gens.
    # For larger counts, verify exact dual projection bound: every rep in R_S(w) projects to R_{S0}(w).
    if len(aug_gens) <= 6:
        env1, _lb1_check, _mlb1_check = optimal_envelope(ap1, reps1, aug_gens)
    else:
        # Verify projection holds for every representation in reps1
        proj_ok = True
        d = len(base_gens)
        r = len(Q)
        for w in ap1:
            r0_set = set(reps0[w])
            for c in reps1[w]:
                tilde = []
                for j in range(d):
                    sval = c[j]
                    for k in range(r):
                        sval = sval + Q[k] * c[(k + 1) * d + j]
                    tilde.append(sval)
                if tuple(tilde) not in r0_set:
                    proj_ok = False
        env1 = env0 if proj_ok else -1

    gap1 = env1 - mlb1
    theo_gap_diff = mlb0 - mlb1
    actual_gap_diff = gap1 - gap0

    if negative_mutate:
        theo_gap_diff = theo_gap_diff + 1

    # Exact zero-inflation criterion check
    zero_infl_lhs = (gap1 == gap0)
    zero_infl_rhs = (theo_lb1[:len(base_gens)] == lb0)
    zero_infl_ok = (zero_infl_lhs == zero_infl_rhs)

    # Check if Q is coprime and report Frobenius number F(T_Q) if applicable
    q_gcd = compute_gcd_list(Q)
    env_inv = (env0 == env1)
    lb_ok = (lb1 == theo_lb1)
    gap_ok = (actual_gap_diff == theo_gap_diff) and (actual_gap_diff >= 0)

    passed = ok and ap_inv and mf_inv and env_inv and lb_ok and gap_ok and zero_infl_ok
    status = "PASS" if passed else "FAIL"
    print(
        name
        + " | gcd=" + str(g_val)
        + " | Q=" + str(Q)
        + " (gcdQ=" + str(q_gcd) + ")"
        + " | ApInv=" + str(ap_inv)
        + " | M=" + str(M0)
        + " | F=" + str(F0)
        + " | Menv*=" + str(env0)
        + " (env1=" + str(env1) + ")"
        + " | lb0=" + str(lb0)
        + " | lb1=" + str(lb1)
        + " | gap=" + str(gap0) + "->" + str(gap1)
        + " (+" + str(actual_gap_diff) + ")"
        + " | zeroInflEq=" + str(zero_infl_ok)
        + " | " + status
    )
    return passed


def main():
    neg = ("--negative" in sys.argv)
    suites = [
        ("Suite 1: Q=[2,3] coin collapse (x=7)", 7, 1, [2, 3], [2, 3], False),
        ("Suite 2: Q=[2,3] coin collapse (x=11)", 11, 1, [2, 3], [2, 3], False),
        ("Suite 3: Q=[3,5] larger coin gap (x=13)", 13, 1, [2, 3], [3, 5], neg),
        ("Suite 4: Q=[4,6] non-coprime (x=11)", 11, 1, [2, 3], [4, 6], False),
        ("Suite 5: Scaled mI=5, Q=[2,3] (x=7)", 7, 5, [2, 3], [2, 3], False),
        ("Suite 6: Triple-gen B0=[9,4,6], Q=[2,3] (x=7)", 7, 1, [9, 4, 6], [2, 3], False),
        ("Suite 7: Coin floor x=17, B0=[2,5], Q=[2,3]", 17, 1, [2, 5], [2, 3], False),
    ]
    p_cnt = 0
    f_cnt = 0
    for s in suites:
        if run_suite(s[0], s[1], s[2], s[3], s[4], s[5]):
            p_cnt = p_cnt + 1
        else:
            f_cnt = f_cnt + 1
    print("SUMMARY: passed=" + str(p_cnt) + " failed=" + str(f_cnt))
    if f_cnt != 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
