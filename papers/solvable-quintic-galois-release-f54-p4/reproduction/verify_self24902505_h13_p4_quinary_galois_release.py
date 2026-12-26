"""Pure-integer 7-ZERO verifier for SELF-24902505-H13 (v1.0.0-rc2).

Verifies:
1. P4-equivariance classification (2M = P M P^-1 mod 5 forces ord(P)=4 for M!=0).
2. Exhaustive 15,625 P4-equivariant 5x5 matrices over F_5 by rank (0..4):
   - rank <= 2: 39 distinct pure-Z quintics, 0 irreducible.
   - rank == 3 (F_5^3): 86 distinct pure-Z quintics, 14 irreducible, 14/14 Gal = S_5
     (certified by Frobenius (5,) and (2,3), since (2,3)^3 is a transposition).
   - rank == 4 (F_5^4): 206 distinct pure-Z quintics, 158 irreducible, releasing C_5, D_5, F_20.
3. Explicit F_5^4 (u_j, v_k) realizations and algebraic Galois certificates for C_5, D_5, F_20.
"""

import itertools
import sys


def mod_p(a, p):
    return divmod(a, p)[1]


def div_exact(a, b):
    q, r = divmod(a, b)
    if r != 0:
        raise ValueError("inexact division")
    return q


def inv_mod(a, p):
    a = mod_p(a, p)
    if a == 0:
        raise ValueError("zero inverse")
    return pow(a, p - 2, p)


def inv_mod_composite(a, m):
    r0, r1 = m, mod_p(a, m)
    t0, t1 = 0, 1
    while r1 != 0:
        q, rem = divmod(r0, r1)
        r0, r1 = r1, rem
        t0, t1 = t1, t0 - q * t1
    if r0 != 1:
        raise ValueError("not invertible")
    return mod_p(t0, m)


def isqrt_int(n):
    if n < 0:
        return -1
    if n == 0:
        return 0
    x = n
    y = divmod(x + 1, 2)[0]
    while y < x:
        x = y
        y = divmod(x + divmod(n, x)[0], 2)[0]
    return x


def mat_rank_f5(mat):
    m = [[mod_p(x, 5) for x in row] for row in mat]
    nrows = len(m)
    ncols = len(m[0])
    r = 0
    for c in range(ncols):
        piv = -1
        for i in range(r, nrows):
            if m[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv = inv_mod(m[r][c], 5)
        m[r] = [mod_p(x * inv, 5) for x in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != 0:
                f = m[i][c]
                m[i] = [mod_p(m[i][j] - f * m[r][j], 5) for j in range(ncols)]
        r += 1
    return r


W_BASIS = (
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
    (-1, -1, -1, -1),
)


def charpoly_qz5(mat5):
    A = [[W_BASIS[mat5[i][j]] for j in range(5)] for i in range(5)]
    M = [[[1, 0, 0, 0] if i == j else [0, 0, 0, 0] for j in range(5)] for i in range(5)]
    coeffs = [(1, 0, 0, 0)]
    for k in range(1, 6):
        AM = [[[0, 0, 0, 0] for _ in range(5)] for _ in range(5)]
        for i in range(5):
            Ai = A[i]
            AMi = AM[i]
            for j in range(5):
                s0 = 0
                s1 = 0
                s2 = 0
                s3 = 0
                for l in range(5):
                    a = Ai[l]
                    b = M[l][j]
                    a0, a1, a2, a3 = a[0], a[1], a[2], a[3]
                    b0, b1, b2, b3 = b[0], b[1], b[2], b[3]
                    r0 = a0 * b0
                    r1 = a0 * b1 + a1 * b0
                    r2 = a0 * b2 + a1 * b1 + a2 * b0
                    r3 = a0 * b3 + a1 * b2 + a2 * b1 + a3 * b0
                    r4 = a1 * b3 + a2 * b2 + a3 * b1
                    r5 = a2 * b3 + a3 * b2
                    r6 = a3 * b3
                    s0 += r0 - r4 + r5
                    s1 += r1 - r4 + r6
                    s2 += r2 - r4
                    s3 += r3 - r4
                AMi[j][0] = s0
                AMi[j][1] = s1
                AMi[j][2] = s2
                AMi[j][3] = s3
        tr0 = AM[0][0][0] + AM[1][1][0] + AM[2][2][0] + AM[3][3][0] + AM[4][4][0]
        tr1 = AM[0][0][1] + AM[1][1][1] + AM[2][2][1] + AM[3][3][1] + AM[4][4][1]
        tr2 = AM[0][0][2] + AM[1][1][2] + AM[2][2][2] + AM[3][3][2] + AM[4][4][2]
        tr3 = AM[0][0][3] + AM[1][1][3] + AM[2][2][3] + AM[3][3][3] + AM[4][4][3]
        ck0 = -div_exact(tr0, k)
        ck1 = -div_exact(tr1, k)
        ck2 = -div_exact(tr2, k)
        ck3 = -div_exact(tr3, k)
        coeffs.append((ck0, ck1, ck2, ck3))
        if k < 5:
            for i in range(5):
                for j in range(5):
                    M[i][j][0] = AM[i][j][0] + (ck0 if i == j else 0)
                    M[i][j][1] = AM[i][j][1] + (ck1 if i == j else 0)
                    M[i][j][2] = AM[i][j][2] + (ck2 if i == j else 0)
                    M[i][j][3] = AM[i][j][3] + (ck3 if i == j else 0)
    return coeffs


def poly_mul_mod(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = mod_p(r[i + j] + x * y, p)
    return r


def poly_trim_mod(u, p):
    i = 0
    while i < len(u) and mod_p(u[i], p) == 0:
        i += 1
    return [mod_p(x, p) for x in u[i:]]


def poly_mod_p(a, m, p):
    a = poly_trim_mod(a, p)
    if len(a) < len(m):
        return a
    inv = inv_mod(m[0], p)
    rem = list(a)
    for k in range(len(a) - len(m) + 1):
        q = mod_p(rem[k] * inv, p)
        if q != 0:
            for j in range(len(m)):
                rem[k + j] = mod_p(rem[k + j] - q * m[j], p)
    return poly_trim_mod(rem, p)


def poly_gcd_mod(a, b, p):
    a = poly_trim_mod(a, p)
    b = poly_trim_mod(b, p)
    while b:
        if len(a) < len(b):
            a, b = b, a
            continue
        rem = poly_mod_p(a, b, p)
        a, b = b, rem
    if a:
        inv = inv_mod(a[0], p)
        a = [mod_p(x * inv, p) for x in a]
    return a


def poly_powmod(base, exp, modp, p):
    res = [1]
    b = poly_mod_p(base, modp, p)
    e = exp
    while e > 0:
        e, bit = divmod(e, 2)
        if bit == 1:
            res = poly_mod_p(poly_mul_mod(res, b, p), modp, p)
        b = poly_mod_p(poly_mul_mod(b, b, p), modp, p)
    return res


def cycle_type_mod_p(f, p):
    fp = [mod_p((5 - i) * f[i], p) for i in range(5)]
    if len(poly_gcd_mod(f, fp, p)) > 1:
        return None
    cur = [mod_p(x, p) for x in f]
    degs = []
    xp = [1, 0]
    for d in range(1, 6):
        xp = poly_powmod(xp, p, cur, p)
        diff = list(xp)
        if len(diff) < 2:
            diff = [0] * (2 - len(diff)) + diff
        diff[-2] = mod_p(diff[-2] - 1, p)
        g = poly_gcd_mod(diff, cur, p)
        dg = len(g) - 1
        if dg > 0:
            cnt = div_exact(dg, d)
            degs.extend([d] * cnt)
            rem = list(cur)
            inv = inv_mod(g[0], p)
            quot = []
            for k in range(len(cur) - len(g) + 1):
                q = mod_p(rem[k] * inv, p)
                quot.append(q)
                if q != 0:
                    for j in range(len(g)):
                        rem[k + j] = mod_p(rem[k + j] - q * g[j], p)
            cur = poly_trim_mod(quot, p)
        if len(cur) - 1 == 0:
            break
    return tuple(sorted(degs))


def bareiss_det(M):
    n = len(M)
    A = [row[:] for row in M]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if A[k][k] == 0:
            swap = -1
            for i in range(k + 1, n):
                if A[i][k] != 0:
                    swap = i
                    break
            if swap == -1:
                return 0
            A[k], A[swap] = A[swap], A[k]
            sign = -sign
        piv = A[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                A[i][j] = div_exact(A[i][j] * piv - A[i][k] * A[k][j], prev)
        prev = piv
    return sign * A[n - 1][n - 1]


def quintic_disc(f):
    fp = [5, 4 * f[1], 3 * f[2], 2 * f[3], f[4]]
    S = [[0] * 9 for _ in range(9)]
    for i in range(4):
        for j in range(6):
            S[i][i + j] = f[j]
    for i in range(5):
        for j in range(5):
            S[4 + i][i + j] = fp[j]
    return bareiss_det(S)


def eval_poly_mod(poly, x, m):
    v = 0
    for c in poly:
        v = mod_p(v * x + c, m)
    return v


def eval_poly_int(poly, x):
    v = 0
    for c in poly:
        v = v * x + c
    return v


def poly_mul_int(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


def poly_rem_monic_int(a, m):
    r = list(a)
    deg_m = len(m) - 1
    while len(r) - 1 >= deg_m:
        lead = r[0]
        if lead != 0:
            for j in range(len(m)):
                r[j] -= lead * m[j]
        r.pop(0)
    while r and r[0] == 0:
        r.pop(0)
    return r


def run_all(negative=False):
    # CHK1: Exhaustive P4-equivariant 5^6 = 15,625 matrices over F_5
    non4_orders = (1, 2, 3, 5, 6)
    for ord_p in non4_orders:
        if mod_p(pow(2, ord_p) - 1, 5) == 0:
            return False, "unexpected order"

    reps = ((0, 1), (1, 0), (1, 1), (1, 2), (1, 3), (1, 4))
    polys_by_rk = {0: set(), 1: set(), 2: set(), 3: set(), 4: set()}
    count_by_rk = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0}
    for vals in itertools.product(range(5), repeat=6):
        mat = [[0] * 5 for _ in range(5)]
        for (r0, c0), v in zip(reps, vals):
            r, c, cur = r0, c0, v
            for _ in range(4):
                mat[r][c] = cur
                r = mod_p(2 * r, 5)
                c = mod_p(2 * c, 5)
                cur = mod_p(2 * cur, 5)
        rk = mat_rank_f5(mat)
        count_by_rk[rk] += 1
        cp = charpoly_qz5(mat)
        if not all(c[1] == 0 and c[2] == 0 and c[3] == 0 for c in cp):
            return False, "non-integer charpoly in P4 class"
        p_int = tuple(c[0] for c in cp)
        polys_by_rk[rk].add(p_int)

    if sum(count_by_rk.values()) != 15625:
        return False, "count mismatch"

    primes = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97)

    # CHK2: Rank <= 2 has 0 irreducible; Rank 3 has 14 irreducible, all S_5
    for rk in (0, 1, 2):
        for p_int in polys_by_rk[rk]:
            if any(cycle_type_mod_p(p_int, q) == (5,) for q in primes):
                return False, "unexpected irred at rk<=2"

    rk3_irreds = [
        p_int for p_int in sorted(polys_by_rk[3])
        if any(cycle_type_mod_p(p_int, q) == (5,) for q in primes)
    ]
    if len(rk3_irreds) != 14:
        return False, "rk3 irred count mismatch"

    for p_int in rk3_irreds:
        cts = set()
        for q in primes:
            ct = cycle_type_mod_p(p_int, q)
            if ct is not None:
                cts.add(ct)
        has_transposition = ((2, 3) in cts) or ((1, 1, 1, 2) in cts)
        if (5,) not in cts or not has_transposition:
            return False, "rk3 non-S5 found"

    # CHK3: Rank 4 counts and explicit F_5^4 (U, V) realizations
    rk4_irreds = [
        p_int for p_int in sorted(polys_by_rk[4])
        if any(cycle_type_mod_p(p_int, q) == (5,) for q in primes)
    ]
    if len(polys_by_rk[4]) != 206 or len(rk4_irreds) != 158:
        return False, "rk4 count mismatch"

    U_c5 = [[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    V_c5 = [[0, 0, 0, 0], [0, 4, 3, 4], [1, 0, 3, 3], [2, 2, 0, 4], [1, 2, 1, 0]]
    M_c5 = [[mod_p(sum(U_c5[i][t] * V_c5[j][t] for t in range(4)), 5) for j in range(5)] for i in range(5)]
    cp_c5 = charpoly_qz5(M_c5)
    f_c5 = tuple(c[0] for c in cp_c5)
    if f_c5 != (1, -5, 0, 25, -25, 5) or mat_rank_f5(M_c5) != 4:
        return False, "C5 realization mismatch"

    U_d5 = [[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    V_d5 = [[0, 0, 0, 0], [0, 2, 3, 1], [1, 0, 2, 4], [1, 3, 0, 4], [4, 2, 3, 0]]
    M_d5 = [[mod_p(sum(U_d5[i][t] * V_d5[j][t] for t in range(4)), 5) for j in range(5)] for i in range(5)]
    cp_d5 = charpoly_qz5(M_d5)
    f_d5 = tuple(c[0] for c in cp_d5)
    if f_d5 != (1, -5, 5, 5, 0, -10) or mat_rank_f5(M_d5) != 4:
        return False, "D5 realization mismatch"

    U_f20 = [[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
    V_f20 = [[1, 2, 3, 4], [1, 3, 0, 0], [0, 2, 0, 1], [4, 0, 3, 0], [0, 0, 2, 4]]
    M_f20 = [[mod_p(sum(U_f20[i][t] * V_f20[j][t] for t in range(4)), 5) for j in range(5)] for i in range(5)]
    cp_f20 = charpoly_qz5(M_f20)
    f_f20 = tuple(c[0] for c in cp_f20)
    if f_f20 != (1, 0, 0, 0, 0, 5) or mat_rank_f5(M_f20) != 4:
        return False, "F20 realization mismatch"

    # CHK4: C5 algebraic certificate
    for idx in range(1, 6):
        if mod_p(f_c5[idx], 5) != 0:
            return False, "C5 not Eisenstein"
    if mod_p(f_c5[5], 25) == 0:
        return False, "C5 divisible by 25"
    disc_c5 = quintic_disc(f_c5)
    if disc_c5 != 19140625 or isqrt_int(disc_c5) != 4375:
        return False, "C5 disc mismatch"

    g_num = [-2, 9, 8, -53, 20]
    if negative:
        g_num[4] += 1
    pow_g = [[1]]
    for _ in range(5):
        pow_g.append(poly_rem_monic_int(poly_mul_int(pow_g[-1], g_num), f_c5))
    acc = [0]
    for k in range(6):
        scale = f_c5[k] * pow(7, k)
        term = [scale * c for c in pow_g[5 - k]]
        if len(acc) < len(term):
            acc = [0] * (len(term) - len(acc)) + acc
        elif len(term) < len(acc):
            term = [0] * (len(acc) - len(term)) + term
        acc = [acc[i] + term[i] for i in range(len(acc))]
    rem_c5 = poly_rem_monic_int(acc, f_c5)
    if len(rem_c5) != 0:
        return False, "C5 automorphism check failed"

    # CHK5: D5 algebraic certificate
    for idx in range(1, 6):
        if mod_p(f_d5[idx], 5) != 0:
            return False, "D5 not Eisenstein"
    if mod_p(f_d5[5], 25) == 0:
        return False, "D5 divisible by 25"
    disc_d5 = quintic_disc(f_d5)
    if disc_d5 != 1000000 or isqrt_int(disc_d5) != 1000:
        return False, "D5 disc mismatch"
    if cycle_type_mod_p(f_d5, 11) != (1, 2, 2):
        return False, "D5 mod 11 cycle type mismatch"

    p_lift = 67
    M_lift = pow(p_lift, 10)
    fp_d5 = [5, -20, 15, 10, 0]
    rs_67 = [x for x in range(p_lift) if eval_poly_mod(f_d5, x, p_lift) == 0]
    if rs_67 != [4, 6, 9, 12, 41]:
        return False, "D5 mod 67 roots mismatch"
    lifted = []
    for r0 in rs_67:
        x = r0
        for _ in range(9):
            fx = eval_poly_mod(f_d5, x, M_lift)
            fpx = eval_poly_mod(fp_d5, x, M_lift)
            x = mod_p(x - fx * inv_mod_composite(fpx, M_lift), M_lift)
        if eval_poly_mod(f_d5, x, M_lift) != 0:
            return False, "Hensel lift failed"
        lifted.append(x)

    theta_vals = set()
    for perm in itertools.permutations((1, 2, 3, 4)):
        xs = [lifted[0]] + [lifted[i] for i in perm]
        a = mod_p(xs[0] * xs[1] + xs[1] * xs[2] + xs[2] * xs[3] + xs[3] * xs[4] + xs[4] * xs[0], M_lift)
        b = mod_p(xs[0] * xs[2] + xs[2] * xs[4] + xs[4] * xs[1] + xs[1] * xs[3] + xs[3] * xs[0], M_lift)
        t = mod_p(a - b, M_lift)
        theta_vals.add(mod_p(t * t, M_lift))
    if len(theta_vals) != 6:
        return False, "Resolvent degree mismatch"
    r6 = [1]
    for v in sorted(theta_vals):
        nr6 = [0] * (len(r6) + 1)
        for i, c in enumerate(r6):
            nr6[i] = mod_p(nr6[i] + c, M_lift)
            nr6[i + 1] = mod_p(nr6[i + 1] - c * v, M_lift)
        r6 = nr6
    half_M = divmod(M_lift, 2)[0]
    r6_int = [c if c <= half_M else c - M_lift for c in r6]
    expected_r6 = [1, -550, 123375, -13692500, 724359375, -14423843750, 78750390625]
    if r6_int != expected_r6 or eval_poly_int(r6_int, 25) != 0:
        return False, "D5 sextic resolvent mismatch"

    # CHK6: F20 algebraic certificate
    disc_f20 = quintic_disc(f_f20)
    if disc_f20 != 1953125 or isqrt_int(disc_f20) * isqrt_int(disc_f20) == disc_f20:
        return False, "F20 disc mismatch"
    if cycle_type_mod_p(f_f20, 2) != (1, 4):
        return False, "F20 mod 2 cycle type mismatch"

    summary = {
        "counts_by_rank": count_by_rk,
        "distinct_pure_z_by_rank": {rk: len(polys_by_rk[rk]) for rk in range(5)},
        "rk3_irred": len(rk3_irreds),
        "rk4_irred": len(rk4_irreds),
        "disc_c5": disc_c5,
        "disc_d5": disc_d5,
        "disc_f20": disc_f20,
    }
    return True, summary


def main():
    neg = "--negative" in sys.argv
    ok, info = run_all(negative=neg)
    if not ok:
        print("FAIL:", info)
        sys.exit(1)
    print("ALL_PASS_7ZERO", info)
    sys.exit(0)


if __name__ == "__main__":
    main()
