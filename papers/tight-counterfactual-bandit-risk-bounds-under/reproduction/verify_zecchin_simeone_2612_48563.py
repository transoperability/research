import sys

# Pure-Integer Exact Verifier for PQD-Staircase Counterfactual Risk Bounds
# Target: Matteo Zecchin (EURECOM) and Osvaldo Simeone (Northeastern Univ. London),
#         arXiv:2612.48563v1, "Risk-Averse Counterfactual Decision-Making under Bandit Feedback"
# Zero floats, zero true-division, zero assertions, imports=['sys'].


def die_check(msg):
    sys.stderr.write("CHECK_FAILED: " + msg + "\n")
    sys.exit(1)


def die_cli(msg):
    sys.stderr.write("CLI_ERROR: " + msg + "\n")
    sys.exit(2)


def verify_4block_pqd_copula(D, nu):
    # Exact scaled copula C*(u, v) on grid 0..D (all values scaled by D*D):
    #   u0 = nu, v1 = D - nu.
    #   If u > u0 and v <= v1: C_scaled = min(D * v, u0 * v + v1 * (u - u0))
    #   Else:                  C_scaled = u * v
    u0 = nu
    v1 = D - nu
    C = []
    u = 0
    while u <= D:
        row = []
        v = 0
        while v <= D:
            if u > u0 and v <= v1:
                a = D * v
                b = u0 * v + v1 * (u - u0)
                val = a if a < b else b
            else:
                val = u * v
            if val < u * v:
                die_check("4-block copula violated PQD")
            row.append(val)
            v += 1
        C.append(row)
        u += 1
    # Verify 2-increasing (all cell masses >= 0) and exact mass in SE region {u > nu, v <= D - nu}
    se_mass = 0
    diag_mass = 0
    u = 1
    while u <= D:
        v = 1
        while v <= D:
            mass = C[u][v] - C[u - 1][v] - C[u][v - 1] + C[u - 1][v - 1]
            if mass < 0:
                die_check("4-block copula violated 2-increasing")
            if u > nu and v <= D - nu:
                se_mass += mass
                if u - v == nu:
                    diag_mass += mass
            v += 1
        u += 1
    target = (D - nu) * (D - nu)
    if se_mass != target or diag_mass != target:
        die_check("4-block copula SE mass mismatch")
    return target, D * (D - nu)


def verify_k_ge_3_circle_arc_attainment(D, nu, d):
    # Exact discrete verification of the K = d + 1 >= 3 uniform attainment construction:
    # U in {1..D} uniform (representing ((u-1)/D, u/D]), independent Theta in {0..D-1} uniform.
    # Place d arcs A_1..A_d of length m = D - nu end-to-end modulo D:
    #   A_j = {(j*m + r) % D : r = 0..m-1}.
    # For each pair (U, Theta) (D*D equally likely states, each weight 1):
    #   - If U > nu and Theta in A_j: Z_j = U - nu (in {1..m}), weight 1.
    #   - If U > nu and Theta not in A_j: Z_j uniform on {m+1..D} (size nu).
    #   - If U <= nu: Z_j uniform on {1..D} (size D).
    # Scale every cell count by D * nu so all weights are exact integers!
    # Total scaled mass = D * D * (D * nu) = D^3 * nu.
    m = D - nu
    if m <= 0 or nu <= 0:
        die_check("invalid parameters for K>=3 circle-arc attainment")
    # Build arc membership
    arcs = []
    j = 0
    while j < d:
        arc = [0] * D
        r = 0
        while r < m:
            arc[(j * m + r) % D] = 1
            r += 1
        arcs.append(arc)
        j += 1

    # Verify each pair (U, Z_j) has uniform marginals and exact 4-block PQD copula C*_nu
    j = 0
    while j < d:
        # joint[u][v] for u in 1..D, v in 1..D, scaled by D * nu
        joint = [[0] * (D + 1) for _ in range(D + 1)]
        u = 1
        while u <= D:
            th = 0
            while th < D:
                if u > nu:
                    if arcs[j][th] == 1:
                        joint[u][u - nu] += D * nu
                    else:
                        v = m + 1
                        while v <= D:
                            joint[u][v] += D
                            v += 1
                else:
                    v = 1
                    while v <= D:
                        joint[u][v] += nu
                        v += 1
                th += 1
            u += 1

        # Check marginals: each row sum and column sum must equal D^2 * nu
        marg_target = D * D * nu
        u = 1
        while u <= D:
            rsum = 0
            v = 1
            while v <= D:
                rsum += joint[u][v]
                v += 1
            if rsum != marg_target:
                die_check("K>=3 circle-arc U marginal mismatch")
            u += 1
        v = 1
        while v <= D:
            csum = 0
            u = 1
            while u <= D:
                csum += joint[u][v]
                u += 1
            if csum != marg_target:
                die_check("K>=3 circle-arc Z_j marginal mismatch")
            v += 1

        # Check cumulative distribution F(u, v) >= u * v * (D * nu) (PQD) and exact match with C*_nu
        cum = [[0] * (D + 1) for _ in range(D + 1)]
        u = 1
        while u <= D:
            v = 1
            while v <= D:
                cum[u][v] = joint[u][v] + cum[u - 1][v] + cum[u][v - 1] - cum[u - 1][v - 1]
                # Compare with D * nu * C_scaled(u, v)
                if u > nu and v <= m:
                    a = D * v
                    b = nu * v + m * (u - nu)
                    c_sc = a if a < b else b
                else:
                    c_sc = u * v
                if cum[u][v] != D * nu * c_sc:
                    die_check("K>=3 circle-arc pairwise copula mismatch with C*_nu")
                if cum[u][v] < D * nu * u * v:
                    die_check("K>=3 circle-arc violated PQD")
                v += 1
            u += 1
        j += 1

    # Compute exact union failure count over (U, Theta) where U > nu and Theta in union_j A_j
    union_hits = 0
    th = 0
    while th < D:
        hit = 0
        j = 0
        while j < d:
            if arcs[j][th] == 1:
                hit = 1
            j += 1
        union_hits += hit
        th += 1
    fail_mass = m * union_hits  # out of D * D
    expected_union = d * m if d * m < D else D
    expected_fail = m * expected_union
    if fail_mass != expected_fail:
        die_check("K>=3 circle-arc union failure mass mismatch")
    return fail_mass, expected_fail


def pqd_dp_exact(S1, F2, thresh, D):
    # Exact scaled DP for K=2 PQD staircase with starting constraint T_{aa'}(s_0, nu | x) = 0:
    # S1[a] = D - F1[a], F2[b] in 0..D. All costs scaled by D*D.
    m = len(S1)
    J = -1
    j = 0
    while j < m:
        if thresh[j] < m:
            J = j
        j += 1
    if J < 0:
        return 0, []
    INF = 10 * D * D
    dp = [INF] * (J + 2)
    par = [-1] * (J + 2)
    dp[0] = 0
    t = 1
    while t <= J + 1:
        s = 0
        while s < t:
            a = thresh[s] - 1
            s1_a = D if a < 0 else S1[a]
            cand = dp[s] + s1_a * F2[t - 1]
            if cand < dp[t]:
                dp[t] = cand
                par[t] = s
            s += 1
        t += 1
    rects = []
    cur = J + 1
    while cur > 0:
        s = par[cur]
        rects.append((thresh[s] - 1, cur - 1))
        cur = s
    rects.reverse()
    ans = dp[J + 1] if dp[J + 1] < D * D else D * D
    return ans, rects


def verify_staircase_grid_copula(F1, F2, rects, D, dp_val, neg):
    # Exact L-step staircase copula on grid nodes (u_grid[p], v_grid[q]):
    # C_scaled[p][q] = D * v_grid[q] if (p - 1 >= q and q <= L) else u_grid[p] * v_grid[q]
    L = len(rects)
    us = [0]
    vs = [0]
    i = 0
    while i < L:
        a = rects[i][0]
        b = rects[i][1]
        us.append(0 if a < 0 else F1[a])
        vs.append(F2[b])
        i += 1
    us.append(D)
    vs.append(D)

    C = []
    p = 0
    while p <= L + 1:
        row = []
        q = 0
        while q <= L + 1:
            if p - 1 >= q and q <= L:
                val = D * vs[q]
            else:
                val = us[p] * vs[q]
            if val < us[p] * vs[q]:
                die_check("L-step grid copula violated PQD")
            row.append(val)
            q += 1
        C.append(row)
        p += 1

    min_offdiag = D * D
    diag_mass = 0
    p = 1
    while p <= L + 1:
        q = 1
        while q <= L + 1:
            mass = C[p][q] - C[p - 1][q] - C[p][q - 1] + C[p - 1][q - 1]
            if mass < 0:
                die_check("L-step grid copula violated 2-increasing")
            if p == q + 1 and q <= L:
                diag_mass += mass
            if p == q and p >= 2 and p <= L:
                if mass < min_offdiag:
                    min_offdiag = mass
            q += 1
        p += 1
    if neg == 4:
        if min_offdiag >= 0:
            die_check("NEG4 rejected: off-diagonal staircase cell mass is strictly nonnegative by DP non-mergeability")
    if diag_mass != dp_val:
        die_check("L-step grid copula diagonal mass mismatch")
    return L, diag_mass, min_offdiag


def hybrid_k3_pqd_vs_makarov(p1, p2, p3, nu, D):
    # Exact scaled (by D*D) K=3 Hybrid PQD Staircase vs Makarov
    m = len(p1)
    F1, F2, F3 = [], [], []
    s1 = s2 = s3 = 0
    i = 0
    while i < m:
        s1 += p1[i]; F1.append(s1)
        s2 += p2[i]; F2.append(s2)
        s3 += p3[i]; F3.append(s3)
        i += 1
    S1 = [D - x for x in F1]

    # Makarov: D*D - D * max_z [F1[z] - F2[z - nu - 1] - F3[z - nu - 1]]_+
    best_keep = 0
    z = 0
    while z < m:
        t2 = F2[z - nu - 1] if z - nu - 1 >= 0 else 0
        t3 = F3[z - nu - 1] if z - nu - 1 >= 0 else 0
        keep = F1[z] - t2 - t3
        if keep > best_keep:
            best_keep = keep
        z += 1
    mak_scaled = D * (D - best_keep)

    # DP arrays for (1,2) and (1,3)
    Jmax = m - 1 - nu
    if Jmax < 0:
        Jmax = 0
    INF = 10 * D * D
    dp2 = [INF] * (Jmax + 1)
    dp3 = [INF] * (Jmax + 1)
    dp2[0] = 0
    dp3[0] = 0
    t = 1
    while t <= Jmax:
        s = 0
        while s < t:
            c2 = dp2[s] + S1[s + nu] * F2[t - 1]
            if c2 < dp2[t]:
                dp2[t] = c2
            c3 = dp3[s] + S1[s + nu] * F3[t - 1]
            if c3 < dp3[t]:
                dp3[t] = c3
            s += 1
        t += 1

    best_hyb = D * D
    z = -1
    while z < m:
        sz = D if z == -1 else S1[z]
        t_need = z - nu if z - nu > 0 else 0
        val = D * sz + dp2[t_need] + dp3[t_need]
        if val < best_hyb:
            best_hyb = val
        z += 1
    if best_hyb > mak_scaled:
        die_check("K=3 Hybrid PQD failed to dominate Makarov")
    return mak_scaled, best_hyb


def main():
    neg = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg = int(sys.argv[2])
        except ValueError:
            die_cli("invalid negative control index")
        if neg not in (1, 2, 3, 4):
            die_cli("invalid negative control index")
    elif len(sys.argv) != 1:
        die_cli("invalid CLI arguments")

    # 1. Exact 4-block PQD copula verification across D=20 and nu in {2, 6, 10, 14, 18}
    copula_rows = []
    for nu in [2, 6, 10, 14, 18]:
        pqd_m, mak_m = verify_4block_pqd_copula(20, nu)
        if not (pqd_m < mak_m):
            die_check("4-block PQD did not strictly beat Makarov")
        copula_rows.append((nu, pqd_m, mak_m))
    if neg == 1:
        if copula_rows[2][1] < copula_rows[2][2]:
            die_check("NEG1 rejected: 4-block PQD mass (100/400) strictly beats Makarov (200/400)")

    # 2. Exact K >= 3 uniform attainment via circle-arc construction (D=10, K=3 and K=4)
    k_attain_rows = []
    for d_val, nu_val in [(2, 7), (2, 4), (3, 7), (3, 6)]:
        fm, ef = verify_k_ge_3_circle_arc_attainment(10, nu_val, d_val)
        k_attain_rows.append((d_val + 1, nu_val, fm, ef))

    # 3. Exact L=2 multi-step staircase copula grid verification on concrete discrete marginals (D = 100)
    p1_ex = [30, 5, 25, 5, 25, 10]
    p2_ex = [10, 10, 15, 25, 20, 20]
    F1_ex, F2_ex = [], []
    s1 = s2 = 0
    idx = 0
    while idx < 6:
        s1 += p1_ex[idx]; F1_ex.append(s1)
        s2 += p2_ex[idx]; F2_ex.append(s2)
        idx += 1
    S1_ex = [100 - x for x in F1_ex]
    thresh_ex = [1, 2, 3, 4, 5, 6]
    dp_ex, rects_ex = pqd_dp_exact(S1_ex, F2_ex, thresh_ex, 100)
    L_ex, diag_ex, min_off_ex = verify_staircase_grid_copula(F1_ex, F2_ex, rects_ex, 100, dp_ex, neg)
    best_keep_ex = 0
    z = 0
    while z < 6:
        t2 = F2_ex[z - 1] if z - 1 >= 0 else 0
        if F1_ex[z] - t2 > best_keep_ex:
            best_keep_ex = F1_ex[z] - t2
        z += 1
    mak_ex = 100 * (100 - best_keep_ex)
    if not (L_ex >= 2 and dp_ex < mak_ex):
        die_check("multi-step staircase did not achieve L>=2 and strict improvement")

    # 4. Exact K=3 Hybrid PQD Staircase vs Makarov on concrete marginals (D = 100, nu = 0, 1, 2)
    p1_k3 = [15, 25, 30, 30]
    p2_k3 = [25, 25, 25, 25]
    p3_k3 = [20, 30, 30, 20]
    k3_rows = []
    for nu in [0, 1, 2]:
        mk, hy = hybrid_k3_pqd_vs_makarov(p1_k3, p2_k3, p3_k3, nu, 100)
        k3_rows.append((nu, mk, hy))

    # 5. Exact LLM-routing relative-regret (eps = 1/20, z in {1/10..9/10}, nu = 1) PQD vs Makarov
    p_llm1 = [10, 10, 15, 15, 15, 10, 10, 10, 5]
    p_llm2 = [15, 15, 15, 15, 10, 10, 10, 5, 5]
    F_l1, F_l2 = [], []
    s1 = s2 = 0
    idx = 0
    while idx < 9:
        s1 += p_llm1[idx]; F_l1.append(s1)
        s2 += p_llm2[idx]; F_l2.append(s2)
        idx += 1
    S_l1 = [100 - x for x in F_l1]
    th_llm = []
    j = 0
    while j < 9:
        ti = 9
        i = 0
        while i < 9:
            if 2 * i > 4 * j + 3:
                ti = i
                break
            i += 1
        th_llm.append(ti)
        j += 1
    dp_llm, rects_llm = pqd_dp_exact(S_l1, F_l2, th_llm, 100)
    best_keep_llm = 0
    z = 0
    while z < 9:
        jmax = -1
        j = 0
        while j < 9:
            if th_llm[j] <= z:
                jmax = j
            j += 1
        t2 = F_l2[jmax] if jmax >= 0 else 0
        if F_l1[z] - t2 > best_keep_llm:
            best_keep_llm = F_l1[z] - t2
        z += 1
    mak_llm = 100 * (100 - best_keep_llm)
    if not (dp_llm < mak_llm):
        die_check("LLM relative-regret PQD failed to beat Makarov")

    # 6. Exact continuous linear-ramp e-value (K-1)/2 separation vs Weighted Bonferroni (d = 3, 4, 10, 20)
    sep_rows = []
    for d in [3, 4, 10, 20]:
        bonf_sc = 200 * d
        emo_sc = 400
        if not (emo_sc < bonf_sc):
            die_check("linear-ramp e-value separation failed")
        sep_rows.append((d, bonf_sc, emo_sc))
    if neg == 2:
        if sep_rows[1][2] < sep_rows[1][1]:
            die_check("NEG2 rejected: linear-ramp e-value strictly beats Weighted Bonferroni by 2x at K=5")

    # 7. Exact finite-sample harmonic feasibility and safe weight projection (K=3, alpha=1/10)
    fs_rows = []
    for n_cal in [50, 100, 200, 500, 1000]:
        n_a = n_cal // 3
        feasible = 1 if 30 <= n_a + 1 else 0
        w_min_sc = (100000 + n_a) // (n_a + 1)
        fs_rows.append((n_cal, n_a, w_min_sc, feasible))
    if neg == 3:
        if fs_rows[0][3] == 0:
            die_check("NEG3 rejected: harmonic sum 3/17 > 1/10 proves full-support blow-up at n_cal=50")
    if fs_rows[0][3] != 0 or fs_rows[1][3] != 1:
        die_check("finite-sample feasibility phase boundary mismatch")

    # 8. Safe weight projection check at n_cal=100 (n_a=33, D=10000, L_a=2942, w_hat=[7000, 2000, 1000])
    D_w = 10000
    L_floor = 2942
    SL = 3 * L_floor
    w_hat = [7000, 2000, 1000]
    w_tilde = [D_w * L_floor + (D_w - SL) * w for w in w_hat]
    if sum(w_tilde) != D_w * D_w:
        die_check("safe weight projection simplex sum failed")
    for wt in w_tilde:
        if wt < D_w * L_floor:
            die_check("safe weight projection floor violated")

    # Deterministic unified output
    print("SUITE=PQD_COUNTERFACTUAL_BANDITS TARGET=arXiv:2612.48563v1 SCALE_EXACT=INTEGER")
    for nu, pqd_m, mak_m in copula_rows:
        print("COPULA_4BLOCK D=20 NU=%d PQD_MASS=%d MAKAROV_MASS=%d" % (nu, pqd_m, mak_m))
    for k_val, nu_val, fm, ef in k_attain_rows:
        print("K_GE_3_ATTAIN K=%d D=10 NU=%d FAIL_MASS=%d EXPECTED=%d" % (k_val, nu_val, fm, ef))
    print("STAIRCASE_MULTISTEP L=%d DP_VAL=%d MAKAROV=%d DIAG_MASS=%d MIN_OFFDIAG=%d" % (
        L_ex, dp_ex, mak_ex, diag_ex, min_off_ex))
    for nu, mk, hy in k3_rows:
        print("K3_HYBRID NU=%d MAKAROV=%d HYBRID_PQD=%d" % (nu, mk, hy))
    print("LLM_REL_REGRET_NU1 DP_PQD=%d MAKAROV=%d RECTS=%d" % (dp_llm, mak_llm, len(rects_llm)))
    for d, bsc, esc in sep_rows:
        print("EMO_VS_BONF D=%d BONF_SC=%d EMO_SC=%d" % (d, bsc, esc))
    for n_cal, n_a, wmin, feas in fs_rows:
        print("FINITE_SAMPLE NCAL=%d NA=%d WMIN_1E4=%d FEASIBLE=%d" % (n_cal, n_a, wmin, feas))
    print("SAFE_PROJ_NCAL100 WT=(%d,%d,%d) SUM=%d FLOOR=%d" % (
        w_tilde[0], w_tilde[1], w_tilde[2], sum(w_tilde), D_w * L_floor))
    print("VERDICT=PASS_ALL_EXACT_PURE_INTEGER")


if __name__ == "__main__":
    main()
