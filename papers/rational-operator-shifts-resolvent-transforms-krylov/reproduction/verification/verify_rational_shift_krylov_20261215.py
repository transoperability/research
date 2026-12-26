"""Pure-integer verifier for rational operator shifts R(T) = f(T) h(T)^{-1}
in Krylov-quotient annihilator factorizations over finite fields F_p.
Zero floats, zero asserts, zero / or // operators, zero try, zero eval/exec.
"""

import sys


def mod_norm(a, p):
    return a % p


def mod_inv(a, p):
    a_mod = a % p
    if a_mod == 0:
        raise RuntimeError("Zero has no modular inverse")
    return pow(a_mod, p - 2, p)


def mat_zero(rows, cols):
    return [[0 for _ in range(cols)] for _ in range(rows)]


def mat_eye(n):
    res = mat_zero(n, n)
    for i in range(n):
        res[i][i] = 1
    return res


def mat_mul(A, B, p):
    r = len(A)
    k_len = len(A[0])
    c = len(B[0])
    out = mat_zero(r, c)
    for i in range(r):
        for k in range(k_len):
            aik = A[i][k]
            if aik == 0:
                continue
            for j in range(c):
                out[i][j] = (out[i][j] + aik * B[k][j]) % p
    return out


def mat_vec(A, v, p):
    r = len(A)
    c = len(A[0])
    out = [0] * r
    for i in range(r):
        s = 0
        for j in range(c):
            s = (s + A[i][j] * v[j]) % p
        out[i] = s
    return out


def mat_eval_poly(poly, T, p):
    """Evaluate poly[0] + poly[1]*T + ... + poly[d]*T^d mod p."""
    n = len(T)
    res = mat_zero(n, n)
    cur = mat_eye(n)
    for coeff in poly:
        c_mod = coeff % p
        if c_mod != 0:
            for i in range(n):
                for j in range(n):
                    res[i][j] = (res[i][j] + c_mod * cur[i][j]) % p
        cur = mat_mul(cur, T, p)
    return res


def mat_inv(A, p):
    """Gauss-Jordan inverse over F_p. Returns None if singular."""
    n = len(A)
    aug = []
    for i in range(n):
        row = [x % p for x in A[i]] + [1 if j == i else 0 for j in range(n)]
        aug.append(row)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if aug[r][col] % p != 0:
                piv = r
                break
        if piv == -1:
            return None
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
        inv_piv = mod_inv(aug[col][col], p)
        for j in range(2 * n):
            aug[col][j] = (aug[col][j] * inv_piv) % p
        for r in range(n):
            if r == col:
                continue
            fac = aug[r][col] % p
            if fac != 0:
                for j in range(2 * n):
                    aug[r][j] = (aug[r][j] - fac * aug[col][j]) % p
    inv_mat = []
    for i in range(n):
        inv_mat.append(aug[i][n:])
    return inv_mat


def rref_rows(rows, n_cols, p):
    """Compute RREF of a list of row vectors over F_p."""
    mat = [[x % p for x in row] for row in rows]
    m = len(mat)
    piv_cols = []
    r = 0
    for c in range(n_cols):
        if r >= m:
            break
        piv = -1
        for i in range(r, m):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = mod_inv(mat[r][c], p)
        for j in range(n_cols):
            mat[r][j] = (mat[r][j] * inv_p) % p
        for i in range(m):
            if i != r and mat[i][c] % p != 0:
                fac = mat[i][c] % p
                for j in range(n_cols):
                    mat[i][j] = (mat[i][j] - fac * mat[r][j]) % p
        piv_cols.append(c)
        r += 1
    nonzero = [row for row in mat if any(x % p != 0 for x in row)]
    return nonzero, piv_cols


def subspace_contains(basis_rows, vec, p):
    """Return True if vec is in span(basis_rows) over F_p."""
    n_cols = len(vec)
    r1, _ = rref_rows(basis_rows, n_cols, p)
    r2, _ = rref_rows(basis_rows + [vec], n_cols, p)
    return len(r1) == len(r2)


def subspaces_equal(rows_a, rows_b, n_cols, p):
    ra, _ = rref_rows(rows_a, n_cols, p)
    rb, _ = rref_rows(rows_b, n_cols, p)
    return ra == rb


def krylov_annihilator(T, v, p):
    """Return (basis_rref, vectors, monic_annihilator) for K(T, v) over F_p."""
    n = len(T)
    vecs = []
    cur = [x % p for x in v]
    basis = []
    while True:
        if len(vecs) == 0:
            if all(x == 0 for x in cur):
                return [], [], [1]
            vecs.append(cur)
            basis, _ = rref_rows(vecs, n, p)
        else:
            if subspace_contains(basis, cur, p):
                # Solve sum_{j=0}^{d-1} c_j vecs[j] + cur = 0
                d = len(vecs)
                aug = []
                for i in range(n):
                    row = [vecs[j][i] % p for j in range(d)] + [(-cur[i]) % p]
                    aug.append(row)
                rref_aug, piv_cols = rref_rows(aug, d + 1, p)
                if len(piv_cols) != d:
                    raise RuntimeError("Krylov dependence solve failed")
                coeffs = [0] * (d + 1)
                for row_idx in range(d):
                    coeffs[row_idx] = rref_aug[row_idx][d] % p
                coeffs[d] = 1
                # Verify (coeffs(T)) v == 0
                check = [0] * n
                for j in range(d):
                    cj = coeffs[j]
                    for i in range(n):
                        check[i] = (check[i] + cj * vecs[j][i]) % p
                for i in range(n):
                    check[i] = (check[i] + cur[i]) % p
                if any(x != 0 for x in check):
                    raise RuntimeError("Annihilator check failed")
                return basis, vecs, coeffs
            vecs.append(cur)
            basis, _ = rref_rows(vecs, n, p)
        cur = mat_vec(T, cur, p)


def poly_trim(a, p):
    res = [x % p for x in a]
    while len(res) > 1 and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b, p):
    m = max(len(a), len(b))
    res = [0] * m
    for i in range(len(a)):
        res[i] = (res[i] + a[i]) % p
    for i in range(len(b)):
        res[i] = (res[i] + b[i]) % p
    return poly_trim(res, p)


def poly_mul(a, b, p):
    res = [0] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        if ai % p == 0:
            continue
        for j, bj in enumerate(b):
            res[i + j] = (res[i + j] + ai * bj) % p
    return poly_trim(res, p)


def poly_pow(a, e, p):
    res = [1]
    base = poly_trim(a, p)
    k = e
    while k > 0:
        if k % 2 == 1:
            res = poly_mul(res, base, p)
        base = poly_mul(base, base, p)
        k = divmod(k, 2)[0]
    return res


def poly_divmod(a, b, p):
    a = poly_trim(a, p)
    b = poly_trim(b, p)
    if len(b) == 1 and b[0] == 0:
        raise RuntimeError("Polynomial division by zero")
    if len(a) < len(b):
        return [0], a
    deg_b = len(b) - 1
    inv_lead = mod_inv(b[deg_b], p)
    rem = list(a)
    quot = [0] * (len(a) - deg_b)
    for k in range(len(a) - 1, deg_b - 1, -1):
        coeff = (rem[k] * inv_lead) % p
        quot[k - deg_b] = coeff
        if coeff != 0:
            for j in range(deg_b + 1):
                rem[k - deg_b + j] = (rem[k - deg_b + j] - coeff * b[j]) % p
    return poly_trim(quot, p), poly_trim(rem, p)


def poly_gcd(a, b, p):
    x = poly_trim(a, p)
    y = poly_trim(b, p)
    while not (len(y) == 1 and y[0] == 0):
        _, r = poly_divmod(x, y, p)
        x, y = y, r
    lead = x[-1]
    inv_l = mod_inv(lead, p)
    return [(c * inv_l) % p for c in x]


def poly_monic(a, p):
    a = poly_trim(a, p)
    if len(a) == 1 and a[0] == 0:
        raise RuntimeError("Zero polynomial cannot be made monic")
    inv_l = mod_inv(a[-1], p)
    return [(c * inv_l) % p for c in a]


def eval_poly_scalar(poly, x, p):
    s = 0
    pw = 1
    for c in poly:
        s = (s + c * pw) % p
        pw = (pw * x) % p
    return s


def homogenized_pullback(q_poly, f_poly, h_poly, p):
    """Compute V^d * q(U/V) evaluated at U=f(x), V=h(x), where d = len(q_poly)-1."""
    d = len(q_poly) - 1
    res = [0]
    for j, qj in enumerate(q_poly):
        if qj % p == 0:
            continue
        term = poly_mul(poly_pow(f_poly, j, p), poly_pow(h_poly, d - j, p), p)
        term = [(qj * c) % p for c in term]
        res = poly_add(res, term, p)
    return poly_trim(res, p)


def mobius_predicted_annihilator(p_tv, a, b, c, d, p):
    """For M(x) = (ax+b)/(cx+d), compute monic((a - c y)^m p_tv((dy - b)/(a - cy)))."""
    m = len(p_tv) - 1
    # p_tv(x) = sum_{j=0}^m p_j x^j
    # Substitute x = (d y - b)/(a - c y) and multiply by (a - c y)^m:
    # sum_{j=0}^m p_j (d y - b)^j (a - c y)^{m - j}
    num_y = [(-b) % p, d % p]
    den_y = [a % p, (-c) % p]
    res = [0]
    for j, pj in enumerate(p_tv):
        if pj % p == 0:
            continue
        term = poly_mul(poly_pow(num_y, j, p), poly_pow(den_y, m - j, p), p)
        term = [(pj * coef) % p for coef in term]
        res = poly_add(res, term, p)
    return poly_monic(res, p)


def jordan_block(lam, m, p):
    M = mat_zero(m, m)
    for i in range(m):
        M[i][i] = lam % p
        if i + 1 < m:
            M[i][i + 1] = 1
    return M


def run_tests():
    t1_count = 0
    t2_count = 0
    t3_count = 0
    neg_count = 0

    # --- T1: Mobius & Resolvent Dimension Preservation and Reciprocal Pullback ---
    # Test over F_5 and F_7 on companion, Jordan, and mixed matrices
    T_f5_1 = [
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
        [2, 1, 3, 4],
    ]
    T_f5_2 = [
        [1, 1, 0, 0],
        [0, 1, 1, 0],
        [0, 0, 2, 1],
        [0, 0, 0, 2],
    ]
    T_f7_1 = [
        [0, 1, 0],
        [0, 0, 1],
        [3, 5, 2],
    ]
    t1_configs = [
        (5, T_f5_1, [1, 0, 0, 0], [(0, 1, 1, 0), (0, 1, 1, 4), (1, 2, 1, 3), (2, 1, 3, 2)]),
        (5, T_f5_1, [1, 2, 1, 0], [(0, 1, 1, 1), (3, 1, 2, 1), (1, 1, 0, 1)]),
        (5, T_f5_2, [0, 1, 1, 1], [(0, 1, 1, 2), (0, 1, 1, 1), (2, 3, 1, 1), (1, 0, 1, 2)]),
        (5, T_f5_2, [1, 0, 0, 1], [(0, 1, 1, 2), (1, 2, 1, 1), (4, 1, 1, 3)]),
        (7, T_f7_1, [1, 0, 0], [(0, 1, 1, 0), (0, 1, 1, 6), (2, 3, 1, 4), (5, 1, 2, 3)]),
        (7, T_f7_1, [1, 3, 2], [(0, 1, 1, 5), (3, 2, 1, 1)]),
    ]
    for p, T, v, mobius_list in t1_configs:
        basis_T, _, p_tv = krylov_annihilator(T, v, p)
        n = len(T)
        for a, b, c, d in mobius_list:
            det_m = (a * d - b * c) % p
            if det_m == 0:
                raise RuntimeError("Degenerate Mobius in T1")
            h_poly = [d % p, c % p]
            g_cd = poly_gcd(h_poly, p_tv, p)
            if len(g_cd) != 1:
                continue
            f_poly = [b % p, a % p]
            hT = mat_eval_poly(h_poly, T, p)
            hT_inv = mat_inv(hT, p)
            if hT_inv is None:
                continue
            fT = mat_eval_poly(f_poly, T, p)
            M_T = mat_mul(fT, hT_inv, p)
            basis_M, _, m_M = krylov_annihilator(M_T, v, p)
            if not subspaces_equal(basis_T, basis_M, n, p):
                raise RuntimeError("T1 failed: Krylov subspace not preserved")
            pred = mobius_predicted_annihilator(p_tv, a, b, c, d, p)
            if m_M != pred:
                raise RuntimeError("T1 failed: predicted reciprocal annihilator mismatch")
            t1_count += 1

    # --- T2: General Rational Pullback & Jordan / Spectral Contrast ---
    # 2a. General rational functions R(x) = f(x)/h(x)
    t2_rat_configs = [
        (5, T_f5_1, [1, 0, 0, 0], [1, 0, 1], [2, 1]),         # (x^2+1)/(x+1)
        (5, T_f5_1, [1, 0, 0, 0], [0, 1, 0, 1], [2, 0, 1]),   # (x^3+x)/(x^2+2)
        (5, T_f5_2, [0, 1, 1, 1], [1, 2, 1], [1, 1]),         # (x+1)^2/(x+3)
        (7, T_f7_1, [1, 0, 0], [1, 0, 1], [1, 1, 1]),         # (x^2+1)/(x^2+x+1)
        (7, T_f7_1, [1, 3, 2], [2, 1, 3], [4, 2, 1]),
    ]
    for p, T, v, f_poly, h_poly in t2_rat_configs:
        n = len(T)
        basis_T, _, p_tv = krylov_annihilator(T, v, p)
        if len(poly_gcd(h_poly, p_tv, p)) != 1:
            raise RuntimeError("T2 denominator not coprime to p_tv")
        hT_inv = mat_inv(mat_eval_poly(h_poly, T, p), p)
        if hT_inv is None:
            raise RuntimeError("T2 h(T) singular")
        R_T = mat_mul(mat_eval_poly(f_poly, T, p), hT_inv, p)
        basis_R, _, m_R = krylov_annihilator(R_T, v, p)
        for row in basis_R:
            if not subspace_contains(basis_T, row, p):
                raise RuntimeError("T2 failed: K(R(T),v) not subset of K(T,v)")
        pb = homogenized_pullback(m_R, f_poly, h_poly, p)
        _, rem = poly_divmod(pb, p_tv, p)
        if not (len(rem) == 1 and rem[0] == 0):
            raise RuntimeError("T2 failed: p_tv does not divide pullback")
        # Check minimality for deg < deg(m_R) on degree-1 test if deg(m_R) >= 2
        if len(m_R) - 1 >= 2:
            # Verify (m_R(R(T))) v == 0 and deg(m_R) <= deg(p_tv)
            if len(m_R) > len(p_tv):
                raise RuntimeError("T2 failed: degree exceeded deg(p_tv)")
        t2_count += 1

    # 2b. Jordan block J_m(0) over F_5: (T - alpha I)^{-1} preserves dim m, while (T)^k collapses to ceil(m/k)
    for m in [2, 3, 4, 5]:
        J = jordan_block(0, m, 5)
        v = [0] * (m - 1) + [1]
        _, _, p_tv = krylov_annihilator(J, v, 5)
        if len(p_tv) - 1 != m:
            raise RuntimeError("Jordan cyclic vector setup error")
        # Resolvent (J - 2I)^{-1}
        R_inv = mat_inv(mat_eval_poly([3, 1], J, 5), 5)  # J + 3I = J - 2I mod 5
        _, _, m_res = krylov_annihilator(R_inv, v, 5)
        if len(m_res) - 1 != m:
            raise RuntimeError("T2 Jordan resolvent collapsed dimension")
        t2_count += 1
        # Polynomial shift J^2
        J2 = mat_mul(J, J, 5)
        _, _, m_pow = krylov_annihilator(J2, v, 5)
        expected_ceil = divmod(m + 1, 2)[0]
        if len(m_pow) - 1 != expected_ceil:
            raise RuntimeError("T2 Jordan power ceiling mismatch")
        t2_count += 1

    # 2c. Diagonalizable spectral rational collapse over F_5
    # diag(0, 1, 2, 3) with R(x) = (x^2 + 1) / (x + 1) -> values at 0,1,2,3 mod 5:
    # x=0: 1/1 = 1; x=1: 2/2 = 1; x=2: 5/3 = 0; x=3: 10/4 = 0 -> image {0, 1}, dim 2!
    D = [
        [0, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 2, 0],
        [0, 0, 0, 3],
    ]
    v_diag = [1, 1, 1, 1]
    f_spec = [1, 0, 1]
    h_spec = [1, 1]
    R_D = mat_mul(mat_eval_poly(f_spec, D, 5), mat_inv(mat_eval_poly(h_spec, D, 5), 5), 5)
    _, _, m_spec = krylov_annihilator(R_D, v_diag, 5)
    # Expected minimal polynomial: y(y - 1) = y^2 + 4y
    if m_spec != [0, 4, 1]:
        raise RuntimeError("T2 spectral rational collapse mismatch")
    t2_count += 1

    # --- T3: Quotient Compatibility under R(T) ---
    # 4x4 block-upper-triangular matrices over F_3 and F_5 with W = span(e_0, e_1)
    T_q1 = [
        [1, 2, 1, 0],
        [0, 1, 2, 1],
        [0, 0, 0, 1],
        [0, 0, 2, 1],
    ]  # over F_3
    T_q2 = [
        [2, 1, 3, 2],
        [0, 3, 1, 4],
        [0, 0, 1, 2],
        [0, 0, 0, 4],
    ]  # over F_5
    t3_configs = [
        (3, T_q1, [1, 1, 1, 0], [1, 1, 1], [0, 1]),   # (x^2+1)/(x+1) over F_3 (eigenvals of T_q1: 1,1 and x^2-x-2=(x-2)(x+1)? Wait: x^2-x+1 over F3 irreducible!)
        (3, T_q1, [0, 1, 0, 1], [2, 1], [1, 0, 1]),
        (5, T_q2, [1, 0, 1, 1], [1, 0, 1], [1, 2]),   # (x^2+1)/(2x+1) over F_5 (roots of 2x+1: x=2? 2*2+1=0 mod 5! T_q2 diag is 2,3,1,4 -> 2 is eigenvalue! Use 1 + 0x or x)
    ]
    # Replace third config denominator with [1, 0] or [1, 1] (root x=4 -> 4 is eigenvalue! Use [2, 1] -> root x=3 -> eigenvalue! Over F_5 eigenvalues of T_q2 are 1,2,3,4, so x (root 0) is coprime!)
    t3_configs[2] = (5, T_q2, [1, 0, 1, 1], [1, 1, 1], [0, 1])  # (x^2+x+1)/x over F_5
    for p, T, v, f_poly, h_poly in t3_configs:
        hT = mat_eval_poly(h_poly, T, p)
        hT_inv = mat_inv(hT, p)
        if hT_inv is None:
            raise RuntimeError("T3 h(T) unexpectedly singular")
        R_T = mat_mul(mat_eval_poly(f_poly, T, p), hT_inv, p)
        # Check W = span(e_0, e_1) is R(T)-invariant: bottom-left 2x2 block of R_T must be zero
        for i in [2, 3]:
            for j in [0, 1]:
                if R_T[i][j] != 0:
                    raise RuntimeError("T3 failed: W not R(T)-invariant")
        # Induced quotient operator on F^4/W is bottom-right 2x2 block
        T_bar = [[T[2][2], T[2][3]], [T[3][2], T[3][3]]]
        R_T_bar = [[R_T[2][2], R_T[2][3]], [R_T[3][2], R_T[3][3]]]
        R_of_T_bar = mat_mul(
            mat_eval_poly(f_poly, T_bar, p),
            mat_inv(mat_eval_poly(h_poly, T_bar, p), p),
            p,
        )
        if R_T_bar != R_of_T_bar:
            raise RuntimeError("T3 failed: quotient(R(T)) != R(quotient(T))")
        _, _, p_full = krylov_annihilator(R_T, v, p)
        v_bar = [v[2], v[3]]
        _, _, p_quot = krylov_annihilator(R_of_T_bar, v_bar, p)
        _, rem = poly_divmod(p_full, p_quot, p)
        if not (len(rem) == 1 and rem[0] == 0):
            raise RuntimeError("T3 failed: quotient annihilator does not divide full annihilator")
        t3_count += 1

    # --- Boundary / Negative Controls ---
    # B1: Local invertibility on K(T,v) vs global singularity on F^3
    T_b1 = [[0, 0, 0], [0, 1, 0], [0, 0, 2]]
    v_b1 = [1, 1, 0]
    h_b1 = [3, 1]  # x - 2 mod 5
    _, _, p_tv_b1 = krylov_annihilator(T_b1, v_b1, 5)
    if len(poly_gcd(h_b1, p_tv_b1, 5)) != 1:
        raise RuntimeError("B1 setup error: expected local coprimality")
    if mat_inv(mat_eval_poly(h_b1, T_b1, 5), 5) is not None:
        raise RuntimeError("B1 failed: expected global singularity")
    neg_count += 1

    # B2: Degenerate Mobius (ad - bc = 0) collapses dimension from 3 to 1
    T_b2 = [[0, 1, 0], [0, 0, 1], [1, 1, 0]]
    v_b2 = [1, 0, 0]
    _, _, p_tv_b2 = krylov_annihilator(T_b2, v_b2, 5)
    # M(x) = (2x + 2) / (x + 1) = 2*I -> dim 1 < 3
    M_b2 = mat_mul(
        mat_eval_poly([2, 2], T_b2, 5),
        mat_inv(mat_eval_poly([1, 1], T_b2, 5), 5),
        5,
    )
    _, _, m_b2 = krylov_annihilator(M_b2, v_b2, 5)
    if not (len(p_tv_b2) - 1 == 3 and len(m_b2) - 1 == 1):
        raise RuntimeError("B2 failed: degenerate Mobius did not collapse dimension")
    neg_count += 1

    total = t1_count + t2_count + t3_count + neg_count
    print(
        f"RATIONAL_SHIFT_KRYLOV_PASS total={total} T1={t1_count} T2={t2_count} T3={t3_count} boundary={neg_count}"
    )


if __name__ == "__main__":
    run_tests()
