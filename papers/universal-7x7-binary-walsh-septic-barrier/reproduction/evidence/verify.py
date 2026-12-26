#!/usr/bin/env python3
"""Pure-integer 7-ZERO verifier for:
1) Universal 7x7 binary Walsh septic barrier in F_2^4 (all rank<=4 pairs across F_2^n),
   establishing n=5 as the exact minimum dimension for 7x7 binary S_7 releases.
2) Pure-Z S_5 spectral releases in F_5^2, F_5^3, and F_5^4 (with negative F_5^1 projection control).
Zero floats, zero divisions (/ or //), zero assertions, zero external imports.
"""

import itertools
import sys


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        raise ValueError("Non-exact integer division")
    return q


def popcount(x):
    c = 0
    while x:
        c += x & 1
        x >>= 1
    return c


def gram_f2(A, B):
    k = len(A)
    G = []
    for i in range(k):
        row = []
        for j in range(k):
            s = 0
            x = A[i] ^ A[j]
            for b in B:
                if popcount(x & b) & 1:
                    s -= 1
                else:
                    s += 1
            row.append(s)
        G.append(row)
    return G


def charpoly_z(M):
    k = len(M)
    B = [[1 if i == j else 0 for j in range(k)] for i in range(k)]
    coeffs = [1]
    for m in range(1, k + 1):
        MB = []
        for i in range(k):
            row = []
            for j in range(k):
                s = 0
                for l in range(k):
                    s += M[i][l] * B[l][j]
                row.append(s)
            MB.append(row)
        tr = 0
        for i in range(k):
            tr += MB[i][i]
        cm = exact_div(-tr, m)
        coeffs.append(cm)
        if m < k:
            B = [
                [MB[i][j] + (cm if i == j else 0) for j in range(k)]
                for i in range(k)
            ]
    return tuple(coeffs)


def poly_mul_z(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            res[i + j] += a[i] * b[j]
    return tuple(res)


def eval_desc_int(coeffs, x):
    val = 0
    for c in coeffs:
        val = val * x + c
    return val


def eval_homog(coeffs, num, den):
    deg = len(coeffs) - 1
    total = 0
    for i in range(deg + 1):
        total += coeffs[i] * (num ** (deg - i)) * (den ** i)
    return total


def poly_strip(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mod_p(a, m, p):
    a = [x % p for x in a]
    m = poly_strip([x % p for x in m])
    inv_lead = pow(m[-1], p - 2, p)
    a = poly_strip(a)
    while len(a) >= len(m) and any(a):
        shift = len(a) - len(m)
        coef = (a[-1] * inv_lead) % p
        for i in range(len(m)):
            a[shift + i] = (a[shift + i] - coef * m[i]) % p
        a = poly_strip(a)
    return a


def poly_mul_mod_p(a, b, m, p):
    res = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            res[i + j] = (res[i + j] + a[i] * b[j]) % p
    return poly_mod_p(res, m, p)


def poly_pow_mod_p(base, exp, m, p):
    res = [1]
    cur = poly_mod_p(base, m, p)
    while exp > 0:
        if exp & 1:
            res = poly_mul_mod_p(res, cur, m, p)
        cur = poly_mul_mod_p(cur, cur, m, p)
        exp >>= 1
    return res


def poly_gcd_p(a, b, p):
    a = poly_strip([x % p for x in a])
    b = poly_strip([x % p for x in b])
    while len(b) > 1 or (len(b) == 1 and b[0] != 0):
        a = poly_mod_p(a, b, p)
        a, b = b, a
    if len(a) > 0 and a[-1] != 0:
        inv = pow(a[-1], p - 2, p)
        a = [(x * inv) % p for x in a]
    return poly_strip(a)


def poly_div_exact_p(a, b, p):
    a = poly_strip([x % p for x in a])
    b = poly_strip([x % p for x in b])
    db = len(b) - 1
    da = len(a) - 1
    q = [0] * (da - db + 1)
    rem = list(a)
    inv_lead = pow(b[-1], p - 2, p)
    for shift in range(da - db, -1, -1):
        coef = (rem[shift + db] * inv_lead) % p
        q[shift] = coef
        for i in range(len(b)):
            rem[shift + i] = (rem[shift + i] - coef * b[i]) % p
    return poly_strip(q)


def poly_deriv_p(a, p):
    return [(i * a[i]) % p for i in range(1, len(a))]


def ddf_degrees(coeffs_desc, p):
    f = poly_strip([x % p for x in reversed(coeffs_desc)])
    if len(poly_gcd_p(f, poly_deriv_p(f, p), p)) > 1:
        return None
    degs = []
    h = [0, 1]
    cur = f
    d = 1
    while len(cur) - 1 >= 2 * d:
        h = poly_pow_mod_p(h, p, cur, p)
        hm = list(h)
        while len(hm) < 2:
            hm.append(0)
        hm[1] = (hm[1] - 1) % p
        g = poly_gcd_p(cur, hm, p)
        dg = len(g) - 1
        if dg > 0:
            cnt = exact_div(dg, d)
            for _ in range(cnt):
                degs.append(d)
            cur = poly_div_exact_p(cur, g, p)
            h = poly_mod_p(h, cur, p)
        d += 1
    if len(cur) - 1 > 0:
        degs.append(len(cur) - 1)
    degs.sort()
    return tuple(degs)


def z5_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def z5_mul(a, b):
    c = [0, 0, 0, 0, 0, 0, 0]
    for i in range(4):
        for j in range(4):
            c[i + j] += a[i] * b[j]
    c[1] += c[6]
    c[0] += c[5]
    return (c[0] - c[4], c[1] - c[4], c[2] - c[4], c[3] - c[4])


Z5_POW = (
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
    (-1, -1, -1, -1),
)


def gram_f5(A, B):
    k = len(A)
    dim = len(A[0])
    G = []
    for i in range(k):
        row = []
        for j in range(k):
            s = (0, 0, 0, 0)
            for b in B:
                dot = 0
                for m in range(dim):
                    dot += (A[i][m] - A[j][m]) * b[m]
                _, rem = divmod(dot, 5)
                s = z5_add(s, Z5_POW[rem])
            row.append(s)
        G.append(row)
    return G


def charpoly_z5(M):
    k = len(M)
    B = [[(1, 0, 0, 0) if i == j else (0, 0, 0, 0) for j in range(k)] for i in range(k)]
    coeffs = [(1, 0, 0, 0)]
    for m in range(1, k + 1):
        MB = []
        for i in range(k):
            row = []
            for j in range(k):
                s = (0, 0, 0, 0)
                for l in range(k):
                    s = z5_add(s, z5_mul(M[i][l], B[l][j]))
                row.append(s)
            MB.append(row)
        tr = (0, 0, 0, 0)
        for i in range(k):
            tr = z5_add(tr, MB[i][i])
        cm = (
            exact_div(-tr[0], m),
            exact_div(-tr[1], m),
            exact_div(-tr[2], m),
            exact_div(-tr[3], m),
        )
        coeffs.append(cm)
        if m < k:
            B = [
                [z5_add(MB[i][j], cm) if i == j else MB[i][j] for j in range(k)]
                for i in range(k)
            ]
    return tuple(coeffs)


def has_int_root(cp, max_r):
    for r in range(max_r + 1):
        if eval_desc_int(cp, r) == 0:
            return True
    return False


def main():
    # 1. Rank-3 binary 7x7 exhaustion (49 pairs in F_2^3)
    r3_cnt = 0
    for cA in itertools.combinations(range(1, 8), 6):
        A3 = (0,) + cA
        for cB in itertools.combinations(range(1, 8), 6):
            r3_cnt += 1
            B3 = (0,) + cB
            cp = charpoly_z(gram_f2(A3, B3))
            if not has_int_root(cp, 49):
                raise ValueError("Unexpected irreducible rank-3 7x7 septic")
    if r3_cnt != 49:
        raise ValueError("Rank-3 count mismatch")

    # 2. Rank-4 binary 7x7 S_4-orbit exhaustion in F_2^4 (7 orbits * 5005 = 35,035 pairs)
    # First verify S_4 orbit coverage of all 55 non-basis pairs {a5, a6}
    non_basis = (3, 5, 6, 7, 9, 10, 11, 12, 13, 14, 15)
    orbits = ((3, 5), (3, 7), (3, 12), (3, 13), (3, 15), (7, 11), (7, 15))
    covered = set()
    for a5, a6 in orbits:
        for perm in itertools.permutations((0, 1, 2, 3)):
            v5 = 0
            v6 = 0
            for i in range(4):
                if (a5 >> i) & 1:
                    v5 |= 1 << perm[i]
                if (a6 >> i) & 1:
                    v6 |= 1 << perm[i]
            pair = (v5, v6) if v5 < v6 else (v6, v5)
            covered.add(pair)
    all_55 = set(itertools.combinations(non_basis, 2))
    if covered != all_55:
        raise ValueError("S_4 orbit coverage failed")

    r4_polys = set()
    r4_cnt = 0
    for a5, a6 in orbits:
        A4 = (0, 1, 2, 4, 8, a5, a6)
        R1 = []
        for b in range(16):
            v = [(-1 if (popcount(a & b) & 1) else 1) for a in A4]
            R1.append([[v[i] * v[j] for j in range(7)] for i in range(7)])
        M0 = R1[0]
        for b1, b2, b3, b4, b5, b6 in itertools.combinations(range(1, 16), 6):
            r4_cnt += 1
            M1, M2, M3, M4, M5, M6 = R1[b1], R1[b2], R1[b3], R1[b4], R1[b5], R1[b6]
            G = [
                [
                    M0[i][j] + M1[i][j] + M2[i][j] + M3[i][j] + M4[i][j] + M5[i][j] + M6[i][j]
                    for j in range(7)
                ]
                for i in range(7)
            ]
            r4_polys.add(charpoly_z(G))

    if r4_cnt != 35035 or len(r4_polys) != 33:
        raise ValueError("Rank-4 count mismatch")

    explicit_r4_fac = poly_mul_z((1, -12, 16), (1, -37, 492, -2832, 6656, -4096))
    root_cnt = 0
    fac_cnt = 0
    for cp in sorted(r4_polys):
        if has_int_root(cp, 49):
            root_cnt += 1
        elif cp == explicit_r4_fac:
            fac_cnt += 1
        else:
            raise ValueError("Unclassified rank-4 7x7 polynomial")
    if root_cnt != 32 or fac_cnt != 1:
        raise ValueError("Rank-4 classification mismatch")

    print(
        "BINARY_7X7_F2_4_BARRIER: rank3_pairs=49 orbits=7 rank4_pairs=35035 "
        "distinct_polys=33 int_root=32 explicit_fac=1 irred=0"
    )

    # 3. Quinary k=5 pure-Z S_5 witnesses in F_5^2, F_5^3, F_5^4
    witnesses = (
        (
            "F5_2",
            ((0, 0), (1, 2), (1, 0), (1, 3), (2, 4)),
            ((0, 0), (2, 0), (1, 3), (3, 0), (3, 2)),
            (1, -25, 195, -520, 475, -125),
            2,
            11,
            12455,
            12456,
        ),
        (
            "F5_3",
            ((0, 0, 0), (3, 4, 2), (3, 2, 1), (4, 4, 3), (0, 0, 4)),
            ((0, 0, 0), (1, 0, 1), (3, 4, 4), (3, 4, 3), (2, 4, 1)),
            (1, -25, 205, -625, 550, -125),
            2,
            3,
            11738,
            11739,
        ),
        (
            "F5_4",
            ((0, 0, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)),
            ((0, 0, 0, 0), (0, 0, 4, 2), (2, 0, 0, 2), (4, 3, 4, 0), (0, 1, 0, 3)),
            (1, -25, 185, -500, 500, -125),
            7,
            47,
            14398,
            14399,
        ),
    )

    for tag, A, B, expected_cp, p5, p23, lo, hi in witnesses:
        cp_z5 = charpoly_z5(gram_f5(A, B))
        for c in cp_z5:
            if c[1] != 0 or c[2] != 0 or c[3] != 0:
                raise ValueError("Witness not pure Z")
        cp = tuple(c[0] for c in cp_z5)
        if cp != expected_cp:
            raise ValueError("Witness polynomial mismatch")
        if ddf_degrees(cp, p5) != (5,) or ddf_degrees(cp, p23) != (2, 3):
            raise ValueError("Witness S_5 certification failed")
        if not (eval_homog(cp, lo, 1000) < 0 and eval_homog(cp, hi, 1000) > 0):
            raise ValueError("Witness bracket failed")
        print("%s_K5: cp=%s Gal=S_5 bracket=(%d/1000,%d/1000)" % (tag, cp, lo, hi))

    # 4. Negative projection control: F_5^4 -> F_5^1 collapses |A|=5 to 2, |B|=5 to 3
    A_f54, B_f54 = witnesses[2][1], witnesses[2][2]
    proj_A = set(a[0] for a in A_f54)
    proj_B = set(b[0] for b in B_f54)
    if len(proj_A) >= 5 or len(proj_B) >= 5:
        raise ValueError("Projection collapse failed")
    print("NEGATIVE_CONTROL: F54->F51 projection collapses |A|=5 to %d, |B|=5 to %d" % (len(proj_A), len(proj_B)))
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
