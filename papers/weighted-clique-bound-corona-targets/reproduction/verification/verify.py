import itertools
import math
from fractions import Fraction


def make_corona_dm(m):
    n = 2 * m
    M = [[0] * n for _ in range(n)]
    for i in range(m):
        M[i][m + i] = M[m + i][i] = 1
    for i in range(m, 2 * m):
        for j in range(m, 2 * m):
            M[i][j] = 1
    return M


def build_weighted_disjoint_corona(s_vec, rows, extra):
    # WEIGHTED DISJOINT CORONA LIFT:
    # k special groups A_i of sizes s_i, disjoint core subsets B_i with cross-weights rows[i], plus `extra` unused core colors
    S = sum(s_vec)
    M_core = extra + sum(len(r) for r in rows)
    h = S + M_core
    special_grp = []
    for i, sz in enumerate(s_vec):
        special_grp.extend([i] * sz)
    core_info = []
    for i, r in enumerate(rows):
        for w in r:
            core_info.append((i, w))
    for _ in range(extra):
        core_info.append((-1, 0))
    H = [[0] * h for _ in range(h)]
    for i in range(h):
        for j in range(h):
            if i < S and j < S:
                H[i][j] = 0
            elif i < S and j >= S:
                grp_c, w = core_info[j - S]
                H[i][j] = w if grp_c == special_grp[i] else 0
            elif i >= S and j < S:
                grp_c, w = core_info[i - S]
                H[i][j] = w if grp_c == special_grp[j] else 0
            else:
                H[i][j] = 1
    return H, M_core


def hom_weighted_dfs(n, edges, H):
    h = len(H)
    prev = [[] for _ in range(n)]
    for u, v in edges:
        if u < v:
            prev[v].append(u)
        else:
            prev[u].append(v)
    c = [0] * n
    tot = 0

    def dfs(j, w):
        nonlocal tot
        if j == n:
            tot += w
            return
        pj = prev[j]
        for a in range(h):
            z = w
            for i in pj:
                val = H[c[i]][a]
                if val == 0:
                    z = 0
                    break
                z *= val
            if z:
                c[j] = a
                dfs(j + 1, z)

    dfs(0, 1)
    return tot


def has_induced_p3(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    for w in range(n):
        nbrs = list(adj[w])
        for i in range(len(nbrs)):
            for j in range(i + 1, len(nbrs)):
                if nbrs[j] not in adj[nbrs[i]]:
                    return True
    return False


def num_pos_eigs_symmetric(M):
    n = len(M)

    def matmul(A, B):
        return [[sum(A[i][t] * B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]

    def tr(A):
        return sum(A[i][i] for i in range(n))

    B = [row[:] for row in M]
    coeffs = [1]
    for k in range(1, n + 1):
        ck = tr(B) // k
        coeffs.append(-ck)
        if k < n:
            B = matmul(M, [[B[i][j] - (ck if i == j else 0) for j in range(n)] for i in range(n)])
    nz = [x for x in coeffs if x != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)


def compute():
    # Primary source: Joonkyung Lee & Jaehyeon Seo, arXiv:2608.17920v1 (Problem 6.1) & arXiv:2602.02450v2 (Thm 1.1)
    # Part A: Binary Corona D_m = [[0_m, I_m], [I_m, J_m]] exact positive eigenvalue count (m=2,3,4)
    npos_vals = [num_pos_eigs_symmetric(make_corona_dm(m)) for m in (2, 3, 4)]
    npos_ok = npos_vals == [2, 3, 4]

    # Part B: Independent Python 3.9 verification of WEIGHTED DISJOINT CORONA LIFT
    # 4 weighted models x 1,099 labelled simple graphs (n=1..5) = 4,396 cases
    specs = [
        ([1, 1], [[1], [3]], 0),
        ([1, 1], [[1], [1, 1]], 1),
        ([1, 2], [[1], [2, 4]], 0),
        ([1, 1], [[1, 3], [1]], 0),
    ]
    cases = 0
    equal = 0
    strict = 0
    failures = 0
    eq_failures = 0

    for s_vec, rows, extra in specs:
        H, M_core = build_weighted_disjoint_corona(s_vec, rows, extra)
        R = [sum(r) for r in rows]
        for n in range(1, 6):
            es = [(i, j) for i in range(n) for j in range(i + 1, n)]
            for mask in range(1 << len(es)):
                E = [es[k] for k in range(len(es)) if (mask >> k) & 1]
                degs = [0] * n
                for u, v in E:
                    degs[u] += 1
                    degs[v] += 1
                hom = hom_weighted_dfs(n, E, H)
                lcm = 1
                for d in set(degs):
                    lcm = lcm * (d + 1) // math.gcd(lcm, d + 1)
                rhs = 1
                for d in degs:
                    K_d = (M_core ** (d + 1)) + (d + 1) * sum(s_vec[i] * (R[i] ** d) for i in range(len(s_vec)))
                    rhs *= K_d ** (lcm // (d + 1))
                lhs = hom ** lcm
                p3 = has_induced_p3(n, E)
                if lhs < rhs:
                    failures += 1
                if lhs == rhs:
                    equal += 1
                else:
                    strict += 1
                if (lhs == rhs) == p3:
                    eq_failures += 1
                cases += 1

    # Negative controls (3/3):
    # NC1: local-certificate failure when association & balance are dropped:
    #      s=(2,1), t=(1,3), M=4, all weights 1, component l=2, t=2, e=3 (deg 1, 2 sharing a neighbor on P_4)
    #      L_C = sum_i s_i^2 * (t_i / 4)^2 = 4*(1/16) + 1*(9/16) = 13/16
    #      vs product of singleton factors (sum s_i (t_i/4)^1)*(sum s_i (t_i/4)^2) = (5/4)*(11/16) = 55/64
    s_nc, t_nc, M_nc = [2, 1], [1, 3], 4
    L_C = sum((s_nc[i] ** 2) * (Fraction(t_nc[i], M_nc) ** 2) for i in range(2))
    prod_single = sum(s_nc[i] * Fraction(t_nc[i], M_nc) for i in range(2)) * sum(
        s_nc[i] * (Fraction(t_nc[i], M_nc) ** 2) for i in range(2)
    )
    nc1_ok = (L_C == Fraction(13, 16)) and (prod_single == Fraction(55, 64)) and (L_C < prod_single)

    # NC2: Removing clique edge (c_1, c_2) in D_2 breaks P_3 clique-minimizing inequality
    D2_broken = make_corona_dm(2)
    D2_broken[2][3] = D2_broken[3][2] = 0
    h_p3 = hom_weighted_dfs(3, [(0, 1), (1, 2)], D2_broken)
    h_k2 = hom_weighted_dfs(2, [(0, 1)], D2_broken)
    h_k3 = hom_weighted_dfs(3, [(0, 1), (0, 2), (1, 2)], D2_broken)
    nc2_ok = (h_p3 ** 6) < (h_k2 ** 6) * (h_k3 ** 2)

    # NC3: Adding edge (u_0, u_1) in D_2 breaks clique formula hom(K_2, D_2) = 8
    D2_edge_u = make_corona_dm(2)
    D2_edge_u[0][1] = D2_edge_u[1][0] = 1
    nc3_ok = hom_weighted_dfs(2, [(0, 1)], D2_edge_u) != 8

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        npos_ok
        and cases == 4396
        and equal == 300
        and strict == 4096
        and failures == 0
        and eq_failures == 0
        and neg_ok == 3
    ):
        raise SystemExit("REPLAY_CHECK")

    return (
        f"REPLAY_CHECK_PASS exact_verification "
        f"npos_D2_4={npos_vals} cases={cases} equal={equal} strict={strict} "
        f"fail={failures} eqfail={eq_failures} nc1_LC={L_C}<{prod_single} negctrl={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
