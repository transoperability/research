from fractions import Fraction
from math import gcd


def hom_direct_int(n, edges, H_int):
    sz = len(H_int)
    total = 0
    for code in range(sz ** n):
        phi = []
        tmp = code
        for _ in range(n):
            phi.append(tmp % sz)
            tmp //= sz
        prod = 1
        for u, v in edges:
            val = H_int[phi[u]][phi[v]]
            if val == 0:
                prod = 0
                break
            prod *= val
        total += prod
    return total


def hom_moment_lift_and_lower(n, edges, b_vec):
    m = len(b_vec)
    adj = [0] * n
    degs = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
        degs[u] += 1
        degs[v] += 1
    max_r = max(degs) if degs else 0
    m_moments = [Fraction(1, 1)]
    for r in range(1, max_r + 1):
        m_moments.append(Fraction(sum(b ** r for b in b_vec), m))
    mu = m_moments[1] if max_r >= 1 else Fraction(sum(b_vec), m)

    hom_exact = Fraction(0, 1)
    z_scaled = Fraction(0, 1)
    m_frac = Fraction(m, 1)
    for I in range(1 << n):
        ok = True
        deg_sum = 0
        ind_size = 0
        r_counts = [0] * n
        for u in range(n):
            if (I >> u) & 1:
                if adj[u] & I:
                    ok = False
                    break
                ind_size += 1
                deg_sum += degs[u]
        if not ok:
            continue
        for u in range(n):
            if not ((I >> u) & 1):
                r_counts[u] = bin(adj[u] & I).count("1")
        term = m_frac ** (n - ind_size)
        for u in range(n):
            if not ((I >> u) & 1):
                term *= m_moments[r_counts[u]]
        hom_exact += term
        z_scaled += (m_frac ** (n - ind_size)) * (mu ** deg_sum)
    return hom_exact, z_scaled, degs


def has_induced_p3(n, adj_mat):
    for i in range(n):
        for j in range(n):
            if i == j or not adj_mat[i][j]:
                continue
            for k in range(i + 1, n):
                if k != j and adj_mat[k][j] and not adj_mat[i][k]:
                    return True
    return False


def compute():
    # Exact paw-graph, spectral, and tensor-indecomposability verification
    paw_edges = [(0, 1), (0, 2), (0, 3), (1, 2)]
    b_sample = [1, 2, 4]
    H_sample_int = [[0, 1, 2, 4], [1, 1, 1, 1], [2, 1, 1, 1], [4, 1, 1, 1]]
    direct_paw = hom_direct_int(4, paw_edges, H_sample_int)
    moment_paw, z_paw, _ = hom_moment_lift_and_lower(4, paw_edges, b_sample)
    if Fraction(direct_paw, 1) != moment_paw:
        raise SystemExit("MOMENT_IDENTITY_MISMATCH")

    # Spectral invariant check for nonconstant b = [1, 2, 4]
    m_s = Fraction(len(b_sample), 1)
    b_sum = Fraction(sum(b_sample), 1)
    b_sq = Fraction(sum(x * x for x in b_sample), 1)
    c_sq = b_sq - (b_sum * b_sum) / m_s
    spec_det = -m_s * c_sq

    # Theorem A bounded check: for all p, q >= 2 with p*q <= 36 and 0 <= a <= p, 0 <= b <= q,
    # diag-zero count of A (x) B is p*q - a*b != 1
    thm_a_ok = all(
        (p * q - a * b) != 1
        for p in range(2, 19)
        for q in range(2, 36 // p + 1)
        for a in range(p + 1)
        for b in range(q + 1)
    )

    # Exact-integer check over ALL 1,099 labelled simple graphs on n=1..5 across 5 vectors -> 5,495 cases
    b_list = [[1, 0], [1, 2], [2, 2], [0, 1, 3], [1, 2, 4]]
    cases = 0
    equality = 0
    strict = 0
    failures = 0

    for b in b_list:
        m = len(b)
        s = sum(b)
        H_int = [[0] * (m + 1) for _ in range(m + 1)]
        for j in range(m):
            H_int[0][j + 1] = b[j]
            H_int[j + 1][0] = b[j]
        for i in range(1, m + 1):
            for j in range(1, m + 1):
                H_int[i][j] = 1
        nonconst = any(x != b[0] for x in b)

        for n in range(1, 6):
            es = [(i, j) for i in range(n) for j in range(i + 1, n)]
            for mask in range(1 << len(es)):
                E = [es[k] for k in range(len(es)) if (mask >> k) & 1]
                d = [0] * n
                adj_mat = [[False] * n for _ in range(n)]
                for i, j in E:
                    d[i] += 1
                    d[j] += 1
                    adj_mat[i][j] = True
                    adj_mat[j][i] = True
                hom = hom_direct_int(n, E, H_int)
                L = 1
                for z in d:
                    L = L * (z + 1) // gcd(L, z + 1)
                rhs = 1
                for z in d:
                    rhs *= (m ** (z + 1) + (z + 1) * (s ** z)) ** (L // (z + 1))
                lhs = hom ** L
                p3 = has_induced_p3(n, adj_mat)
                if lhs < rhs or (nonconst and ((lhs == rhs) == p3)):
                    failures += 1
                if lhs == rhs:
                    equality += 1
                else:
                    strict += 1
                cases += 1

    # Genuine Negative Controls (3/3):
    # NC1: Constant b=[2,2] on P_3 gives equality, nonconstant b=[1,2] on P_3 gives strict inequality
    h_p3_const, z_p3_const, _ = hom_moment_lift_and_lower(3, [(0, 1), (1, 2)], [2, 2])
    h_p3_nonconst, z_p3_nonconst, _ = hom_moment_lift_and_lower(3, [(0, 1), (1, 2)], [1, 2])
    nc1_ok = (h_p3_const == z_p3_const) and (h_p3_nonconst > z_p3_nonconst)
    # NC2: Constant b=[2,2] has C^2 = 0 (loses 2nd positive eigenvalue)
    b_const = [2, 2]
    c_sq_const = Fraction(sum(x * x for x in b_const), 1) - Fraction(sum(b_const) ** 2, len(b_const))
    nc2_ok = c_sq_const == Fraction(0, 1)
    # NC3: Removing clique loop H[1][1]=0 in H_sample_int breaks the moment-lift identity on Paw_4
    H_broken = [row[:] for row in H_sample_int]
    H_broken[1][1] = 0
    nc3_ok = Fraction(hom_direct_int(4, paw_edges, H_broken), 1) != moment_paw

    neg_ok = int(nc1_ok) + int(nc2_ok) + int(nc3_ok)

    if not (
        cases == 5495
        and equality == 375
        and strict == 5120
        and failures == 0
        and spec_det == Fraction(-14, 1)
        and thm_a_ok
        and neg_ok == 3
    ):
        raise SystemExit(f"STUDY_FAIL_096 cases={cases} eq={equality} st={strict} fail={failures}")

    return (
        f"STUDY_96_PASS giant_joonkyung_lee_moment_lift cases={cases} "
        f"equal={equality} strict={strict} fail={failures} "
        f"paw_b124={moment_paw}>={z_paw} spec_det={spec_det} thm_a_pq36=True negative_control={neg_ok}/3"
    )


if __name__ == "__main__":
    print(compute())
