#!/usr/bin/env python3
"""Pure-integer read-only verifier for:
1) Universal k=3,4 pure-Z quinary Galois barrier across all F_5^n (n>=1)
   (proving zero transitive A_3, A_4, D_4, V_4, C_4 pure-Z spectra for any n>=1).
2) 7x7 binary Walsh septic barrier in F_2^3 and F_2^4 vs minimum-dimension
   S_7 release in F_2^5.
3) Exact Taylor-shift positivity certificates for largest-root upper bounds.
Zero floats, zero /, //, or % operators, zero assertions, zero external imports.
"""

import itertools
import sys


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        raise ValueError("Non-exact integer division")
    return q


def mod_pos(a, m):
    _, r = divmod(a, m)
    return r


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


def taylor_shift_all_positive(coeffs, num, den):
    """Exact integer test that all coefficients of p(x + num/den) are > 0.
    Computes Q(y) = den^d * p((y + num)/den) = sum_i c_i * (y + num)^(d-i) * den^i
    whose k-th coefficient has the exact same sign as the k-th coefficient of p(x + num/den).
    """
    deg = len(coeffs) - 1
    # Start with p_scaled(u) = sum_{i=0}^deg coeffs[i] * den^i * u^(deg-i)
    scaled = [coeffs[i] * (den ** i) for i in range(deg + 1)]
    # Synthetic shift u = y + num (descending coeffs)
    work = list(scaled)
    shifted_asc = []
    for _ in range(deg + 1):
        for j in range(1, len(work)):
            work[j] += num * work[j - 1]
        shifted_asc.append(work.pop())
    return all(c > 0 for c in shifted_asc)


def poly_strip(p):
    out = list(p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mod_p(a, m, p):
    a = [mod_pos(x, p) for x in a]
    m = poly_strip([mod_pos(x, p) for x in m])
    inv_lead = pow(m[-1], p - 2, p)
    a = poly_strip(a)
    while len(a) >= len(m) and any(a):
        shift = len(a) - len(m)
        coef = mod_pos(a[-1] * inv_lead, p)
        for i in range(len(m)):
            a[shift + i] = mod_pos(a[shift + i] - coef * m[i], p)
        a = poly_strip(a)
    return a


def poly_mul_mod_p(a, b, m, p):
    res = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        for j in range(len(b)):
            res[i + j] = mod_pos(res[i + j] + a[i] * b[j], p)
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
    a = poly_strip([mod_pos(x, p) for x in a])
    b = poly_strip([mod_pos(x, p) for x in b])
    while len(b) > 1 or (len(b) == 1 and b[0] != 0):
        a = poly_mod_p(a, b, p)
        a, b = b, a
    if len(a) > 0 and a[-1] != 0:
        inv = pow(a[-1], p - 2, p)
        a = [mod_pos(x * inv, p) for x in a]
    return poly_strip(a)


def poly_div_exact_p(a, b, p):
    a = poly_strip([mod_pos(x, p) for x in a])
    b = poly_strip([mod_pos(x, p) for x in b])
    db = len(b) - 1
    da = len(a) - 1
    q = [0] * (da - db + 1)
    rem = list(a)
    inv_lead = pow(b[-1], p - 2, p)
    for shift in range(da - db, -1, -1):
        coef = mod_pos(rem[shift + db] * inv_lead, p)
        q[shift] = coef
        for i in range(len(b)):
            rem[shift + i] = mod_pos(rem[shift + i] - coef * b[i], p)
    return poly_strip(q)


def poly_deriv_p(a, p):
    return [mod_pos(i * a[i], p) for i in range(1, len(a))]


def ddf_degrees(coeffs_desc, p):
    f = poly_strip([mod_pos(x, p) for x in reversed(coeffs_desc)])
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
        hm[1] = mod_pos(hm[1] - 1, p)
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
                rem = mod_pos(dot, 5)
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


def f4_row_orbits():
    """Return GL(4,2) orbit representatives and sizes over all C(15,6)=5005
    pointed 7-subsets of F_2^4 using coordinate transvections (row additions),
    which generate GL(4,2).
    """
    all_sets = [tuple(c) for c in itertools.combinations(range(1, 16), 6)]
    unseen = set(all_sets)
    reps = []
    sizes = []
    # Precompute all 12 elementary transvections v -> v ^ (((v>>s)&1)<<t) for s!=t
    gens = []
    for s in range(4):
        for t in range(4):
            if s != t:
                perm = [0] * 16
                for v in range(16):
                    perm[v] = v ^ (((v >> s) & 1) << t)
                gens.append(tuple(perm))
    while unseen:
        start = min(unseen)
        seen = {start}
        stack = [start]
        unseen.remove(start)
        while stack:
            cur = stack.pop()
            for perm in gens:
                nxt = tuple(sorted(perm[v] for v in cur))
                if nxt not in seen:
                    seen.add(nxt)
                    unseen.remove(nxt)
                    stack.append(nxt)
        reps.append((0,) + start)
        sizes.append(len(seen))
    return reps, sizes


def main():
    negative = False
    if len(sys.argv) == 2 and sys.argv[1] == "--negative":
        negative = True
    elif len(sys.argv) != 1:
        sys.stdout.write("usage: verify.py [--negative]\n")
        return 2

    # 0. Rank-1 exhaustion over F_5^1 (100 pairs at k=3, 25 pairs at k=4)
    pts1 = tuple((x,) for x in range(5))
    r1_k3_cnt = 0
    r1_k3_pure = set()
    for A1 in itertools.combinations(pts1, 3):
        for B1 in itertools.combinations(pts1, 3):
            r1_k3_cnt += 1
            cp_z5 = charpoly_z5(gram_f5(A1, B1))
            if cp_z5[1][1:] == (0, 0, 0) and cp_z5[2][1:] == (0, 0, 0) and cp_z5[3][1:] == (0, 0, 0):
                r1_k3_pure.add(tuple(c[0] for c in cp_z5))
    r1_k4_cnt = 0
    r1_k4_pure = set()
    for A1 in itertools.combinations(pts1, 4):
        for B1 in itertools.combinations(pts1, 4):
            r1_k4_cnt += 1
            cp_z5 = charpoly_z5(gram_f5(A1, B1))
            if all(c[1] == 0 and c[2] == 0 and c[3] == 0 for c in cp_z5):
                r1_k4_pure.add(tuple(c[0] for c in cp_z5))
    r1_k4_expected = poly_mul_z((1, -1), poly_mul_z((1, -5), poly_mul_z((1, -5), (1, -5))))
    if r1_k3_cnt != 100 or len(r1_k3_pure) != 0 or r1_k4_cnt != 25 or r1_k4_pure != {r1_k4_expected}:
        raise ValueError("rank-1 exhaustion mismatch")
    print("QUINARY_RANK1: k3_pairs=100 pure_Z=0 | k4_pairs=25 pure_Z=1 unique=(x-1)(x-5)^3")

    # Negative control: mutated q3 constant term (-5 -> -6) must fail S_3 certification
    if negative:
        q3_bad = (1, -9, 20, -6)
        if ddf_degrees(q3_bad, 3) != (3,) or ddf_degrees(q3_bad, 13) != (1, 2):
            sys.stdout.write("NEGATIVE_CONTROL_CAUGHT: q3 constant term -5 -> -6 rejected\n")
            return 1
        return 0

    # 1. Universal k=3 pure-Z classification across all F_5^n (n>=1)
    pts2 = [(x, y) for x in range(5) for y in range(5) if not (x == 0 and y == 0)]
    A3 = ((0, 0), (1, 0), (0, 1))
    k3_pure = set()
    k3_cnt = 0
    for b1, b2 in itertools.combinations(pts2, 2):
        k3_cnt += 1
        cp_z5 = charpoly_z5(gram_f5(A3, ((0, 0), b1, b2)))
        if cp_z5[1][1:] == (0, 0, 0) and cp_z5[2][1:] == (0, 0, 0) and cp_z5[3][1:] == (0, 0, 0):
            k3_pure.add((cp_z5[0][0], cp_z5[1][0], cp_z5[2][0], cp_z5[3][0]))
    if k3_cnt != 276 or len(k3_pure) != 1:
        raise ValueError("k=3 universal exhaustion failed")
    q3 = (1, -9, 20, -5)
    if q3 not in k3_pure or ddf_degrees(q3, 3) != (3,) or ddf_degrees(q3, 13) != (1, 2):
        raise ValueError("q3 S_3 certification failed")
    print("QUINARY_K3_UNIVERSAL: pairs=276 pure_Z_polys=1 q3={} Gal=S_3 A_3=0".format(q3))

    # 2. Universal k=4 pure-Z classification across all F_5^n (n>=1)
    # 2a. Rank 2 (44,528 pairs in F_5^2)
    pts2_r2 = [p for p in pts2 if p not in ((1, 0), (0, 1))]
    k4_r2_pure = set()
    k4_r2_cnt = 0
    for a3 in pts2_r2:
        A4 = ((0, 0), (1, 0), (0, 1), a3)
        for b1, b2, b3 in itertools.combinations(pts2, 3):
            k4_r2_cnt += 1
            G = gram_f5(A4, ((0, 0), b1, b2, b3))
            s1 = s2 = s3 = 0
            for i in range(4):
                for j in range(i + 1, 4):
                    m = z5_mul(G[i][j], G[j][i])
                    s1 += m[1]
                    s2 += m[2]
                    s3 += m[3]
            if s1 or s2 or s3:
                continue
            cp_z5 = charpoly_z5(G)
            if all(c[1] == 0 and c[2] == 0 and c[3] == 0 for c in cp_z5):
                k4_r2_pure.add(tuple(c[0] for c in cp_z5))
    if k4_r2_cnt != 44528 or len(k4_r2_pure) != 14:
        raise ValueError("k=4 rank-2 count mismatch")

    # 2b. Rank 3 (310,124 pairs in F_5^3)
    pts3 = [
        (x, y, z)
        for x in range(5)
        for y in range(5)
        for z in range(5)
        if not (x == 0 and y == 0 and z == 0)
    ]
    P_B = []
    for bx, by, bz in pts3:
        P_B.append((
            Z5_POW[mod_pos(-bx, 5)],
            Z5_POW[mod_pos(-by, 5)],
            Z5_POW[mod_pos(-bz, 5)],
            Z5_POW[mod_pos(bx - by, 5)],
            Z5_POW[mod_pos(bx - bz, 5)],
            Z5_POW[mod_pos(by - bz, 5)],
        ))
    k4_r3_pure = set()
    k4_r3_cnt = 0
    for p1, p2, p3 in itertools.combinations(P_B, 3):
        k4_r3_cnt += 1
        g01 = (1 + p1[0][0] + p2[0][0] + p3[0][0], p1[0][1] + p2[0][1] + p3[0][1], p1[0][2] + p2[0][2] + p3[0][2], p1[0][3] + p2[0][3] + p3[0][3])
        g02 = (1 + p1[1][0] + p2[1][0] + p3[1][0], p1[1][1] + p2[1][1] + p3[1][1], p1[1][2] + p2[1][2] + p3[1][2], p1[1][3] + p2[1][3] + p3[1][3])
        g03 = (1 + p1[2][0] + p2[2][0] + p3[2][0], p1[2][1] + p2[2][1] + p3[2][1], p1[2][2] + p2[2][2] + p3[2][2], p1[2][3] + p2[2][3] + p3[2][3])
        g12 = (1 + p1[3][0] + p2[3][0] + p3[3][0], p1[3][1] + p2[3][1] + p3[3][1], p1[3][2] + p2[3][2] + p3[3][2], p1[3][3] + p2[3][3] + p3[3][3])
        g13 = (1 + p1[4][0] + p2[4][0] + p3[4][0], p1[4][1] + p2[4][1] + p3[4][1], p1[4][2] + p2[4][2] + p3[4][2], p1[4][3] + p2[4][3] + p3[4][3])
        g23 = (1 + p1[5][0] + p2[5][0] + p3[5][0], p1[5][1] + p2[5][1] + p3[5][1], p1[5][2] + p2[5][2] + p3[5][2], p1[5][3] + p2[5][3] + p3[5][3])
        s1 = s2 = s3 = 0
        for g in (g01, g02, g03, g12, g13, g23):
            gc = (g[0] - g[1], -g[1], g[3] - g[1], g[2] - g[1])
            m = z5_mul(g, gc)
            s1 += m[1]
            s2 += m[2]
            s3 += m[3]
        if s1 or s2 or s3:
            continue
        gs = (g01, g02, g03, g12, g13, g23)
        G = [[(4, 0, 0, 0) if i == j else None for j in range(4)] for i in range(4)]
        idx = 0
        for i in range(4):
            for j in range(i + 1, 4):
                g = gs[idx]
                idx += 1
                G[i][j] = g
                G[j][i] = (g[0] - g[1], -g[1], g[3] - g[1], g[2] - g[1])
        cp_z5 = charpoly_z5(G)
        if all(c[1] == 0 and c[2] == 0 and c[3] == 0 for c in cp_z5):
            k4_r3_pure.add(tuple(c[0] for c in cp_z5))
    if k4_r3_cnt != 310124 or len(k4_r3_pure) != 16:
        raise ValueError("k=4 rank-3 count mismatch")

    all_k4 = k4_r2_pure | k4_r3_pure
    q4_irred = {
        (1, -16, 70, -100, 25): (3, 7, 23, 9949, 9950),
        (1, -16, 75, -110, 25): (3, 7, 17, 8973, 8974),
        (1, -16, 75, -90, 25): (7, 3, 11, 7883, 7884),
    }
    q4_red_fac = poly_mul_z((1, -11, 25), (1, -5, 5))
    irred_cnt = 0
    for cp in sorted(all_k4):
        if cp in q4_irred:
            irred_cnt += 1
            p4, p13, p112, lo, hi = q4_irred[cp]
            if ddf_degrees(cp, p4) != (4,) or ddf_degrees(cp, p13) != (1, 3) or ddf_degrees(cp, p112) != (1, 1, 2):
                raise ValueError("q4 S_4 certification failed")
            if not (eval_homog(cp, lo, 1000) < 0 and eval_homog(cp, hi, 1000) > 0):
                raise ValueError("q4 bracket sign-flip failed")
            if not taylor_shift_all_positive(cp, hi, 1000):
                raise ValueError("q4 Taylor-shift positivity failed")
        elif cp == q4_red_fac or has_int_root(cp, 16):
            continue
        else:
            raise ValueError("Unclassified k=4 pure-Z quartic")
    if irred_cnt != 3 or len(all_k4) != 16:
        raise ValueError("k=4 classification mismatch")
    print("QUINARY_K4_UNIVERSAL: r2_pairs=44528 r3_pairs=310124 total_pure_Z=16 irred=3 (all S_4) taylor_pos=3/3")

    # 3a. 7x7 binary Walsh septic barrier in F_2^3 (49 pairs)
    r3_bin_cnt = 0
    for cA in itertools.combinations(range(1, 8), 6):
        A_b3 = (0,) + cA
        for cB in itertools.combinations(range(1, 8), 6):
            r3_bin_cnt += 1
            B_b3 = (0,) + cB
            cp = charpoly_z(gram_f2(A_b3, B_b3))
            if not has_int_root(cp, 49):
                raise ValueError("Unexpected irreducible 7x7 binary F_2^3 septic")
    if r3_bin_cnt != 49:
        raise ValueError("F_2^3 7x7 count mismatch")

    # 3b. 7x7 binary Walsh septic barrier in F_2^4 (5 GL(4,2) row orbits x 5005 col sets = 25,025 pairs)
    reps, sizes = f4_row_orbits()
    if sorted(sizes) != [105, 280, 420, 1680, 2520] or sum(sizes) != 5005:
        raise ValueError("F_2^4 GL(4,2) orbit partition mismatch")
    all_B4 = [(0,) + c for c in itertools.combinations(range(1, 16), 6)]
    if len(all_B4) != 5005:
        raise ValueError("F_2^4 column set count mismatch")
    f4_polys = set()
    f4_pairs = 0
    f4_int_root_polys = set()
    f4_exc_target = poly_mul_z((1, -12, 16), (1, -37, 492, -2832, 6656, -4096))
    for A_b4 in reps:
        for B_b4 in all_B4:
            f4_pairs += 1
            cp = charpoly_z(gram_f2(A_b4, B_b4))
            f4_polys.add(cp)
    for cp in f4_polys:
        if has_int_root(cp, 49):
            f4_int_root_polys.add(cp)
        elif cp != f4_exc_target:
            raise ValueError("Unexpected F_2^4 septic: {}".format(cp))
    if f4_pairs != 25025 or len(f4_polys) != 33 or len(f4_int_root_polys) != 32:
        raise ValueError("F_2^4 exhaustion summary mismatch")
    print("BINARY_F2_4_BARRIER: orbits={} pairs={} polys={} int_root_polys={} quad_quintic_exc=1 irred=0".format(tuple(sorted(sizes)), f4_pairs, len(f4_polys), len(f4_int_root_polys)))

    # 4. 7x7 binary S_7 witness in F_2^5
    A_s7 = (0, 22, 11, 27, 25, 28, 2)
    B_s7 = (0, 8, 27, 2, 26, 11, 13)
    s7 = charpoly_z(gram_f2(A_s7, B_s7))
    if s7 != (1, -49, 928, -8576, 40192, -89088, 73728, -16384):
        raise ValueError("s7 mismatch")
    if ddf_degrees(s7, 3) != (7,) or ddf_degrees(s7, 17) != (2, 5):
        raise ValueError("s7 S_7 certification failed")
    if not (eval_homog(s7, 15256, 1000) < 0 and eval_homog(s7, 15257, 1000) > 0):
        raise ValueError("s7 bracket sign-flip failed")
    if not taylor_shift_all_positive(s7, 15257, 1000):
        raise ValueError("s7 Taylor-shift positivity failed")
    print("BINARY_7X7: F2_3_pairs=49 irred=0 | F2_4_pairs=25025 irred=0 | F2_5_S7_witness s7={} bracket=(15256/1000,15257/1000) taylor_pos=1/1".format(s7))
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
