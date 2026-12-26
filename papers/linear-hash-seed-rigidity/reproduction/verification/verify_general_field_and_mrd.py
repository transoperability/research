#!/usr/bin/env python3
"""
Standalone exact integer verifier for:
1. Theorem 1 over general prime fields F_r (r in {3, 5}) on both sides of n = 2m
2. Theorem 2 (rigidity phase transition at n = 2m): explicit kernel-swap
   optimal families for n < 2m whose zero-collision set Z' is not a subspace
3. Theorem 3 (MRD bijection and non-additive Hall nearfield family {0} U Q_8
   over F_3^{2x2} at (r, n, m) = (3, 4, 2))
4. Negative validation checks (broken MRD rank distance and sub-minimum M)

Pure Python 3 standard library, -I -B -O safe, 0 assert, 0 float literals,
0 division operators.
"""
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def poly_mul_mod(a, b, mod_poly, p):
    """Multiply polynomials over F_p modulo monic mod_poly (list of coeffs low->high)."""
    deg = len(mod_poly) - 1
    res = [0] * (2 * deg)
    for i, ai in enumerate(a):
        if ai:
            for j, bj in enumerate(b):
                if bj:
                    res[i + j] = (res[i + j] + ai * bj) % p
    for i in range(len(res) - 1, deg - 1, -1):
        c = res[i]
        if c:
            for j in range(deg):
                res[i - deg + j] = (res[i - deg + j] - c * mod_poly[j]) % p
            res[i] = 0
    return tuple(res[:deg])


def all_tuples(p, length):
    if length == 0:
        return [()]
    sub = all_tuples(p, length - 1)
    out = []
    for x in sub:
        for d in range(p):
            out.append(x + (d,))
    return out


def vec_add(u, v, p):
    return tuple((a + b) % p for a, b in zip(u, v))


def vec_dot(u, v, p):
    s = 0
    for a, b in zip(u, v):
        s = (s + a * b) % p
    return s


def build_woelfel_fp(p, k, m, mod_poly):
    """Construct Woelfel linear universal family F_p^{k+m} -> F_p^m via F_{p^deg}."""
    deg = len(mod_poly) - 1
    if deg != max(k, m):
        fail("mod_poly degree mismatch")
    elems = all_tuples(p, deg)
    zero_deg = (0,) * deg
    # Verify mod_poly defines a field (nonzero elements permute under multiplication)
    for u in elems:
        if u == zero_deg:
            continue
        imgs = {poly_mul_mod(u, s, mod_poly, p) for s in elems}
        if len(imgs) != len(elems):
            fail("Polynomial is not irreducible over F_" + str(p))
    # Build kernels K_s = {(u, -pi(s * iota(u))) : u in F_p^k}
    u_space = all_tuples(p, k)
    kernels = []
    for s in elems:
        ker = set()
        for u in u_space:
            u_emb = u + (0,) * (deg - k)
            prod = poly_mul_mod(s, u_emb, mod_poly, p)
            v = tuple((-prod[j]) % p for j in range(m))
            ker.add(u + v)
        kernels.append(ker)
    return kernels


def check_prime_field_case(p, k, m, mod_poly):
    n = k + m
    q = p ** m
    width = p ** k
    seed_count = max(q, width)
    kernels = build_woelfel_fp(p, k, m, mod_poly)
    if len(kernels) != seed_count:
        fail("Seed count mismatch")
    all_v = all_tuples(p, n)
    zero_n = (0,) * n
    # Collision spectrum
    spec = {}
    for x in all_v:
        if x == zero_n:
            continue
        d = sum(1 for ker in kernels if x in ker)
        spec[d] = spec.get(d, 0) + 1
    expected_nonzero_deg = p ** max(0, k - m)
    expected_spec = {0: q - 1, expected_nonzero_deg: (p ** n) - q}
    if spec != expected_spec:
        fail("Collision spectrum mismatch for p=" + str(p) + " k=" + str(k) + " m=" + str(m))
    # Pairwise intersection size
    exp_inter = p ** max(0, k - m)
    for i in range(len(kernels)):
        for j in range(i + 1, len(kernels)):
            if len(kernels[i] & kernels[j]) != exp_inter:
                fail("Pairwise intersection size mismatch")
    # If k >= m (n >= 2m), verify dual partition and hole == Z^\perp
    if k >= m:
        duals = []
        for ker in kernels:
            duals.append({y for y in all_v if all(vec_dot(y, x, p) == 0 for x in ker)})
        seen = {zero_n}
        for dset in duals:
            if len(dset) != q:
                fail("Dual dimension mismatch")
            if (seen & dset) != {zero_n}:
                fail("Dual subspaces overlap nontrivially")
            seen |= dset
        hole = (set(all_v) - seen) | {zero_n}
        z_set = {zero_n} | {x for x in all_v if x != zero_n and all(x not in ker for ker in kernels)}
        z_perp = {y for y in all_v if all(vec_dot(y, x, p) == 0 for x in z_set)}
        if hole != z_perp or len(hole) != width:
            fail("Hole subspace mismatch with Z^perp")
    return kernels, all_v, zero_n


def check_nonsubspace_swap(p, k, m, mod_poly):
    """Verify Theorem 2: for k < m, swapping K_0 with a k-subspace K' subseteq Z yields
    an optimal family whose zero-collision set Z' is not a linear subspace."""
    if not (1 <= k < m):
        fail("Swap test requires 1 <= k < m")
    kernels, all_v, zero_n = check_prime_field_case(p, k, m, mod_poly)
    n = k + m
    q = p ** m
    z_set = {zero_n} | {x for x in all_v if x != zero_n and all(x not in ker for ker in kernels)}
    # Pick a k-dimensional subspace K' inside Z = {0}^k x F_p^m: first k coords of v
    u_zero = (0,) * k
    k_prime = {u_zero + v_head + (0,) * (m - k) for v_head in all_tuples(p, k)}
    if not k_prime.issubset(z_set) or len(k_prime) != p ** k:
        fail("K' construction failed")
    swapped = [k_prime] + kernels[1:]
    # Verify swapped family still has pairwise trivial intersection
    for i in range(len(swapped)):
        for j in range(i + 1, len(swapped)):
            if (swapped[i] & swapped[j]) != {zero_n}:
                fail("Swapped family lost pairwise trivial intersection")
    z_prime = {zero_n} | {x for x in all_v if x != zero_n and all(x not in ker for ker in swapped)}
    if len(z_prime) != q:
        fail("Z' size mismatch")
    # Pick u in K_0 \ {0} and w in Z \ K', check u + w not in Z'
    u_wit = next(x for x in kernels[0] if x != zero_n)
    w_wit = next(x for x in z_set if x not in k_prime)
    if u_wit not in z_prime or w_wit not in z_prime:
        fail("Witness vectors not in Z'")
    if vec_add(u_wit, w_wit, p) in z_prime:
        fail("Z' unexpectedly closed on witness sum")


def mat_mul_3(A, B):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % 3, (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % 3),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % 3, (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % 3),
    )


def mat_sub_3(A, B):
    return (
        ((A[0][0] - B[0][0]) % 3, (A[0][1] - B[0][1]) % 3),
        ((A[1][0] - B[1][0]) % 3, (A[1][1] - B[1][1]) % 3),
    )


def mat_add_3(A, B):
    return (
        ((A[0][0] + B[0][0]) % 3, (A[0][1] + B[0][1]) % 3),
        ((A[1][0] + B[1][0]) % 3, (A[1][1] + B[1][1]) % 3),
    )


def det_3(A):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % 3


def check_hall_nearfield_f3():
    """Verify Theorem 3: non-additive MRD family {0} U Q_8 over F_3^{2x2}."""
    Z = ((0, 0), (0, 0))
    I = ((1, 0), (0, 1))
    mI = ((2, 0), (0, 2))
    J = ((0, 2), (1, 0))
    mJ = ((0, 1), (2, 0))
    K = ((1, 1), (1, 2))
    mK = ((2, 2), (2, 1))
    L = mat_mul_3(J, K)
    mL = mat_sub_3(Z, L)
    mats = [Z, I, mI, J, mJ, K, mK, L, mL]
    if len(set(mats)) != 9:
        fail("Hall family does not have 9 distinct matrices")
    # 1. Exact MRD check: det(A - B) != 0 mod 3 for all 36 pairs
    for i in range(9):
        for j in range(i + 1, 9):
            if det_3(mat_sub_3(mats[i], mats[j])) == 0:
                fail("MRD rank-2 condition failed")
    # 2. One-line determinant witness: det(A) == 1 for all A in Q_8, det(I + J) == 2
    for A in mats[1:]:
        if det_3(A) != 1:
            fail("Unexpected determinant in Q_8")
    if det_3(mat_add_3(I, J)) != 2:
        fail("Unexpected det(I + J)")
    # 3. Exhaustive check: NO affine shift {A - A0} is closed under addition
    for A0 in mats:
        shifted = {mat_sub_3(A, A0) for A in mats}
        if all(mat_add_3(X, Y) in shifted for X in shifted for Y in shifted):
            fail("Found unexpected additive shift in Hall family")
    # 4. Direct universal hashing and dual partition verification on F_3^4 -> F_3^2
    all_v = all_tuples(3, 4)
    zero4 = (0, 0, 0, 0)
    kernels = []
    for A in mats:
        ker = set()
        for u0, u1, v0, v1 in all_v:
            h0 = (v0 - (A[0][0] * u0 + A[1][0] * u1)) % 3
            h1 = (v1 - (A[0][1] * u0 + A[1][1] * u1)) % 3
            if h0 == 0 and h1 == 0:
                ker.add((u0, u1, v0, v1))
        if len(ker) != 9:
            fail("Kernel size mismatch in Hall family")
        kernels.append(ker)
    spec = {}
    for x in all_v:
        if x == zero4:
            continue
        d = sum(1 for ker in kernels if x in ker)
        spec[d] = spec.get(d, 0) + 1
    if spec != {0: 8, 1: 72}:
        fail("Hall collision spectrum mismatch: " + str(spec))
    # Dual partition: U_A = {(A v, v)}
    seen = {zero4}
    for A in mats:
        u_sub = {
            ((A[0][0] * v0 + A[0][1] * v1) % 3, (A[1][0] * v0 + A[1][1] * v1) % 3, v0, v1)
            for v0 in range(3)
            for v1 in range(3)
        }
        if (seen & u_sub) != {zero4}:
            fail("Hall dual subspaces overlap")
        seen |= u_sub
    hole = (set(all_v) - seen) | {zero4}
    expected_hole = {(u0, u1, 0, 0) for u0 in range(3) for u1 in range(3)}
    if hole != expected_hole:
        fail("Hall hole subspace mismatch")

    # 5. Negative checks:
    # (a) Perturb one entry of I to break MRD -> collision count > 1 occurs
    bad_mats = list(mats)
    bad_mats[1] = ((1, 1), (0, 1))
    bad_mrd_detected = False
    for u0, u1, v0, v1 in all_v:
        if (u0, u1, v0, v1) == zero4:
            continue
        hits = 0
        for A in bad_mats:
            h0 = (v0 - (A[0][0] * u0 + A[1][0] * u1)) % 3
            h1 = (v1 - (A[0][1] * u0 + A[1][1] * u1)) % 3
            if h0 == 0 and h1 == 0:
                hits += 1
        if hits > 1:
            bad_mrd_detected = True
            break
    if not bad_mrd_detected:
        fail("Negative check failed: broken MRD did not increase collisions")

    # (b) Sub-minimum family (8 maps on F_3^4 -> F_3^2): every kernel has 8 nonzero
    # vectors, so collision rate 1/8 > 1/9 fails the 3^{-2} threshold (9 * 1 > 8).
    sub_kernels = kernels[:8]
    max_hits = max(sum(1 for ker in sub_kernels if x in ker) for x in all_v if x != zero4)
    if 9 * max_hits <= 8:
        fail("Negative check failed: 8 maps should violate 1/9 threshold")


def main():
    # 1. Prime-field cases across F_3 and F_5 on both sides of n = 2m
    # F_3: x^2 + 1 = [1, 0, 1], x^3 + 2x + 1 = [1, 2, 0, 1]
    # F_5: x^2 + 2 = [2, 0, 1]
    fp_cases = [
        (3, 1, 2, [1, 0, 1]),
        (3, 2, 2, [1, 0, 1]),
        (3, 3, 2, [1, 2, 0, 1]),
        (5, 1, 2, [2, 0, 1]),
        (5, 2, 2, [2, 0, 1]),
    ]
    for p, k, m, poly in fp_cases:
        check_prime_field_case(p, k, m, poly)

    # 2. Rigidity phase transition swaps for n < 2m (Theorem 2)
    swap_cases = [
        (2, 1, 2, [1, 1, 1]),
        (2, 2, 3, [1, 1, 0, 1]),
        (3, 1, 2, [1, 0, 1]),
        (5, 1, 2, [2, 0, 1]),
    ]
    for p, k, m, poly in swap_cases:
        check_nonsubspace_swap(p, k, m, poly)

    # 3. Non-additive Hall nearfield MRD family over F_3^{2x2} (Theorem 3)
    check_hall_nearfield_f3()

    print(
        "LINEAR_HASH_GENERAL_VERIFIED"
        + " fp_cases="
        + str(len(fp_cases))
        + " swap_nonsubspace="
        + str(len(swap_cases))
        + " hall_f3_mrd=9/9"
        + " hall_nonadditive_shifts=9/9"
        + " negative_checks=2/2"
    )


if __name__ == "__main__":
    main()
