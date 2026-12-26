"""Exact F_2 verification for block upper-triangular Krylov annihilators."""


def mat_vec_mul(mat, vec, n):
    res = 0
    for r in range(n):
        row = mat[r]
        bits = row & vec
        parity = 0
        while bits:
            parity ^= bits & 1
            bits >>= 1
        if parity:
            res |= 1 << r
    return res


def poly_eval_vec(poly_bits, mat, vec, n):
    acc = 0
    cur = vec
    p = poly_bits
    while p:
        if p & 1:
            acc ^= cur
        p >>= 1
        if p:
            cur = mat_vec_mul(mat, cur, n)
    return acc


def poly_mul_f2(a, b):
    res = 0
    shift = 0
    bb = b
    while bb:
        if bb & 1:
            res ^= a << shift
        bb >>= 1
        shift += 1
    return res


def poly_deg(p):
    return p.bit_length() - 1


def poly_gcd_f2(a, b):
    while b:
        da = poly_deg(a)
        db = poly_deg(b)
        if da < db:
            a, b = b, a
            da, db = db, da
        while da >= db and a:
            a ^= b << (da - db)
            da = poly_deg(a)
        a, b = b, a
    return a


def krylov_annihilator(mat, vec, n):
    """Return (monic annihilator poly bitmask, dimension)."""
    if vec == 0:
        return 1, 0
    basis_vecs = []
    basis_pivots = []
    basis_polys = []
    cur_vec = vec
    cur_poly = 1
    for step in range(n + 1):
        v = cur_vec
        p = cur_poly
        for bvec, bpiv, bpoly in zip(basis_vecs, basis_pivots, basis_polys):
            if (v >> bpiv) & 1:
                v ^= bvec
                p ^= bpoly
        if v == 0:
            return p, len(basis_vecs)
        piv = (v & -v).bit_length() - 1
        basis_vecs.append(v)
        basis_pivots.append(piv)
        basis_polys.append(p)
        cur_vec = mat_vec_mul(mat, cur_vec, n)
        cur_poly <<= 1
    raise RuntimeError("Krylov basis exceeded ambient dimension")


def block_upper_2(t1, n1, t2, n2, c):
    """Build (n1+n2)x(n1+n2) block upper-triangular matrix [[t1, c], [0, t2]]."""
    mat = []
    for r in range(n1):
        mat.append(t1[r] | (c[r] << n1))
    for r in range(n2):
        mat.append(t2[r] << n1)
    return mat


def block_upper_3(t1, t2, t3, c12, c13, c23):
    """Build 6x6 block upper-triangular matrix over 2+2+2 blocks."""
    mat = []
    for r in range(2):
        mat.append(t1[r] | (c12[r] << 2) | (c13[r] << 4))
    for r in range(2):
        mat.append((t2[r] << 2) | (c23[r] << 4))
    for r in range(2):
        mat.append(t3[r] << 4)
    return mat


def delta_op_vec(poly_bits, t1, n1, t2, n2, c, v2):
    """Compute Delta_f(T1, T2; C) v2 = sum_{m>=1} f_m sum_{j=0}^{m-1} T1^j C T2^{m-1-j} v2."""
    deg = poly_deg(poly_bits)
    if deg <= 0:
        return 0
    t2_pows = [v2]
    for _ in range(deg - 1):
        t2_pows.append(mat_vec_mul(t2, t2_pows[-1], n2))
    acc = 0
    for m in range(1, deg + 1):
        if (poly_bits >> m) & 1:
            term = 0
            for j in range(m):
                w = mat_vec_mul(c, t2_pows[m - 1 - j], n2)
                for _ in range(j):
                    w = mat_vec_mul(t1, w, n1)
                term ^= w
            acc ^= term
    return acc


def minimal_poly_2x2(t):
    """Minimal polynomial of a 2x2 F_2 matrix."""
    p_e1, _ = krylov_annihilator(t, 1, 2)
    p_e2, _ = krylov_annihilator(t, 2, 2)
    g = poly_gcd_f2(p_e1, p_e2)
    prod = poly_mul_f2(p_e1, p_e2)
    # exact division prod / g in F_2[z]
    q = 0
    dg = poly_deg(g)
    while prod:
        dp = poly_deg(prod)
        if dp < dg:
            break
        shift = dp - dg
        q ^= 1 << shift
        prod ^= g << shift
    return q


def run_verification():
    # Canonical 2x2 F_2 operators covering distinct minimal polynomials:
    # A: nilpotent Jordan block [[0, 1], [0, 0]] (z^2)
    # B: identity [[1, 0], [0, 1]] (z + 1)
    # C0: companion [[0, 1], [1, 1]] (z^2 + z + 1)
    # D: [[1, 1], [0, 0]] (z(z + 1))
    ops2 = [
        [2, 0],  # z^2
        [1, 2],  # z + 1
        [2, 3],  # z^2 + z + 1
        [3, 0],  # z(z + 1)
    ]
    c_mats = [
        [0, 0],  # zero coupling
        [1, 0],  # e1 <- e1'
        [2, 1],  # off-diag + diag
        [3, 2],  # full rank coupling
    ]
    vecs2 = [0, 1, 2, 3]

    total_2x2 = 0
    direct_sum_recovered = 0
    super_lcm_hits = 0
    sub_lcm_hits = 0
    zero_v1_expansion_hits = 0

    for t1 in ops2:
        m1_deg = poly_deg(minimal_poly_2x2(t1))
        for t2 in ops2:
            for c in c_mats:
                is_zero_c = (c[0] == 0 and c[1] == 0)
                t_full = block_upper_2(t1, 2, t2, 2, c)
                for v1 in vecs2:
                    for v2 in vecs2:
                        v_full = v1 | (v2 << 2)
                        p_full, dim_full = krylov_annihilator(t_full, v_full, 4)
                        p1, deg1 = krylov_annihilator(t1, v1, 2)
                        p2, deg2 = krylov_annihilator(t2, v2, 2)
                        v1_tilde = poly_eval_vec(p2, t1, v1, 2) ^ delta_op_vec(p2, t1, 2, t2, 2, c, v2)
                        p_tilde, deg_tilde = krylov_annihilator(t1, v1_tilde, 2)
                        p_expected = poly_mul_f2(p2, p_tilde)
                        if p_full != p_expected or dim_full != deg2 + deg_tilde:
                            raise RuntimeError("Theorem 1 factorization mismatch")
                        if dim_full < deg2 or dim_full > deg2 + m1_deg:
                            raise RuntimeError("Dimension bound violated")

                        g12 = poly_gcd_f2(p1, p2)
                        dim_lcm = deg1 + deg2 - poly_deg(g12)
                        if is_zero_c:
                            if dim_full != dim_lcm:
                                raise RuntimeError("Direct-sum recovery mismatch")
                            direct_sum_recovered += 1
                        else:
                            if dim_full > dim_lcm:
                                super_lcm_hits += 1
                                if v1 == 0:
                                    zero_v1_expansion_hits += 1
                            elif dim_full < dim_lcm:
                                sub_lcm_hits += 1
                        total_2x2 += 1

    # Explicit 3-block (6x6) upper-triangular recurrence checks
    k3_checks = 0
    triples_ops = [
        ([2, 0], [3, 0], [1, 2]),
        ([2, 3], [2, 0], [3, 0]),
        ([3, 0], [2, 3], [2, 0]),
        ([1, 2], [2, 3], [3, 0]),
    ]
    c_triples = [
        ([1, 0], [0, 2], [2, 1]),
        ([3, 2], [1, 1], [0, 3]),
        ([0, 1], [2, 0], [1, 2]),
    ]
    for t1, t2, t3 in triples_ops:
        for c12, c13, c23 in c_triples:
            t_full = block_upper_3(t1, t2, t3, c12, c13, c23)
            for v1 in (1, 2, 3):
                for v2 in (1, 3):
                    for v3 in (1, 2):
                        v_full = v1 | (v2 << 2) | (v3 << 4)
                        p_full, dim_full = krylov_annihilator(t_full, v_full, 6)
                        p3, _ = krylov_annihilator(t3, v3, 2)
                        w2 = poly_eval_vec(p3, t_full, v_full, 6)
                        if (w2 >> 4) != 0:
                            raise RuntimeError("Stage 3 annihilation failed")
                        v2_tilde = (w2 >> 2) & 3
                        q2, _ = krylov_annihilator(t2, v2_tilde, 2)
                        p23 = poly_mul_f2(p3, q2)
                        w1 = poly_eval_vec(p23, t_full, v_full, 6)
                        if (w1 >> 2) != 0:
                            raise RuntimeError("Stage 2 annihilation failed")
                        v1_tilde = w1 & 3
                        q1, _ = krylov_annihilator(t1, v1_tilde, 2)
                        p123 = poly_mul_f2(p23, q1)
                        if p_full != p123 or dim_full != poly_deg(p123):
                            raise RuntimeError("3-block recurrence mismatch")
                        k3_checks += 1

    # Residue-tuple count check: #{f(T)v : f in F_2[z]} == 2^(dim K(T,v))
    compat_checks = 0
    for t1 in ([2, 0], [3, 0]):
        for t2 in ([2, 0], [3, 0]):
            t_full = block_upper_2(t1, 2, t2, 2, [1, 0])
            for v1 in (1, 3):
                for v2 in (1, 2):
                    v_full = v1 | (v2 << 2)
                    _, dim_full = krylov_annihilator(t_full, v_full, 4)
                    seen = set()
                    for f_bits in range(1 << 4):
                        seen.add(poly_eval_vec(f_bits, t_full, v_full, 4))
                    if len(seen) != (1 << dim_full):
                        raise RuntimeError("Orbit cardinality mismatch")
                    compat_checks += 1

    # Negative controls:
    # 1) Super-LCM expansion: T1=z^2, T2=z+1, C=I, v1=0, v2=e1 -> dim_lcm=1, dim_full=3
    t_nc1 = block_upper_2([2, 0], 2, [1, 2], 2, [1, 2])
    p_nc1, d_nc1 = krylov_annihilator(t_nc1, 0 | (2 << 2), 4)
    if d_nc1 != 3 or p_nc1 != 12:  # (z+1)*z^2 = z^3 + z^2 = 0b1100 = 12
        raise RuntimeError("Negative control 1 failed")

    # 2) Sub-LCM cancellation: T1=z^2 ([[0,1],[0,0]]), T2=z+1 ([[1,0],[0,1]]),
    #    p2 = z+1, C = [[1,0],[0,0]], v1=e1, v2=e1 -> p2(T1)v1 = v1 = e1, Delta_p2 v2 = C v2 = e1
    #    so v1_tilde = e1 ^ e1 = 0 -> dim_full = deg(p2) = 1 < dim_lcm = 2
    t_nc2 = block_upper_2([2, 0], 2, [1, 2], 2, [1, 0])
    p_nc2, d_nc2 = krylov_annihilator(t_nc2, 1 | (1 << 2), 4)
    if d_nc2 != 1 or p_nc2 != 3:  # z + 1 = 0b11 = 3
        raise RuntimeError("Negative control 2 failed")

    print(
        f"TRI_KRYLOV_PASS systems_2x2={total_2x2} direct_sum={direct_sum_recovered} "
        f"super_lcm={super_lcm_hits} zero_v1_exp={zero_v1_expansion_hits} "
        f"sub_lcm={sub_lcm_hits} k3_checks={k3_checks} compat_checks={compat_checks} neg_ctrl=2"
    )


if __name__ == "__main__":
    run_verification()
