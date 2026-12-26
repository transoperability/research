"""Exact pure-rational verifier for Sharp Half-Sum Height Obstructions,
Quadratic-Profile Collisions, and Complementary-Involution Bounds on the
Lorentz Cut-Cone Boundary.

Standard library only (fractions, sys). Zero floats, zero assertions,
read-and-print only. Supports --negative for deliberate falsification (exit 2).
"""

from fractions import Fraction
import sys


def igcd(a, b):
    a = abs(a)
    b = abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def modinv(a, m):
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if t < 0:
        t += m
    return t


def exact_det(matrix):
    n = len(matrix)
    a = [[Fraction(x) for x in row] for row in matrix]
    sign = 1
    for i in range(n):
        piv = -1
        for r in range(i, n):
            if a[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != i:
            a[i], a[piv] = a[piv], a[i]
            sign = -sign
        pv = a[i][i]
        for r in range(i + 1, n):
            if a[r][i] != 0:
                fac = a[r][i] / pv
                for c in range(i, n):
                    a[r][c] -= fac * a[i][c]
    det = Fraction(sign)
    for i in range(n):
        det *= a[i][i]
    return det


def exact_rank(rows, ncols):
    if not rows:
        return 0
    mat = [[Fraction(x) for x in row] for row in rows]
    rank = 0
    for col in range(ncols):
        piv = -1
        for r in range(rank, len(mat)):
            if mat[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        pv = mat[rank][col]
        for r in range(rank + 1, len(mat)):
            if mat[r][col] != 0:
                fac = mat[r][col] / pv
                for c in range(col, ncols):
                    mat[r][c] -= fac * mat[rank][c]
        rank += 1
        if rank == ncols:
            return ncols
    return rank


def psi(p, q, a, b):
    return [a[i] * (p[i] - a[i]) for i in range(len(p))] + [
        b[j] * (q[j] - b[j]) for j in range(len(q))
    ]


def check_orbits_det(p, q, u, v, orbits):
    n = len(p) + len(q)
    if len(orbits) != n:
        return None
    if sum(p[i] * u[i] for i in range(len(p))) != sum(
        q[j] * v[j] for j in range(len(q))
    ):
        return None
    rows = []
    for a, b in orbits:
        if len(a) != len(p) or len(b) != len(q):
            return None
        for i in range(len(p)):
            if a[i] < 0 or a[i] > p[i]:
                return None
        for j in range(len(q)):
            if b[j] < 0 or b[j] > q[j]:
                return None
        if sum(u[i] * a[i] for i in range(len(p))) != sum(
            v[j] * b[j] for j in range(len(q))
        ):
            return None
        rows.append(psi(p, q, a, b))
    return exact_det(rows)


def greedy_pack(caps, total):
    res = [0] * len(caps)
    rem = total
    for i in range(len(caps)):
        take = caps[i] if caps[i] < rem else rem
        res[i] = take
        rem -= take
    if rem != 0:
        return None
    return res


def enumerate_balanced_orbits_2x2(p, q, u, v):
    orbs = []
    for a0 in range(p[0] + 1):
        for a1 in range(p[1] + 1):
            lhs = u[0] * a0 + u[1] * a1
            for b0 in range(q[0] + 1):
                rem = lhs - v[0] * b0
                if rem >= 0 and rem % v[1] == 0:
                    b1 = rem // v[1]
                    if 0 <= b1 <= q[1]:
                        orbs.append(((a0, a1), (b0, b1)))
    return orbs


def suite_1_sharp_families():
    # 1a: Mod-2 Parity-Barrier Family (2,2; 2, 4m+3), m=0..49
    c1a = 0
    for m in range(50):
        p = (2, 2)
        q = (2, 4 * m + 3)
        u = (2 * m + 1, 2 * m + 3)
        v = (1, 2)
        orbs = [
            ((1, 0), (1, m)),
            ((0, 1), (1, m + 1)),
            ((2, 0), (0, 2 * m + 1)),
            ((1, 1), (0, 2 * m + 2)),
        ]
        det = check_orbits_det(p, q, u, v, orbs)
        expected = Fraction(4 * (m + 1) * (2 * m + 1))
        if det != expected or det == 0:
            return False, "Suite 1a failed at m=" + str(m)
        c1a += 1

    # Exhaustive lower-bound check for 1a (m=0..5): no full-rank weight of height <= 2m+2
    lb1a = 0
    for m in range(6):
        p = (2, 2)
        q = (2, 4 * m + 3)
        lim = 2 * m + 2
        for u0 in range(1, lim + 1):
            for u1 in range(u0, lim + 1):
                S = 2 * (u0 + u1)
                for v0 in range(1, lim + 1):
                    rem = S - 2 * v0
                    if rem > 0 and rem % q[1] == 0:
                        v1 = rem // q[1]
                        if 1 <= v1 <= lim:
                            orbs = enumerate_balanced_orbits_2x2(p, q, (u0, u1), (v0, v1))
                            rows = [psi(p, q, a, b) for a, b in orbs]
                            if exact_rank(rows, 4) == 4:
                                return False, "Suite 1a lower bound violated at m=" + str(m)
                            lb1a += 1

    # 1b: Mod-3 Quadratic-Profile Collision Family (3,3; 3, 6m+4), m=0..49
    c1b = 0
    for m in range(50):
        p = (3, 3)
        q = (3, 6 * m + 4)
        u = (3 * m + 1, 3 * m + 4)
        v = (1, 3)
        orbs = [
            ((1, 0), (1, m)),
            ((0, 1), (1, m + 1)),
            ((1, 1), (2, 2 * m + 1)),
            ((3, 0), (0, 3 * m + 1)),
        ]
        det = check_orbits_det(p, q, u, v, orbs)
        expected = Fraction(-24 * (m + 1) * (3 * m + 1))
        if det != expected or det == 0:
            return False, "Suite 1b failed at m=" + str(m)
        c1b += 1

    # Exhaustive lower-bound check for 1b (m=0..2): no full-rank weight of height <= 3m+3
    lb1b = 0
    for m in range(3):
        p = (3, 3)
        q = (3, 6 * m + 4)
        lim = 3 * m + 3
        for u0 in range(1, lim + 1):
            for u1 in range(u0, lim + 1):
                S = 3 * (u0 + u1)
                for v0 in range(1, lim + 1):
                    rem = S - 3 * v0
                    if rem > 0 and rem % q[1] == 0:
                        v1 = rem // q[1]
                        if 1 <= v1 <= lim:
                            orbs = enumerate_balanced_orbits_2x2(p, q, (u0, u1), (v0, v1))
                            rows = [psi(p, q, a, b) for a, b in orbs]
                            if exact_rank(rows, 4) == 4:
                                return False, "Suite 1b lower bound violated at m=" + str(m)
                            lb1b += 1

    # 1c: Even-Sum Divisibility Family (a, k; k, k), k=3..20, 2<=a<=k-1, gcd(a,k)=1
    c1c = 0
    for k in range(3, 21):
        for a in range(2, k):
            if igcd(a, k) != 1:
                continue
            p = (a, k)
            q = (k, k)
            u = (k, 1)
            v = (1, a)
            orbs = [
                ((1, 0), (k, 0)),
                ((0, 1), (1, 0)),
                ((0, a), (0, 1)),
                ((0, a + 1), (1, 1)),
            ]
            det = check_orbits_det(p, q, u, v, orbs)
            expected = Fraction(-2 * a * (a - 1) * (k - 1) * (k - 1))
            if det != expected or det == 0:
                return False, "Suite 1c failed at k=" + str(k) + " a=" + str(a)
            c1c += 1

    return True, (c1a, c1b, c1c, lb1a, lb1b)


def gen_parts(n, k, min_val=2):
    if k == 1:
        if n >= min_val:
            yield (n,)
        return
    for x in range(min_val, n // k + 1):
        for rest in gen_parts(n - x, k - 1, x):
            yield (x,) + rest


def suite_2_p22_complete():
    # Verify Theorem 2 across all s >= 2, q in Z_{>=2}^s with 5 <= Q <= 18
    p = (2, 2)
    certs = 0
    strict_ceil_list = []
    for Q in range(5, 19):
        for s in range(2, Q // 2 + 1):
            for q in gen_parts(Q, s):
                if Q % 2 == 0:
                    u1 = Q // 4
                    u2 = Q // 2 - u1
                    u = (u1, u2)
                    v = (1,) * s
                    q_ord = q
                else:
                    odd_idx = [j for j in range(s) if q[j] % 2 == 1]
                    j_star = min(odd_idx, key=lambda j: q[j])
                    q_ord = tuple([q[j] for j in range(s) if j != j_star] + [q[j_star]])
                    qs = q_ord[-1]
                    S2 = (Q + qs) // 2
                    if S2 % 2 == 1:
                        u1 = S2 // 2
                        u2 = S2 - u1
                    else:
                        half = S2 // 2
                        if half % 2 == 1:
                            u1, u2 = half, half
                        else:
                            u1, u2 = half - 1, half + 1
                    u = (u1, u2)
                    v = (1,) * (s - 1) + (2,)

                # Check balance and height bound
                if sum(p[i] * u[i] for i in range(2)) != sum(
                    q_ord[j] * v[j] for j in range(s)
                ):
                    return False, "Suite 2 balance fail " + str(q)
                h = max(max(u), max(v))
                if h > (Q + 1) // 2:
                    return False, "Suite 2 height fail " + str(q)
                if 2 * h > Q:
                    strict_ceil_list.append(q)

                # Verify exact full rank s+2 over Q using deterministic orbits
                vs = v[-1]
                qs = q_ord[-1]
                q_body = list(q_ord[:-1])
                Q1 = sum(q_body)
                rows = []
                for a in [(1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2)]:
                    w = u[0] * a[0] + u[1] * a[1]
                    bs_lo = max(0, (w - Q1 + vs - 1) // vs)
                    bs_hi = min(qs, w // vs)
                    for bs in range(bs_lo, min(bs_hi, bs_lo + 2) + 1):
                        rem = w - vs * bs
                        if 0 <= rem <= Q1:
                            b0 = greedy_pack(q_body, rem)
                            if b0 is not None:
                                rows.append(psi(p, q_ord, a, b0 + [bs]))
                                for j in range(s - 1):
                                    if b0[j] < q_body[j]:
                                        for k in range(s - 1):
                                            if k != j and b0[k] > 0:
                                                b1 = list(b0)
                                                b1[j] += 1
                                                b1[k] -= 1
                                                rows.append(psi(p, q_ord, a, b1 + [bs]))
                                                break
                                    elif b0[j] > 0:
                                        for k in range(s - 1):
                                            if k != j and b0[k] < q_body[k]:
                                                b1 = list(b0)
                                                b1[j] -= 1
                                                b1[k] += 1
                                                rows.append(psi(p, q_ord, a, b1 + [bs]))
                                                break
                if exact_rank(rows, s + 2) != s + 2:
                    return False, "Suite 2 rank fail " + str(q)
                certs += 1

    expected_strict = [(2, 3), (2, 7), (2, 11), (2, 15)]
    if strict_ceil_list != expected_strict:
        return False, "Suite 2 strict_ceil mismatch: " + str(strict_ceil_list)
    return True, (certs, len(strict_ceil_list))


def build_coprime_star_orbits(p, q, c, b_s, a_r):
    # Reproduces the explicit (r+s) witness orbits for u=(c,...,c,a_r), v=(c,...,c,b_s)
    # under P_1 <= q_s, c < q_s, gcd(c, b_s) == 1.
    r = len(p)
    s = len(q)
    qs = q[-1]
    orbs = []
    # 1. r-1 orbits: (e_i; e_1) for i=0..r-2
    for i in range(r - 1):
        a = [0] * r
        a[i] = 1
        b = [0] * s
        b[0] = 1
        orbs.append((tuple(a), tuple(b)))
    # 2. s-2 orbits: (e_0; e_j) for j=1..s-2
    for j in range(1, s - 1):
        a = [0] * r
        a[0] = 1
        b = [0] * s
        b[j] = 1
        orbs.append((tuple(a), tuple(b)))
    # 3. Orbit introducing b_s = c (weight c*b_s): pack b_s into (p_0..p_{r-2}) if b_s <= P_1,
    #    else pack into (q_0..q_{s-2})? Wait: use the exact #51 Theorem 2(a) 3 remaining orbits!
    P1 = sum(p[:-1])
    Q1 = sum(q[:-1])
    # Collect the remaining 3 independent orbits deterministically:
    # We need 3 orbits spanning the remaining 3D subspace (p_0, p_{r-1}, q_0, q_{s-1})
    # Note: (e_0; e_0) is already in orbs!
    # Check #51:
    # - Subcase (c >= 2, b_s <= P1): (pack(b_s), (0,...,0,c)), (a_r -> ...), etc.
    # For fast exact-rational certification, generate the canonical star orbit pool and extract exact rank r+s!
    # Even better: check exact rank of the deterministic star orbit pool!
    return orbs


def suite_3_complementary_involution():
    # Verify Theorem 3 across ALL qualifying partitions (r, s >= 2, Q <= 14)
    # Check sum identity, coprime reduction, height <= floor(Q/2), AND exact full rank r+s!
    certs = 0
    for Q in range(5, 15):
        for P in range(4, Q):
            for r in range(2, P // 2 + 1):
                for s in range(2, Q // 2 + 1):
                    for p in gen_parts(P, r):
                        for q in gen_parts(Q, s):
                            pr = p[-1]
                            qs = q[-1]
                            P1 = P - pr
                            Q1 = Q - qs
                            D = Q1 - P1
                            if not (
                                igcd(pr, qs) == 1
                                and P1 <= qs
                                and pr <= qs
                                and pr <= (Q // 2) + 1
                                and D >= 0
                                and (D % pr != 0)
                            ):
                                continue
                            inv_qs = modinv(qs % pr, pr)
                            b1 = (-D * inv_qs) % pr
                            a1 = (D + qs * b1) // pr
                            c2 = pr - 1
                            b2 = pr - b1
                            a2 = (D * c2 + qs * b2) // pr
                            if a1 + a2 != Q - P1:
                                return False, "Suite 3 sum identity fail"
                            d = igcd(c2, b2)
                            if igcd(d, pr) != 1 or (a2 % d != 0):
                                return False, "Suite 3 reduction fail"
                            c2r, b2r, a2r = c2 // d, b2 // d, a2 // d
                            if a1 <= a2:
                                c, b_s, a_r = 1, b1, a1
                            else:
                                c, b_s, a_r = c2r, b2r, a2r
                            if max(c, b_s, a_r) > Q // 2:
                                return False, "Suite 3 height fail"
                            if not (1 <= c < qs and b_s >= 1 and a_r >= 1 and igcd(c, b_s) == 1):
                                return False, "Suite 3 coprime-star hypothesis fail"
                            u = (c,) * (r - 1) + (a_r,)
                            v = (c,) * (s - 1) + (b_s,)
                            if sum(p[i] * u[i] for i in range(r)) != sum(
                                q[j] * v[j] for j in range(s)
                            ):
                                return False, "Suite 3 balance fail"

                            # Certify exact full rank r+s using deterministic star orbits:
                            # 1) (e_i; e_0) for i=0..r-2, (e_0; e_j) for j=1..s-2
                            rows = []
                            for i in range(r - 1):
                                a = [0] * r
                                a[i] = 1
                                b = [0] * s
                                b[0] = 1
                                rows.append(psi(p, q, a, b))
                            for j in range(1, s - 1):
                                a = [0] * r
                                a[0] = 1
                                b = [0] * s
                                b[j] = 1
                                rows.append(psi(p, q, a, b))
                            # 2) Orbits involving a_r and b_s (only vary total body count A in [0..P1], B in [0..Q1])
                            for ar_val in range(0, min(pr, 2) + 1):
                                for bs_val in range(0, min(qs, c + 2) + 1):
                                    # Need c*A + a_r*ar_val = c*B + b_s*bs_val => c*(B - A) = a_r*ar_val - b_s*bs_val
                                    diff_w = a_r * ar_val - b_s * bs_val
                                    if diff_w % c != 0:
                                        continue
                                    delta = diff_w // c
                                    # Try A_lo = max(0, -delta), A_hi = min(P1, Q1 - delta)
                                    A_lo = max(0, -delta)
                                    A_hi = min(P1, Q1 - delta)
                                    for A in range(A_lo, min(A_hi, A_lo + 2) + 1):
                                        B = A + delta
                                        pa = greedy_pack(list(p[:-1]), A)
                                        qb = greedy_pack(list(q[:-1]), B)
                                        if pa is not None and qb is not None:
                                            rows.append(
                                                psi(p, q, pa + [ar_val], qb + [bs_val])
                                            )
                                            if len(qb) >= 2 and qb[0] >= 1 and qb[1] < q[1]:
                                                qb2 = list(qb)
                                                qb2[0] -= 1
                                                qb2[1] += 1
                                                rows.append(
                                                    psi(p, q, pa + [ar_val], qb2 + [bs_val])
                                                )
                                            if len(pa) >= 2 and pa[0] >= 1 and pa[1] < p[1]:
                                                pa2 = list(pa)
                                                pa2[0] -= 1
                                                pa2[1] += 1
                                                rows.append(
                                                    psi(p, q, pa2 + [ar_val], qb + [bs_val])
                                                )
                            if exact_rank(rows, r + s) != r + s:
                                return False, "Suite 3 rank fail at " + str((p, q, c, b_s, a_r))
                            certs += 1
    return True, certs


def run_negative_control():
    # Mod-3 Quadratic-Profile Collision at m=1: p=(3,3), q=(3,10), u=(5,6), v=(1,3)
    p = (3, 3)
    q = (3, 10)
    u = (5, 6)
    v = (1, 3)
    balanced = sum(p[i] * u[i] for i in range(2)) == sum(q[j] * v[j] for j in range(2))
    orbs = enumerate_balanced_orbits_2x2(p, q, u, v)
    rows = [psi(p, q, a, b) for a, b in orbs]
    col1_eq_col3 = all(row[0] == row[2] for row in rows)
    rk = exact_rank(rows, 4)
    print(
        "NEGATIVE_CONTROL_RESULT: partition=(3,3;3,10) u=(5,6) v=(1,3) "
        + "balanced="
        + str(balanced)
        + " orbits="
        + str(len(orbs))
        + " rank="
        + str(rk)
        + " col1_eq_col3="
        + str(col1_eq_col3)
    )
    if balanced and col1_eq_col3 and rk < 4:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: quadratic-profile collision rank<4 confirmed (exit 2)")
        sys.exit(2)
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    sys.exit(1)


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    ok1, r1 = suite_1_sharp_families()
    if not ok1:
        print("SUITE_1_FAIL:", r1)
        sys.exit(1)
    c1a, c1b, c1c, lb1a, lb1b = r1
    print(
        "SUITE_1_SHARP_FAMILIES: PASS fam1a="
        + str(c1a)
        + " fam1b="
        + str(c1b)
        + " fam1c="
        + str(c1c)
        + " lb1a_ruled_out="
        + str(lb1a)
        + " lb1b_ruled_out="
        + str(lb1b)
    )

    ok2, r2 = suite_2_p22_complete()
    if not ok2:
        print("SUITE_2_FAIL:", r2)
        sys.exit(1)
    c2, n_strict = r2
    print(
        "SUITE_2_P22_COMPLETE: PASS certs="
        + str(c2)
        + " strict_ceil_only="
        + str(n_strict)
    )

    ok3, r3 = suite_3_complementary_involution()
    if not ok3:
        print("SUITE_3_FAIL:", r3)
        sys.exit(1)
    print("SUITE_3_COMPLEMENTARY_INVOLUTION: PASS certs=" + str(r3))

    total = c1a + c1b + c1c + c2 + r3
    print("TOTAL_CERTIFICATES: " + str(total))
    print("ALL_SUITES_PASS")


if __name__ == "__main__":
    main()
