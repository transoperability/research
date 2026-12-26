"""Pure-integer verification for confluent Vandermonde obstructions,
arbitrary-multiplicity Hermite kernels, and zero-divisor challenge collapse
over Z/nZ.
"""


def raise_fail(msg):
    raise RuntimeError(msg)


def mod_norm(x, n):
    _, r = divmod(x, n)
    return r


def gcd_int(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        _, r = divmod(a, b)
        a, b = b, r
    return a


def comb_int(n, k):
    if k < 0 or k > n:
        return 0
    if k > n - k:
        k = n - k
    num = 1
    den = 1
    for i in range(1, k + 1):
        num *= n - k + i
        den *= i
    q, r = divmod(num, den)
    if r != 0:
        raise_fail("comb_int non-exact division")
    return q


def poly_trim(p, n):
    res = [mod_norm(c, n) for c in p]
    while len(res) > 0 and res[-1] == 0:
        res.pop()
    return res


def poly_add(a, b, n):
    m = max(len(a), len(b))
    out = []
    for i in range(m):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_norm(va + vb, n))
    return poly_trim(out, n)


def poly_sub(a, b, n):
    m = max(len(a), len(b))
    out = []
    for i in range(m):
        va = a[i] if i < len(a) else 0
        vb = b[i] if i < len(b) else 0
        out.append(mod_norm(va - vb, n))
    return poly_trim(out, n)


def poly_mul(a, b, n):
    if not a or not b:
        return []
    out = [0] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            out[i + j] = mod_norm(out[i + j] + ca * cb, n)
    return poly_trim(out, n)


def poly_divmod_monic(a, b, n):
    if not b or b[-1] != 1:
        raise_fail("divisor must be monic")
    rem = [mod_norm(c, n) for c in a]
    deg_b = len(b) - 1
    if len(rem) < len(b):
        return [], poly_trim(rem, n)
    q = [0] * (len(rem) - deg_b)
    for k in range(len(rem) - 1, deg_b - 1, -1):
        coeff = mod_norm(rem[k], n)
        if coeff != 0:
            q[k - deg_b] = coeff
            for j in range(deg_b + 1):
                rem[k - deg_b + j] = mod_norm(rem[k - deg_b + j] - coeff * b[j], n)
    return poly_trim(q, n), poly_trim(rem, n)


def poly_hasse_eval(p, z, j, n):
    acc = 0
    for k in range(j, len(p)):
        c = comb_int(k, j)
        pw = pow(z, k - j, n)
        acc = mod_norm(acc + p[k] * c * pw, n)
    return acc


def vanishing_poly(zs, ms, n):
    v = [1]
    for z, m in zip(zs, ms):
        lin = [mod_norm(-z, n), 1]
        for _ in range(m):
            v = poly_mul(v, lin, n)
    return v


def det_exact_int(mat):
    """Bareiss fraction-free exact integer determinant."""
    m = len(mat)
    if m == 0:
        return 1
    a = [[mat[i][j] for j in range(m)] for i in range(m)]
    sign = 1
    prev_pivot = 1
    for k in range(m - 1):
        if a[k][k] == 0:
            swap_r = -1
            for r in range(k + 1, m):
                if a[r][k] != 0:
                    swap_r = r
                    break
            if swap_r == -1:
                return 0
            a[k], a[swap_r] = a[swap_r], a[k]
            sign = -sign
        piv = a[k][k]
        for i in range(k + 1, m):
            for j in range(k + 1, m):
                num = a[i][j] * piv - a[i][k] * a[k][j]
                q, rem = divmod(num, prev_pivot)
                if rem != 0:
                    raise_fail("Bareiss non-exact division")
                a[i][j] = q
        prev_pivot = piv
    return sign * a[m - 1][m - 1]


def build_hermite_matrix_int(zs, ms):
    M = sum(ms)
    rows = []
    for z, m in zip(zs, ms):
        for j in range(m):
            row = []
            for k in range(M):
                if k >= j:
                    row.append(comb_int(k, j) * (z ** (k - j)))
                else:
                    row.append(0)
            rows.append(row)
    return rows


def confluent_vandermonde_formula(zs, ms):
    prod = 1
    s = len(zs)
    for l in range(s):
        for r in range(l + 1, s):
            diff = zs[r] - zs[l]
            prod *= diff ** (ms[l] * ms[r])
    return prod


def count_hermite_kernel_exact(zs, ms, n):
    """Exact count of degree-<M polynomials in (Z/nZ)[X] vanishing on (zs, ms)."""
    M = sum(ms)
    rows = build_hermite_matrix_int(zs, ms)
    rows_mod = [[mod_norm(val, n) for val in row] for row in rows]
    # Enumerate (Z/nZ)^M for small M, n (here n^M <= 100000)
    total = n ** M
    if total > 100000:
        raise_fail("State space too large for exhaustive count")
    cnt = 0
    v_poly = vanishing_poly(zs, ms, n)
    non_div_cnt = 0
    for idx in range(total):
        tmp = idx
        coeffs = []
        for _ in range(M):
            tmp, c = divmod(tmp, n)
            coeffs.append(c)
        ok = True
        for row in rows_mod:
            acc = 0
            for k in range(M):
                acc = mod_norm(acc + row[k] * coeffs[k], n)
            if acc != 0:
                ok = False
                break
        if ok:
            cnt += 1
            u = poly_trim(coeffs, n)
            if u:
                _, rem = poly_divmod_monic(u, v_poly, n)
                if not rem:
                    raise_fail("Nonzero deg-<M polynomial cannot be divisible by monic V")
                non_div_cnt += 1
    if non_div_cnt != cnt - 1:
        raise_fail("False-positive count mismatch")
    return cnt


def verify_confluent_vandermonde():
    cases = [
        ([0, 3], [1, 2]),
        ([0, 3], [2, 2]),
        ([1, 4], [2, 3]),
        ([0, 3, 6], [1, 1, 1]),
        ([1, 2, 5], [2, 1, 2]),
        ([0, 2, 5, 9], [1, 2, 1, 1]),
    ]
    for zs, ms in cases:
        mat = build_hermite_matrix_int(zs, ms)
        d_mat = det_exact_int(mat)
        d_frm = confluent_vandermonde_formula(zs, ms)
        if d_mat != d_frm:
            raise_fail(f"Vandermonde mismatch for {zs}, {ms}: {d_mat} vs {d_frm}")
    # Also check binomial determinant det C(m1+k, j) == 1 for m1=1..5, m2=1..5
    for m1 in range(1, 6):
        for m2 in range(1, 6):
            bmat = [[comb_int(m1 + k, j) for k in range(m2)] for j in range(m2)]
            if det_exact_int(bmat) != 1:
                raise_fail(f"Binomial determinant != 1 at m1={m1}, m2={m2}")
    return len(cases)


def verify_ring_kernels_and_crt():
    # (zs, ms, n, expected_kernel_size)
    specs = [
        ([0, 3], [1, 2], 9, 9),
        ([0, 3], [2, 2], 9, 27),
        ([0, 3], [1, 2], 27, 9),
        ([0, 3, 6], [1, 1, 1], 9, 27),
        ([0, 3, 1], [1, 1, 1], 15, 3),
        ([1, 2, 4], [1, 1, 1], 15, 3),
        ([1, 2, 9], [1, 1, 1], 15, 1),
        ([0, 5], [1, 2], 25, 25),
    ]
    for zs, ms, n, exp_cnt in specs:
        got = count_hermite_kernel_exact(zs, ms, n)
        if got != exp_cnt:
            raise_fail(f"Kernel count mismatch for {zs}, {ms}, n={n}: got {got} != {exp_cnt}")

    # CRT check: n = 45 = 9 * 5, z = (0, 3), m = (1, 2)
    # mod 9 kernel = 9; mod 5: gcd(3, 5) = 1 -> kernel = 1; product = 9
    # Let's check n = 45, z = (0, 15), m = (1, 1) -> kernel = 15 (mod 9: 3, mod 5: 5)
    k_45 = count_hermite_kernel_exact([0, 15], [1, 1], 45)
    k_9 = count_hermite_kernel_exact([0, 15], [1, 1], 9)
    k_5 = count_hermite_kernel_exact([0, 15], [1, 1], 5)
    if k_45 != k_9 * k_5 or k_45 != 15:
        raise_fail("CRT kernel product mismatch at n=45")
    return len(specs) + 1


def verify_batched_zero_divisor_collapse():
    # Z/15Z, coprime points z=(1, 2) (diff=1, gcd=1) -> unique interpolants (kernel=1)
    n = 15
    zs = [1, 2]
    ms = [1, 1]
    if count_hermite_kernel_exact(zs, ms, n) != 1:
        raise_fail("Coprime points over Z/15Z should have trivial kernel")

    # Dishonest batching L=2 over Z/15Z:
    # P1(X) = X^3 + 2X + 1, P2(X) = X^3 + 4X + 2
    p1 = [1, 2, 0, 1]
    p2 = [2, 4, 0, 1]
    v = vanishing_poly(zs, ms, n)  # (X-1)(X-2) = X^2 - 3X + 2 mod 15
    q1, r1 = poly_divmod_monic(p1, v, n)
    q2, r2 = poly_divmod_monic(p2, v, n)

    # Dishonest shift: R1_tilde = R1 - 5*X (Wait: deg < 2), R2_tilde = R2 + 5*X
    # Wait: let's use constant D = [5] so R1_tilde = R1 - 5, R2_tilde = R2 + 5
    # Then Delta(gamma; X) = (R1 - R1_tilde) + gamma*(R2 - R2_tilde) = 5 - 5*gamma = 5*(1 - gamma)
    r1_tilde = poly_sub(r1, [5], n)
    r2_tilde = poly_add(r2, [5], n)

    bad_all = 0
    bad_units = 0
    unit_total = 0
    for gamma in range(n):
        f_claim = poly_add(poly_sub(p1, r1_tilde, n), poly_mul([gamma], poly_sub(p2, r2_tilde, n), n), n)
        _, rem = poly_divmod_monic(f_claim, v, n)
        is_unit = gcd_int(gamma, n) == 1
        if is_unit:
            unit_total += 1
        if not rem:
            bad_all += 1
            if is_unit:
                bad_units += 1

    # Expect bad_all == 5 (gamma in {1, 4, 7, 10, 13}) and bad_units == 4 ({1, 4, 7, 13} out of 8 units)
    if bad_all != 5 or bad_units != 4 or unit_total != 8:
        raise_fail(f"Unexpected Z/15Z collapse counts: bad_all={bad_all}, bad_units={bad_units}")

    # Negative control: honest R_tilde == R passes all 15/15 challenges
    honest_pass = 0
    for gamma in range(n):
        f_hon = poly_add(poly_sub(p1, r1, n), poly_mul([gamma], poly_sub(p2, r2, n), n), n)
        _, rem = poly_divmod_monic(f_hon, v, n)
        if not rem:
            honest_pass += 1
    if honest_pass != 15:
        raise_fail("Honest batched check failed over Z/15Z")

    # Negative control: coprime shift D = [1] (not a zero divisor) has only 1 bad challenge (gamma=1)
    r1_cop = poly_sub(r1, [1], n)
    r2_cop = poly_add(r2, [1], n)
    cop_bad = 0
    for gamma in range(n):
        f_cop = poly_add(poly_sub(p1, r1_cop, n), poly_mul([gamma], poly_sub(p2, r2_cop, n), n), n)
        _, rem = poly_divmod_monic(f_cop, v, n)
        if not rem:
            cop_bad += 1
    if cop_bad != 1:
        raise_fail(f"Coprime shift should have 1 bad challenge, got {cop_bad}")

    return bad_all, bad_units, unit_total


def main():
    v_cases = verify_confluent_vandermonde()
    k_cases = verify_ring_kernels_and_crt()
    bad_all, bad_units, unit_total = verify_batched_zero_divisor_collapse()
    print(
        f"CONFLUENT_RING_HERMITE_PASS vandermonde_cases={v_cases} "
        f"kernel_crt_cases={k_cases} z15_bad_all={bad_all}/15 "
        f"z15_bad_units={bad_units}/{unit_total} positive_controls=2 negative_controls=2"
    )


if __name__ == "__main__":
    main()
