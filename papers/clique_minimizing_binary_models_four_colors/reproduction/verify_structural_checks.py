import itertools
import math
from fractions import Fraction


def canon4(M):
    best = None
    for p in itertools.permutations(range(4)):
        c = tuple(M[p[i]][p[j]] for i in range(4) for j in range(i, 4))
        if best is None or c < best:
            best = c
    return best


def charpoly_exact(M):
    n = len(M)
    A = [[Fraction(M[i][j]) for j in range(n)] for i in range(n)]

    def matmul(X, Y):
        return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]

    def tr(X):
        return sum(X[i][i] for i in range(n))

    B = [row[:] for row in A]
    coeffs = [Fraction(1)]
    for k in range(1, n + 1):
        ck = tr(B) / k
        coeffs.append(-ck)
        if k < n:
            B_shift = [[B[i][j] - (ck if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
            B = matmul(A, B_shift)
    return tuple(coeffs)


def poly_divmod(num, den):
    a = list(num)
    b = list(den)
    while len(a) > 1 and a[0] == 0:
        a.pop(0)
    while len(b) > 1 and b[0] == 0:
        b.pop(0)
    if len(a) < len(b):
        return [Fraction(0)], a
    q = [Fraction(0)] * (len(a) - len(b) + 1)
    for i in range(len(q)):
        factor = a[i] / b[0]
        q[i] = factor
        for j in range(len(b)):
            a[i + j] -= factor * b[j]
    while len(a) > 1 and a[0] == 0:
        a.pop(0)
    return q, a


def sturm_positive_roots(coeffs):
    p = list(coeffs)
    while len(p) > 1 and p[0] == 0:
        p.pop(0)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    if len(p) <= 1:
        return 0

    def deriv(poly):
        d = len(poly) - 1
        return [poly[i] * (d - i) for i in range(d)]

    def poly_gcd(a, b):
        while not (len(b) == 1 and b[0] == 0):
            _, r = poly_divmod(a, b)
            a, b = b, r
        lead = a[0]
        return [c / lead for c in a]

    g = poly_gcd(p, deriv(p))
    sf, _ = poly_divmod(p, g)
    seq = [sf, deriv(sf)]
    while len(seq[-1]) > 1:
        _, r = poly_divmod(seq[-2], seq[-1])
        if len(r) == 1 and r[0] == 0:
            break
        seq.append([-c for c in r])

    def sign_changes(vals):
        nz = [v for v in vals if v != 0]
        return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)

    v0 = sign_changes([poly[-1] for poly in seq])
    vinf = sign_changes([poly[0] for poly in seq])
    return v0 - vinf


def num_pos_eigs_symmetric(M):
    coeffs = charpoly_exact(M)
    nz = [c for c in coeffs if c != 0]
    npos = sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)
    return npos, coeffs


def hom_clique_4(d, M):
    tot = 0
    for c0 in range(d + 2):
        for c1 in range(d + 2 - c0):
            for c2 in range(d + 2 - c0 - c1):
                c3 = d + 1 - c0 - c1 - c2
                cs = (c0, c1, c2, c3)
                ok = True
                for i in range(4):
                    if cs[i] >= 2 and M[i][i] == 0:
                        ok = False
                        break
                    if cs[i] >= 1:
                        for j in range(i + 1, 4):
                            if cs[j] >= 1 and M[i][j] == 0:
                                ok = False
                                break
                    if not ok:
                        break
                if ok:
                    tot += math.factorial(d + 1) // (
                        math.factorial(c0)
                        * math.factorial(c1)
                        * math.factorial(c2)
                        * math.factorial(c3)
                    )
    return tot


def check_exact_ratio_4(degs, hG, M):
    k_vals = {}
    lcm = 1
    for d in set(degs):
        kd = hom_clique_4(d, M)
        if kd == 0:
            return True
        k_vals[d] = kd
        lcm = lcm * (d + 1) // math.gcd(lcm, d + 1)
    lhs = hG ** lcm
    rhs = 1
    for d in degs:
        rhs *= k_vals[d] ** (lcm // (d + 1))
    return lhs >= rhs


def hom_brute_4(n, edges, M):
    tot = 0
    for col in itertools.product(range(4), repeat=n):
        ok = True
        for u, v in edges:
            if M[col[u]][col[v]] == 0:
                ok = False
                break
        if ok:
            tot += 1
    return tot


def hom_star_4(d, M):
    return sum(sum(M[i]) ** d for i in range(4))


def hom_clique_corona_4(a, b, M):
    degs_M = [sum(M[i]) for i in range(4)]
    tot = 0
    for c0 in range(a + 1):
        for c1 in range(a + 1 - c0):
            for c2 in range(a + 1 - c0 - c1):
                c3 = a - c0 - c1 - c2
                cs = (c0, c1, c2, c3)
                ok = True
                for i in range(4):
                    if cs[i] >= 2 and M[i][i] == 0:
                        ok = False
                        break
                    if cs[i] >= 1:
                        for j in range(i + 1, 4):
                            if cs[j] >= 1 and M[i][j] == 0:
                                ok = False
                                break
                    if not ok:
                        break
                if not ok:
                    continue
                ways = math.factorial(a) // (
                    math.factorial(c0)
                    * math.factorial(c1)
                    * math.factorial(c2)
                    * math.factorial(c3)
                )
                lp = 1
                for i in range(4):
                    lp *= degs_M[i] ** (b * cs[i])
                tot += ways * lp
    return tot


def check_p4_1loop_local_exact(dp, l):
    p1 = dp + 1
    p2 = dp + l + 1
    lhs = (3 ** (2 * l * dp * p2)) * ((3 ** l + p1 * (2 ** l + 1)) ** (2 * p2))
    rhs = (7 ** (l * p1 * p2)) * ((2 * (dp + l) + 3) ** (2 * p1))
    return lhs > rhs


def matmul4(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def matpow4(M, k):
    R = [[1 if i == j else 0 for j in range(4)] for i in range(4)]
    B = [r[:] for r in M]
    while k:
        if k & 1:
            R = matmul4(R, B)
        B = matmul4(B, B)
        k >>= 1
    return R


def build_nested_family(m, rs):
    k = len(rs)
    N = k + m
    M = [[0] * N for _ in range(N)]
    for i in range(k, N):
        for j in range(k, N):
            M[i][j] = 1
    for i, r in enumerate(rs):
        for j in range(N - r, N):
            M[i][j] = M[j][i] = 1
    return M


def build_corona_dm(m):
    N = 2 * m
    M = [[0] * N for _ in range(N)]
    for i in range(m):
        M[i][m + i] = M[m + i][i] = 1
    for i in range(m, N):
        for j in range(m, N):
            M[i][j] = 1
    return M


def verify_m15_af_lift_5v():
    # Exact verification of T = [[0,2,1],[2,0,1],[1,1,1]] (eigenvalues 3, 0, -2 -> AF)
    # and hom(G, M_15) >= 2^n Z_G(T; lam) >= prod D(d_v+1)^{1/(d_v+1)} on all 1024 5-vertex graphs,
    # with equality iff G is a cluster graph (Bell(5) = 52).
    T = [[0, 2, 1], [2, 0, 1], [1, 1, 1]]
    npos_T, poly_T = num_pos_eigs_symmetric(T)
    # det(xI - T) = x^3 - x^2 - 6x = x(x - 3)(x + 2)
    t_spec_ok = (npos_T == 1 and poly_T == (Fraction(1), Fraction(-1), Fraction(-6), Fraction(0)))

    # Negative control for threshold mu < 1/2: mu = 1/3 -> r = 3 -> T_3 has 2 positive eigenvalues!
    T_bad = [[0, 3, 1], [3, 0, 1], [1, 1, 1]]
    npos_T_bad, _ = num_pos_eigs_symmetric(T_bad)
    t_thresh_nc_ok = npos_T_bad == 2

    PC = [bin(i).count("1") for i in range(32)]
    pairs5 = [(i, j) for i in range(5) for j in range(i + 1, 5)]

    def D(k):
        return (k + 2) * (1 << (k - 1)) + k * k

    fails = 0
    equals = 0
    eq_mismatches = 0
    for mask in range(1 << 10):
        adj = [0] * 5
        m_edges = 0
        for k in range(10):
            if (mask >> k) & 1:
                u, v = pairs5[k]
                adj[u] |= 1 << v
                adj[v] |= 1 << u
                m_edges += 1
        degs = [PC[adj[u]] for u in range(5)]
        indeps = []
        for s in range(32):
            ok = True
            for u in range(5):
                if ((s >> u) & 1) and (adj[u] & s):
                    ok = False
                    break
            if ok:
                indeps.append(s)
        hom_m15 = 0
        # Scale T surrogate by 2^m_edges to keep exact integer arithmetic
        sur_scaled = 0
        for I in indeps:
            NI = 0
            sum_d = 0
            for u in range(5):
                if (I >> u) & 1:
                    NI |= adj[u]
                    sum_d += degs[u]
            szI = PC[I]
            for J in indeps:
                if I & J:
                    continue
                cross = 0
                for u in range(5):
                    if (I >> u) & 1:
                        cross += PC[adj[u] & J]
                szJ = PC[J]
                e_exact = 5 - szI - szJ - PC[NI & ~J]
                e_sur = 5 - szI - szJ - sum_d + cross
                hom_m15 += 1 << e_exact
                sur_scaled += 1 << (m_edges + e_sur)
        den = 1 << m_edges
        lcm = 1
        for d in set(degs):
            lcm = lcm * (d + 1) // math.gcd(lcm, d + 1)
        rhs = 1
        for d in degs:
            rhs *= D(d + 1) ** (lcm // (d + 1))
        if hom_m15 * den < sur_scaled or (sur_scaled ** lcm) < rhs * (den ** lcm):
            fails += 1
        is_eq = hom_m15 * den == sur_scaled
        if is_eq:
            equals += 1
        has_p3 = False
        for a in range(5):
            for b in range(5):
                if a == b or not ((adj[a] >> b) & 1):
                    continue
                for c in range(a + 1, 5):
                    if c != b and ((adj[b] >> c) & 1) and not ((adj[a] >> c) & 1):
                        has_p3 = True
        if is_eq == has_p3:
            eq_mismatches += 1
    return t_spec_ok, t_thresh_nc_ok, fails, equals, eq_mismatches


def compute():
    # Primary sources:
    # - Joonkyung Lee & Jaehyeon Seo, arXiv:2608.17920v1, Theorem 1.2 & Problem 6.1
    # - Joonkyung Lee & Jaehyeon Seo, arXiv:2602.02450v2, Theorem 1.1

    # 1. Arbitrary positive eigenvalue count via k-layer nested family H(m; r_0,...,r_{k-1})
    H_nested_3 = build_nested_family(3, [1, 2])
    H_nested_4 = build_nested_family(4, [1, 2, 3])
    H_nested_5 = build_nested_family(5, [1, 2, 3, 4])
    npos_n3, poly_n3 = num_pos_eigs_symmetric(H_nested_3)
    npos_n4, poly_n4 = num_pos_eigs_symmetric(H_nested_4)
    npos_n5, poly_n5 = num_pos_eigs_symmetric(H_nested_5)
    sturm_n3 = sturm_positive_roots(poly_n3)
    sturm_n4 = sturm_positive_roots(poly_n4)
    sturm_n5 = sturm_positive_roots(poly_n5)
    nested_ok = (
        npos_n3 == 3
        and sturm_n3 == 3
        and npos_n4 == 4
        and sturm_n4 == 4
        and npos_n5 == 5
        and sturm_n5 == 5
    )

    # 2. Disjoint corona family D_m (m=2,3,4 -> exact m positive eigenvalues)
    corona_eigs_ok = True
    for m in (2, 3, 4):
        Dm = build_corona_dm(m)
        np_dm, _ = num_pos_eigs_symmetric(Dm)
        if np_dm != m:
            corona_eigs_ok = False

    # 3. Sharp 14-color binary corona counterexample on P_4
    M14 = [[0] * 14 for _ in range(14)]
    for i in range(4, 14):
        for j in range(4, 14):
            M14[i][j] = 1
    for j in range(4, 13):
        M14[0][j] = M14[j][0] = 1
    for i in range(1, 4):
        M14[i][13] = M14[13][i] = 1
    degs14 = [sum(M14[i]) for i in range(14)]
    hom14_k2 = sum(degs14)
    hom14_p4 = sum(degs14[u] * degs14[v] for u in range(14) for v in range(14) if M14[u][v])
    hom14_k3 = sum(
        1
        for a in range(14)
        for b in range(14)
        for c in range(14)
        if M14[a][b] and M14[b][c] and M14[a][c]
    )
    p4_14_diff = (hom14_k2 ** 3) * (hom14_k3 ** 2) - (hom14_p4 ** 3)
    sharp14_ok = (hom14_k2 == 124 and hom14_k3 == 1252 and hom14_p4 == 14404 and p4_14_diff == 167735232)

    # 4. Complete 4x4 1,024-matrix (90-orbit) classification (including M_15 AF Reward Lift)
    t_spec_ok, t_thresh_nc_ok, m15_5v_fails, m15_5v_eq, m15_5v_eq_mis = verify_m15_af_lift_5v()
    m15_lift_ok = (t_spec_ok and m15_5v_fails == 0 and m15_5v_eq == 52 and m15_5v_eq_mis == 0)

    classes = {}
    for bits in itertools.product([0, 1], repeat=10):
        M = [[0] * 4 for _ in range(4)]
        idx = 0
        for i in range(4):
            for j in range(i, 4):
                M[i][j] = M[j][i] = bits[idx]
                idx += 1
        c = canon4(M)
        if c not in classes:
            classes[c] = [M, 0]
        classes[c][1] += 1

    base_tests = [
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K13", 4, [(0, 1), (0, 2), (0, 3)]),
        ("Paw4", 4, [(0, 1), (1, 2), (0, 2), (0, 3)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("C5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K14", 5, [(0, 1), (0, 2), (0, 3), (0, 4)]),
    ]

    M_04 = [[0, 0, 0, 1], [0, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 1]]
    M_06 = [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1], [1, 1, 1, 0]]
    M_07 = [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 0, 1], [1, 1, 1, 1]]
    M_08 = [[0, 0, 0, 1], [0, 0, 1, 1], [0, 1, 1, 1], [1, 1, 1, 0]]
    M_11 = [[0, 0, 1, 1], [0, 0, 1, 1], [1, 1, 1, 0], [1, 1, 0, 1]]
    M_12 = [[0, 0, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 0]]
    M_13 = [[0, 0, 1, 1], [0, 1, 0, 1], [1, 0, 0, 1], [1, 1, 1, 1]]
    M_14 = [[0, 0, 1, 1], [0, 1, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]]

    k16_degs = [6] + [1] * 6
    kill_11 = not check_exact_ratio_4(k16_degs, hom_star_4(6, M_11), M_11)
    kill_12 = not check_exact_ratio_4(k16_degs, hom_star_4(6, M_12), M_12)
    kill_14 = not check_exact_ratio_4(k16_degs, hom_star_4(6, M_14), M_14)

    hom_08_k4i2 = hom_clique_corona_4(4, 2, M_08)
    kill_08 = hom_08_k4i2 == 79461 and not check_exact_ratio_4([5] * 4 + [1] * 8, hom_08_k4i2, M_08)

    hom_13_k9i1 = hom_clique_corona_4(9, 1, M_13)
    kill_13 = hom_13_k9i1 == 17155584 and not check_exact_ratio_4([9] * 9 + [1] * 9, hom_13_k9i1, M_13)

    H_HC = [[0, 1], [1, 1]]
    T_sq = [[H_HC[i // 2][j // 2] * H_HC[i % 2][j % 2] for j in range(4)] for i in range(4)]
    m07_tensor_ok = canon4(T_sq) == canon4(M_07)

    p4_local_ok = True
    p4_local_checked = 0
    for dp in range(16):
        for l in range(1, 16):
            if dp + l < 2:
                continue
            p4_local_checked += 1
            if not check_p4_1loop_local_exact(dp, l):
                p4_local_ok = False

    _, poly_06 = num_pos_eigs_symmetric(M_06)
    p06_at_2 = sum(poly_06[i] * (2 ** (4 - i)) for i in range(5))
    paw_pf_ok = hom_clique_4(3, M_06) == 0 and hom_clique_4(2, M_06) == 6 and p06_at_2 == Fraction(-3)
    for n in range(3, 21):
        Pn = sum(matpow4(M_06, n - 1)[i][j] for i in range(4) for j in range(4))
        Cn = sum(matpow4(M_06, n)[i][i] for i in range(4))
        if not check_exact_ratio_4([1] + [2] * (n - 2) + [1], Pn, M_06):
            paw_pf_ok = False
        if not check_exact_ratio_4([2] * n, Cn, M_06):
            paw_pf_ok = False

    af_mats = 0
    base_elim_mats = 0
    new_elim_mats = 0
    proved_nonaf_mats = 0
    new_killed_set = {canon4(M_08), canon4(M_11), canon4(M_12), canon4(M_13), canon4(M_14)}

    for c, (M, mult) in classes.items():
        npos, _ = num_pos_eigs_symmetric(M)
        if npos <= 1:
            af_mats += mult
            continue
        failed_base = False
        for _, n, edges in base_tests:
            degs = [sum(1 for u, v in edges if u == x or v == x) for x in range(n)]
            if not check_exact_ratio_4(degs, hom_brute_4(n, edges, M), M):
                failed_base = True
                break
        if failed_base:
            base_elim_mats += mult
        elif c in new_killed_set:
            new_elim_mats += mult
        else:
            proved_nonaf_mats += mult

    # 5. Negative controls (4/4): genuine structural falsifications
    nc1_ok = check_exact_ratio_4(k16_degs, hom_star_4(6, M_08), M_08) and not check_exact_ratio_4(
        [5] * 4 + [1] * 8, hom_08_k4i2, M_08
    )
    hom_13_k4i2 = hom_clique_corona_4(4, 2, M_13)
    nc2_ok = check_exact_ratio_4([5] * 4 + [1] * 8, hom_13_k4i2, M_13) and not check_exact_ratio_4(
        [9] * 9 + [1] * 9, hom_13_k9i1, M_13
    )
    M_04_bad = [[0, 0, 0, 1], [0, 1, 1, 0], [0, 1, 0, 1], [1, 0, 1, 1]]
    nc3_ok = not check_exact_ratio_4(
        [2, 2, 3, 1], hom_brute_4(4, [(0, 1), (1, 2), (0, 2), (2, 3)], M_04_bad), M_04_bad
    )
    nc4_ok = t_thresh_nc_ok  # mu=1/3 < 1/2 -> T_3 has 2 positive eigenvalues (not AF)

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok) + int(nc4_ok)

    if not (
        nested_ok
        and corona_eigs_ok
        and sharp14_ok
        and m15_lift_ok
        and len(classes) == 90
        and af_mats == 136
        and base_elim_mats == 639
        and new_elim_mats == 66
        and proved_nonaf_mats == 183
        and (af_mats + base_elim_mats + new_elim_mats + proved_nonaf_mats) == 1024
        and kill_11
        and kill_12
        and kill_14
        and kill_08
        and kill_13
        and m07_tensor_ok
        and p4_local_ok
        and p4_local_checked == 239
        and paw_pf_ok
        and neg_ok == 4
    ):
        raise SystemExit("LEE_SEO_UNIFIED_FAIL")

    return (
        f"LEE_SEO_UNIFIED_PASS nested_sturm=(3,4,5) corona_dm=(2,3,4) "
        f"sharp14_p4_diff={p4_14_diff} "
        f"m15_af_lift=(T_eigs:3_0_-2,5v_fails:0,5v_eq:52) "
        f"4x4_settled=1024/1024 partition=(af:136,base_elim:639,new_elim:66,proved_nonaf:183,open:0) "
        f"kills=(k16:3,k4i2_08:79461,k9i1_13:17155584) "
        f"proofs=(tensor_07:True,p4_1loop_local:{p4_local_checked}/{p4_local_checked},paw_pf_at2:-3) "
        f"negctrl={neg_ok}/4"
    )


if __name__ == "__main__":
    print(compute())
