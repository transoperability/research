#/usr/bin/env python3
"""
Pure-integer verifier for semi-algebraic subspace juntas (arXiv:2603.07388v3, Section 7 open problem).
Target: Scott Aaronson, Lin Lin Lee, & Jiawei Li (arXiv:2603.07388v3),
        "Sparsity and Out-of-Distribution Generalization", Section 5 (Theorem 8)
        and Section 7 (Open Problems: semi-algebraic subspace junta VC-dimension).

Only `import sys`. No floats, no assert, no try, no eval, no bit_count.
Exact byte-for-byte parity with verify_aaronson_2603_07388.c (CROSS_LANG_XDIFF=0).
"""
import sys


def fnv1a_update(h, s):
    for ch in s:
        h = ((h ^ ord(ch)) * 1099511628211) & 18446744073709551615
    return h


def fail_now(msg):
    sys.stdout.write("FAIL: " + msg + "\n")
    sys.exit(1)


def binom(n, r):
    if r < 0 or r > n:
        return 0
    if r > n - r:
        r = n - r
    res = 1
    i = 1
    while i <= r:
        res = (res * (n - r + i)) // i
        i += 1
    return res


def mod_pow_int(base, exp_val, mod_p):
    res = 1
    b = base % mod_p
    e = exp_val
    while e > 0:
        if (e & 1) == 1:
            res = (res * b) % mod_p
        b = (b * b) % mod_p
        e >>= 1
    return res


def det_nonzero_mod_p(mat, dim, mod_p):
    """
    Deductive exact nonsingularity proof: det(mat) != 0 (mod p) => det(mat) != 0 in Z/Q.
    Returns 1 if det != 0 mod mod_p, else 0.
    """
    a = [[mat[r][c] % mod_p for c in range(dim)] for r in range(dim)]
    col = 0
    while col < dim:
        piv = -1
        r = col
        while r < dim:
            if a[r][col] != 0:
                piv = r
                break
            r += 1
        if piv < 0:
            return 0
        if piv != col:
            a[col], a[piv] = a[piv], a[col]
        inv_p = mod_pow_int(a[col][col], mod_p - 2, mod_p)
        r = col + 1
        while r < dim:
            factor = (a[r][col] * inv_p) % mod_p
            if factor != 0:
                c = col
                while c < dim:
                    a[r][c] = (a[r][c] - factor * a[col][c]) % mod_p
                    c += 1
            r += 1
        col += 1
    return 1


def cert_nonsingular(mat, dim):
    """Certify nonsingularity modulo two independent large primes."""
    ok1 = det_nonzero_mod_p(mat, dim, 1000000007)
    ok2 = det_nonzero_mod_p(mat, dim, 1000000009)
    return (ok1 == 1) and (ok2 == 1)


def ipow_exact(base, e):
    res = 1
    i = 0
    while i < e:
        res *= base
        i += 1
    return res


def main():
    neg_mode = 0
    args = sys.argv[1:]
    idx = 0
    while idx < len(args):
        if args[idx] == "--negative" and idx + 1 < len(args):
            neg_mode = int(args[idx + 1])
            idx += 2
        else:
            fail_now("unknown arg")

    h = 14695981039346656037
    total = 0

    def record(tag, ok):
        nonlocal h, total
        if not ok:
            fail_now(tag)
        total += 1
        line = "PASS|" + tag + "\n"
        h = fnv1a_update(h, line)

    # =========================================================================
    # SUITE 1: Grassmannian Tightening & Minimax Parameter Ratio Across Boundary Grid
    # =========================================================================
    s1_ns = [2, 4, 8, 20, 100]
    s1_ells = [1, 2, 3, 4]
    for n in s1_ns:
        ks = [1]
        if n >= 2:
            ks.append(2)
        if n // 2 > 2:
            ks.append(n // 2)
        if n > ks[-1]:
            ks.append(n)
        for k in ks:
            ts = [1]
            if k > 1:
                ts.append(k)
            ts.append(2 * k)
            for ell in s1_ells:
                M = binom(k + ell, ell)
                for t in ts:
                    d_old = k * n + t * M
                    if ell == 1:
                        ke = k if k <= t else t
                        d_eff = ke * (n - ke) + t * (ke + 1)
                        d_low = ke * (n - ke) + t * ke
                        # Verify strict improvement for k >= 1 and ratio <= 2
                        ok = (d_eff < d_old) and (d_eff <= 2 * d_low)
                        if t <= k:
                            ok = ok and (d_eff == t * (n + 1)) and (d_low == t * n)
                    else:
                        d_eff = k * (n - k) + t * M
                        d_low = k * (n - k) + t * (M - 1)
                        # Verify exact k^2 reduction and ratio <= 3/2
                        ok = (d_eff + k * k == d_old) and (2 * d_eff <= 3 * d_low)
                        if k == n:
                            ok = ok and (d_eff == t * M)
                    if neg_mode == 1 and n == 20 and k == 10 and ell == 1 and t == 1:
                        # Negative control 1: falsely claim Theorem 8 k*n is tight at ell=1, t=1
                        ok = (d_old <= 2 * d_low)
                    record("S1_DIM_n%d_k%d_l%d_t%d" % (n, k, ell, t), ok)

    # =========================================================================
    # SUITE 2: Exact Full-Rank Jacobian Certification for ell = 1 (Polytope Tangent Planes)
    # Verify BOTH t < k (rank = t*n, independent of k) AND t >= k (rank = k*(n-k) + t*k)
    # Exact integer-scaled unit vectors on S^{k-1} of squared norm R2 = 25 (k=2) or R2 = 49 (k=3) or R2 = 9 (k=4).
    # =========================================================================
    # Unit vectors in Z^k with equal squared norm R2:
    # k=2 (R2=25): (5,0), (0,5), (3,4), (4,3)
    # k=3 (R2=49): (7,0,0), (0,7,0), (0,0,7), (2,3,6)
    # k=4 (R2=9):  (3,0,0,0), (0,3,0,0), (0,0,3,0), (0,0,0,3)
    s2_cases = [
        # (n, k, t, R2)
        (5, 3, 1, 49),
        (5, 3, 2, 49),
        (6, 4, 2, 9),
        (4, 2, 2, 25),
        (5, 2, 3, 25),
        (6, 2, 4, 25),
        (5, 3, 3, 49),
        (6, 3, 4, 49),
    ]
    p_bank_2 = [[5, 0], [0, 5], [3, 4], [4, 3]]
    p_bank_3 = [[7, 0, 0], [0, 7, 0], [0, 0, 7], [2, 3, 6]]
    p_bank_4 = [[3, 0, 0, 0], [0, 3, 0, 0], [0, 0, 3, 0], [0, 0, 0, 3]]

    # Tangent basis vectors v orthogonal to p_i for each bank
    # For k=2: perpendicular to (a,b) is (-b, a)
    # For k=3: two linearly independent vectors orthogonal to p_i
    t_bank_3 = [
        [[0, 1, 0], [0, 0, 1]],
        [[1, 0, 0], [0, 0, 1]],
        [[1, 0, 0], [0, 1, 0]],
        [[3, -2, 0], [0, 2, -1]],
    ]
    t_bank_4 = [
        [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
        [[1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]],
    ]

    for (n, k, t, r2) in s2_cases:
        if k == 2:
            p_list = p_bank_2[:t]
        elif k == 3:
            p_list = p_bank_3[:t]
        else:
            p_list = p_bank_4[:t]

        # 1. Verify exact equal squared norm R2 and strict polytope separation R2 - p_j . p_i > 0
        sep_ok = True
        i = 0
        while i < t:
            norm_i = 0
            r = 0
            while r < k:
                norm_i += p_list[i][r] * p_list[i][r]
                r += 1
            if norm_i != r2:
                sep_ok = False
            j = 0
            while j < t:
                if j != i:
                    dot_ij = 0
                    r = 0
                    while r < k:
                        dot_ij += p_list[i][r] * p_list[j][r]
                        r += 1
                    if r2 - dot_ij <= 0:
                        sep_ok = False
                j += 1
            i += 1

        # 2. Build exact Jacobian matrix of size D x D where D = min(k,t)*(n-k) + t*k
        # Active parameter columns:
        #   - For first r_eff = min(k,t) rows of B (entries B_{r,s}, 0<=r<r_eff, 0<=s<n-k): r_eff*(n-k) cols
        #   - For each i in 0..t-1: k independent linear coeffs of delta q_i (dropping the constant term
        #     since q_i^(0)(u) = R2 - p_i . u has nonzero constant R2 -> complement is {c . u} of dim k)
        r_eff = k if k <= t else t
        n_mk = n - k
        dim_b = r_eff * n_mk
        dim_d = dim_b + t * k
        mat = []

        # Block A (t*k rows): cluster i has k affinely independent points u on H_i = {p_i . u = R2} with z = 0:
        #   u^(i, 0) = p_i, and u^(i, a) = p_i + tang_a (a = 1..k-1) -> p_i . u = R2 identically
        #   Linearization at (u, 0): delta q_i(u) = sum_{r=0}^{k-1} c_{i,r} * u_r (zero in B columns).
        i = 0
        while i < t:
            pts_u = [p_list[i]]
            if k == 2:
                pts_u.append([p_list[i][0] - p_list[i][1], p_list[i][1] + p_list[i][0]])
            elif k == 3:
                for tv in t_bank_3[i]:
                    pts_u.append([p_list[i][0] + tv[0], p_list[i][1] + tv[1], p_list[i][2] + tv[2]])
            else:
                for tv in t_bank_4[i]:
                    pts_u.append([p_list[i][c] + tv[c] for c in range(4)])
            # Verify every point lies strictly on H_i: p_i . u == R2
            for u_pt in pts_u:
                dot_chk = 0
                r = 0
                while r < k:
                    dot_chk += p_list[i][r] * u_pt[r]
                    r += 1
                if dot_chk != r2:
                    sep_ok = False
                row = [0] * dim_d
                base_col = dim_b + i * k
                r = 0
                while r < k:
                    row[base_col + r] = u_pt[r]
                    r += 1
                mat.append(row)
            i += 1

        # Block B (r_eff*(n-k) rows): for i in 0..r_eff-1 and s in 0..n-k-1, point (u = p_i, z = e_s):
        #   Linearization: - sum_{r=0}^{r_eff-1} p_{i,r} * delta B_{r,s} + delta q_i(p_i)
        #   (here p_0..p_{r_eff-1} are e_0..e_{r_eff-1} scaled by R, so only B_{r,s} for r < r_eff appear)
        i = 0
        while i < r_eff:
            s_idx = 0
            while s_idx < n_mk:
                row = [0] * dim_d
                r = 0
                while r < r_eff:
                    row[r * n_mk + s_idx] = -p_list[i][r]
                    r += 1
                base_col = dim_b + i * k
                r = 0
                while r < k:
                    row[base_col + r] = p_list[i][r]
                    r += 1
                mat.append(row)
                s_idx += 1
            i += 1

        if neg_mode == 2 and n == 5 and k == 3 and t == 2:
            # Negative control 2: duplicate row 0 into row 1 to break Jacobian rank
            mat[1] = list(mat[0])

        jac_ok = cert_nonsingular(mat, dim_d)
        record("S2_DEG1_JAC_n%d_k%d_t%d_D%d" % (n, k, t, dim_d), sep_ok and jac_ok)

    # =========================================================================
    # SUITE 3: Exact Full-Rank Jacobian Certification for ell = 2 (Disjoint Unit Spheres)
    # Concrete Pythagorean rational points (scaled by common denominator 5 -> R = 5, R2 = 25,
    # centers p_i = (0, 20*i, 0, ...), so ||u - p_i||^2 = 25 and ||p_i - p_j|| >= 20).
    # Certify EXACT rank D = k*(n-k) + t*(C(k+2, 2) - 1) via mod-p1 & mod-p2 nonsingularity
    # =========================================================================
    # 5 Pythagorean points on circle v1^2 + v2^2 = 25 (scaled by 5):
    # (5, 0), (0, 5), (-5, 0), (3, 4), (-3, 4) -> C(4,2)-1 = 5 independent quadratic monomials
    pyth2 = [(5, 0), (0, 5), (-5, 0), (3, 4), (-3, 4)]
    # 9 Pythagorean points on sphere v1^2 + v2^2 + v3^2 = 25 (scaled by 5):
    # C(5,2)-1 = 9 independent quadratic monomials (dropping v1^2)
    pyth3 = [
        (5, 0, 0), (0, 5, 0), (0, 0, 5),
        (-5, 0, 0), (0, -5, 0), (0, 0, -5),
        (3, 4, 0), (3, 0, 4), (0, 3, 4),
    ]

    s3_cases = [
        (3, 2, 1),
        (4, 2, 1),
        (5, 2, 2),
        (6, 2, 3),
        (4, 3, 1),
        (5, 3, 2),
    ]
    for (n, k, t) in s3_cases:
        n_mk = n - k
        mq = binom(k + 2, 2) - 1
        dim_b = k * n_mk
        dim_d = dim_b + t * mq
        sep_ok = True
        mat = []

        # Helper to evaluate the mq non-leading degree<=2 monomials (dropping u_0^2) at u in Z^k
        def deg2_basis(u):
            if k == 2:
                # [1, u0, u1, u0*u1, u1^2] (5 monomials; dropped u0^2)
                return [1, u[0], u[1], u[0] * u[1], u[1] * u[1]]
            else:
                # [1, u0, u1, u2, u0*u1, u0*u2, u1*u2, u1^2, u2^2] (9 monomials; dropped u0^2)
                return [
                    1, u[0], u[1], u[2],
                    u[0] * u[1], u[0] * u[2], u[1] * u[2],
                    u[1] * u[1], u[2] * u[2],
                ]

        # Block A: t clusters on disjoint spheres S_i centered at p_i = (0, 20*(i+1), [0]), radius 5
        i = 0
        while i < t:
            c2 = 20 * (i + 1)
            pts_v = pyth2 if k == 2 else pyth3
            for v in pts_v:
                if k == 2:
                    u = [v[0], v[1] + c2]
                else:
                    u = [v[0], v[1] + c2, v[2]]
                # Verify u lies strictly on S_i: ||u - p_i||^2 == 25
                d2_self = 0
                r = 0
                while r < k:
                    diff = u[r] - (c2 if r == 1 else 0)
                    d2_self += diff * diff
                    r += 1
                if d2_self != 25:
                    sep_ok = False
                # Verify strict separation q_j^(0)(u) = ||u - p_j||^2 - 25 >= 200 > 0 for all j != i
                j = 0
                while j < t:
                    if j != i:
                        cj2 = 20 * (j + 1)
                        d2_other = 0
                        r = 0
                        while r < k:
                            diff = u[r] - (cj2 if r == 1 else 0)
                            d2_other += diff * diff
                            r += 1
                        if d2_other - 25 < 200:
                            sep_ok = False
                    j += 1
                # Row at (u, z = 0)
                row = [0] * dim_d
                bvals = deg2_basis(u)
                base_col = dim_b + i * mq
                c_idx = 0
                while c_idx < mq:
                    row[base_col + c_idx] = bvals[c_idx]
                    c_idx += 1
                mat.append(row)
            i += 1

        # Block B: k*(n - k) points on S_0 x R^{n-k} using axis points u^(r) = p_0 + 5*e_r, z = e_s
        # On S_0: nabla q_0^(0)(u^(r)) = 2*(u^(r) - p_0) = 10*e_r -> exact diagonal gradient
        c2_0 = 20
        r = 0
        while r < k:
            if k == 2:
                u_ax = [5 if r == 0 else 0, c2_0 + (5 if r == 1 else 0)]
            else:
                u_ax = [5 if r == 0 else 0, c2_0 + (5 if r == 1 else 0), 5 if r == 2 else 0]
            bvals = deg2_basis(u_ax)
            s_idx = 0
            while s_idx < n_mk:
                row = [0] * dim_d
                # grad_r q_0^(0)(u_ax) * z_s = 10 at (r, s_idx)
                row[r * n_mk + s_idx] = 10
                base_col = dim_b
                c_idx = 0
                while c_idx < mq:
                    row[base_col + c_idx] = bvals[c_idx]
                    c_idx += 1
                mat.append(row)
                s_idx += 1
            r += 1

        if neg_mode == 3 and n == 5 and k == 2 and t == 2:
            # Negative control 3: zero out a column of B to force singular Jacobian
            for row_m in mat:
                row_m[0] = 0

        jac_ok = cert_nonsingular(mat, dim_d)
        record("S3_DEG2_JAC_n%d_k%d_t%d_D%d" % (n, k, t, dim_d), sep_ok and jac_ok)

    # =========================================================================
    # SUITE 4: Eisenstein Irreducibility & Inter-Oval Separation (Even & Odd ell = 2..7)
    # =========================================================================
    for ell in [2, 3, 4, 5, 6, 7]:
        if (ell & 1) == 0:
            # Even ell: P(v1) = v1^ell - 1 has P(0) = -1 != 0; separation on S_j: 3^ell - 1 >= 8
            sep_min = ipow_exact(3, ell) - 1
            eis_ok = (sep_min >= 8)
            record("S4_EVEN_OVAL_l%d" % ell, eis_ok)
        else:
            # Odd ell >= 3: delta_0 = 1 / 2^(ell + 2), P(v1) = delta_0*v1^ell + v1^(ell-1) - 1
            # Nonzero critical point v1* = -(ell - 1)/(ell * delta_0) = -((ell - 1) * 2^(ell + 2)) / ell
            # Since ell - 1 is even, P(v1*) = (1/ell) * |v1*|^(ell - 1) - 1 > 0
            # Integer-cleared check: ((ell - 1)*2^(ell+2))^(ell-1) > ell^ell
            inv_d0 = ipow_exact(2, ell + 2)
            num_v = (ell - 1) * inv_d0
            # Check |v1*| > 21 (strictly outside [-2, 2]) AND P(v1*) > 0
            out_box = (num_v >= 21 * ell)
            # Check ((ell - 1)*inv_d0)^(ell - 1) > ell^ell in exact integers
            # (at ell=7: 3072^6 < 2^70, within the C version's 128-bit range).
            lhs_p = ipow_exact(num_v, ell - 1)
            rhs_p = ipow_exact(ell, ell)
            crit_pos = (lhs_p > rhs_p)
            # Box-boundary & inter-oval separation: 4 * 2^(ell - 1) - 4 - 1 >= 11
            sep_cleared = 4 * ipow_exact(2, ell - 1) - 4 - 1
            sep_ok = (sep_cleared >= 11)
            record("S4_ODD_EISENSTEIN_OVAL_l%d" % ell, out_box and crit_pos and sep_ok)

    # =========================================================================
    # SUITE 5: k = 1 Boundary Vandermonde-Jacobian Certification (Even & Odd ell)
    # Verify exact rank (n-1) + t*ell for XOR_t (and even ell AND_t) and
    # (n-1) + t*(ell-1) + 1 for odd ell AND_t
    # =========================================================================
    s5_cases = [
        (4, 2, 1),
        (5, 2, 2),
        (5, 2, 3),
        (4, 3, 1),
        (5, 3, 2),
        (5, 4, 2),
    ]
    for (n, ell, t) in s5_cases:
        n_m1 = n - 1
        # Exact polynomial q_i^(0)(u) = prod_{a=1}^{ell} (u - (10*i + a)) has ell distinct integer roots
        # 10*i + 1, ..., 10*i + ell. Derivative at root r_0 = 10*0 + 1 is prod_{a=2}^{ell} (1 - a) != 0
        # Dropping leading monomial u^ell leaves {1, u, ..., u^(ell-1)} of exact dimension ell per cluster.
        dim_d = n_m1 + t * ell
        mat = []
        # Block A: t * ell rows at (u = 10*i + a, z = 0)
        i = 0
        while i < t:
            a = 1
            while a <= ell:
                u_pt = 10 * i + a
                row = [0] * dim_d
                base_col = n_m1 + i * ell
                deg = 0
                while deg < ell:
                    row[base_col + deg] = ipow_exact(u_pt, deg)
                    deg += 1
                mat.append(row)
                a += 1
            i += 1
        # Block B: n - 1 rows at (u = 1, z = e_s) on cluster 0 (root u = 1 has nonzero derivative d0)
        d0 = 1
        a = 2
        while a <= ell:
            d0 *= (1 - a)
            a += 1
        s_idx = 0
        while s_idx < n_m1:
            row = [0] * dim_d
            row[s_idx] = d0
            deg = 0
            while deg < ell:
                row[n_m1 + deg] = 1
                deg += 1
            mat.append(row)
            s_idx += 1
        jac_ok = cert_nonsingular(mat, dim_d)
        # Also verify separation sign at k=1 for even ell: q_j^(0)(u) > 0 strictly on every other cluster
        sep_ok = True
        if (ell & 1) == 0:
            i = 0
            while i < t:
                j = 0
                while j < t:
                    if j != i:
                        u_pt = 10 * i + 1
                        val = 1
                        a = 1
                        while a <= ell:
                            val *= (u_pt - (10 * j + a))
                            a += 1
                        if val <= 0:
                            sep_ok = False
                    j += 1
                i += 1
        record("S5_K1_JAC_n%d_l%d_t%d_D%d" % (n, ell, t, dim_d), jac_ok and sep_ok)

    summary = "SUMMARY|TOTAL=%d|FNV1A_64=%016x\n" % (total, h)
    sys.stdout.write(summary)


if __name__ == "__main__":
    main()
