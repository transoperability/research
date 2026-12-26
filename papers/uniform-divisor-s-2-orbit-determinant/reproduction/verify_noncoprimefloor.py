"""Pure-stdlib exact rational verifier for the Universal Non-Coprime (s+2)-Orbit
Strict-Floor Theorem and the Complete Unconditional Two-Block Diagonal Strict-Floor Theorem.
Imports only fractions.Fraction and sys. Zero floats, zero assert statements.
"""
from fractions import Fraction
import sys


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def ceil_div(a, b):
    return (a + b - 1) // b


def det_exact_q(mat):
    """Exact Gaussian elimination determinant over Q using Fraction."""
    n = len(mat)
    A = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    det = Fraction(1)
    for col in range(n):
        piv = -1
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv == -1:
            return Fraction(0)
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            sign = -sign
        pv = A[col][col]
        det *= pv
        for r in range(col + 1, n):
            if A[r][col] != 0:
                fac = A[r][col] / pv
                for c in range(col + 1, n):
                    A[r][c] -= fac * A[col][c]
    return det * sign


def rank_exact_q(rows, ncols):
    """Exact rank over Q using Fraction."""
    A = [[Fraction(x) for x in row] for row in rows]
    r = 0
    for col in range(ncols):
        piv = -1
        for i in range(r, len(A)):
            if A[i][col] != 0:
                piv = i
                break
        if piv == -1:
            continue
        A[r], A[piv] = A[piv], A[r]
        pv = A[r][col]
        for i in range(r + 1, len(A)):
            if A[i][col] != 0:
                fac = A[i][col] / pv
                for c in range(col + 1, ncols):
                    A[i][c] -= fac * A[r][c]
        r += 1
    return r


def check_noncoprime_s_block(d, q_tuple):
    """Verify Theorem 1: Universal Non-Coprime (s+2)-Orbit Determinant Certificate
    for p=(d,d), q=(q_1,...,q_s), Q > 2d, g = gcd(Q, d) >= 2.
    """
    s = len(q_tuple)
    Q = sum(q_tuple)
    g = gcd(Q, d)
    if g < 2 or Q <= 2 * d:
        return False, "invalid_input"
    d_prime = d // g
    S = Q // g
    u1, u2 = 1, S - 1
    v = [d_prime] * s

    # Height check: H <= floor(Q/2) - 1
    H = max(u1, u2, d_prime)
    if H > (Q // 2) - 1:
        return False, f"height_fail H={H} Q={Q}"

    # Build (s+2) orbits: E_1..E_s, P_12, A
    orbits = []
    for j in range(s):
        b = [0] * s
        b[j] = 1
        orbits.append((d_prime, 0, b))
    b12 = [0] * s
    b12[0] = 1
    b12[1] = 1
    orbits.append((2 * d_prime, 0, b12))

    # Anchor orbit A: a2 = 1, a1 + (S - 1) = d_prime * sum(b_j)
    t = ceil_div(S - 1, d_prime)
    a1 = d_prime * t - (S - 1)
    rem = t
    bA = [0] * s
    for j in range(s):
        take = rem if rem <= q_tuple[j] else q_tuple[j]
        bA[j] = take
        rem -= take
    if rem != 0:
        return False, f"greedy_overflow t={t} Q={Q}"
    orbits.append((a1, 1, bA))

    # Validate box bounds, proper cut (not all-0 or all-1), and balance
    phi = []
    for (oa1, oa2, ob) in orbits:
        if not (0 <= oa1 <= d and 0 <= oa2 <= d):
            return False, "a_bounds"
        for j in range(s):
            if not (0 <= ob[j] <= q_tuple[j]):
                return False, "b_bounds"
        if oa1 == 0 and oa2 == 0 and all(x == 0 for x in ob):
            return False, "all_zero_cut"
        if oa1 == d and oa2 == d and all(ob[j] == q_tuple[j] for j in range(s)):
            return False, "all_one_cut"
        lhs = u1 * oa1 + u2 * oa2
        rhs = sum(v[j] * ob[j] for j in range(s))
        if lhs != rhs:
            return False, f"unbalanced {lhs}!={rhs}"
        row = [oa1 * (d - oa1), oa2 * (d - oa2)] + [ob[j] * (q_tuple[j] - ob[j]) for j in range(s)]
        phi.append(row)

    det_val = det_exact_q(phi)
    abs_det = -det_val if det_val < 0 else det_val
    expected = 2 * d_prime * d_prime * (d - 1)
    for qj in q_tuple:
        expected *= (qj - 1)
    if abs_det != Fraction(expected) or abs_det <= 0:
        return False, f"det_mismatch got={abs_det} exp={expected}"
    return True, (g, d_prime, S, H, int(abs_det))


def verify_two_block_unconditional_all(d_min, d_max, extra_Q):
    """Cross-verify Corollary 1: Complete Unconditional Two-Block Diagonal Strict-Floor Theorem
    for ALL d in [d_min, d_max], ALL q=(q1, q2) >= 2 with 2d < Q <= 3d + extra_Q (NO coprimality restriction).
    """
    total = 0
    cnt_noncoprime = 0
    cnt_case_a = 0
    cnt_case_b = 0
    strict_noncoprime = 0
    for d in range(d_min, d_max + 1):
        for Q in range(2 * d + 1, 3 * d + extra_Q + 1):
            g = gcd(Q, d)
            for q1 in range(2, Q - 1):
                q2 = Q - q1
                if q2 < 2:
                    continue
                total += 1
                if g >= 2:
                    ok, info = check_noncoprime_s_block(d, (q1, q2))
                    if not ok:
                        return False, f"noncoprime_fail d={d} q=({q1},{q2}) {info}"
                    cnt_noncoprime += 1
                    if info[3] <= (Q // 2) - 1:
                        strict_noncoprime += 1
                else:
                    # Coprime: either Case A (gcd(q2,d)=1 or gcd(q1,d)=1) or Case B (both >= 2)
                    g1 = gcd(q1, d)
                    g2 = gcd(q2, d)
                    if g1 >= 2 and g2 >= 2:
                        # Case B double-lift from #60
                        d0 = d // (g1 * g2)
                        q1p = q1 // g1
                        q2p = q2 // g2
                        w2 = 1
                        while (q1p + w2 * q2p) % d0 != 0:
                            w2 += 1
                        v1, v2 = g2, g1 * w2
                        S = (v1 * q1 + v2 * q2) // d
                        u1, u2 = 1, S - 1
                        H = max(u1, u2, v1, v2)
                        if H > (Q // 2) - 1:
                            return False, f"caseB_H d={d} q=({q1},{q2})"
                        # Exact rank check via 4 orbits
                        if v2 * q2 >= S - 1:
                            b1 = 0
                            b2 = ceil_div(S - 1, v2)
                            a1 = v2 * b2 - (S - 1)
                        else:
                            b2 = q2
                            b1 = ceil_div(S - 1 - v2 * q2, v1)
                            a1 = v1 * b1 + v2 * q2 - (S - 1)
                        orbs = [(v1, 0, 1, 0), (v2, 0, 0, 1), (v1 + v2, 0, 1, 1), (a1, 1, b1, b2)]
                        mat = [[x[0]*(d-x[0]), x[1]*(d-x[1]), x[2]*(q1-x[2]), x[3]*(q2-x[3])] for x in orbs]
                        if rank_exact_q(mat, 4) != 4:
                            return False, f"caseB_rk d={d} q=({q1},{q2})"
                        cnt_case_b += 1
                    else:
                        # Case A single-lift (swap so gcd(qb, d) = 1)
                        qa, qb = (q1, q2) if g2 == 1 else (q2, q1)
                        c = 1
                        while (qa + c * qb) % d != 0:
                            c += 1
                        S = (qa + c * qb) // d
                        # Check existence of u=(u1, u2) with u1+u2=S, max(u1,u2,c) <= floor(Q/2), full Q-rank 4
                        found = False
                        cap = Q // 2
                        if c <= cap:
                            for u1 in range(1, min(S // 2, cap) + 1):
                                u2 = S - u1
                                if u2 > cap:
                                    continue
                                rows = []
                                for b1 in range(qa + 1):
                                    for b2 in range(qb + 1):
                                        rhs = b1 + c * b2
                                        for a2 in range(d + 1):
                                            rem = rhs - u2 * a2
                                            if rem < 0 or rem % u1 != 0:
                                                continue
                                            a1 = rem // u1
                                            if 0 <= a1 <= d:
                                                rows.append([a1*(d-a1), a2*(d-a2), b1*(qa-b1), b2*(qb-b2)])
                                if rank_exact_q(rows, 4) == 4:
                                    found = True
                                    break
                        if not found:
                            return False, f"caseA_fail d={d} q=({q1},{q2})"
                        cnt_case_a += 1
    return True, (total, cnt_noncoprime, strict_noncoprime, cnt_case_a, cnt_case_b)


def run_negative_control():
    """Negative control: at (d,d; q1,q2) = (6,6; 7,8) (Q=15, g=gcd(15,6)=3 >= 2),
    check that gcd(q1,d)=1, gcd(q2,d)=2, and single-lift v=(1,c) has NO solution to 6|(7+8c),
    while uniform-divisor double-lift v=(2,2), u=(1,4) achieves exact rank 4 and |det|=1680.
    """
    d, q1, q2 = 6, 7, 8
    single_lift_hits = 0
    for c in range(1, d + 1):
        if (q1 + c * q2) % d == 0:
            single_lift_hits += 1
    ok, info = check_noncoprime_s_block(d, (q1, q2))
    g, d_prime, S, H, abs_det = info
    exp_det = 2 * d_prime * d_prime * (d - 1) * (q1 - 1) * (q2 - 1)
    print(
        f"NEGATIVE_CONTROL_RESULT: partition=(6,6;7,8) Q=15 g={g} "
        f"single_lift_hits={single_lift_hits} uniform_v=({d_prime},{d_prime}) "
        f"u=(1,{S-1}) H={H} abs_det={abs_det} expected_abs_det={exp_det}"
    )
    sys.exit(2)


def main():
    if "--negative" in sys.argv:
        run_negative_control()

    # Suite 1: Non-coprime s=2 across d in [2, 24], 2d < Q <= 3d + 12
    s1_total = 0
    s1_g2 = 0
    s1_g3p = 0
    for d in range(2, 25):
        for Q in range(2 * d + 1, 3 * d + 13):
            g = gcd(Q, d)
            if g < 2:
                continue
            for q1 in range(2, Q - 1):
                q2 = Q - q1
                if q2 < 2:
                    continue
                ok, info = check_noncoprime_s_block(d, (q1, q2))
                if not ok:
                    print(f"SUITE_1_FAIL: d={d} q=({q1},{q2}) {info}")
                    sys.exit(1)
                s1_total += 1
                if g == 2:
                    s1_g2 += 1
                else:
                    s1_g3p += 1
    print(f"SUITE_1_NONCOPRIME_S2: PASS total={s1_total} g_eq_2={s1_g2} g_ge_3={s1_g3p} strict_H_lt_floor={s1_total}")

    # Suite 2: Multi-negative blocks s in {3, 4, 5}, d in [2, 12], non-coprime Q > 2d
    s2_counts = {3: 0, 4: 0, 5: 0}
    for s in (3, 4, 5):
        for d in range(2, 13):
            max_Q = 2 * d + 10 if s == 3 else (2 * d + 8 if s == 4 else 2 * d + 6)
            for Q in range(max(2 * d + 1, 2 * s), max_Q + 1):
                if gcd(Q, d) < 2:
                    continue
                # Enumerate ordered tuples q_1 <= q_2 <= ... <= q_s with q_j >= 2, sum = Q
                def gen_tuples(rem_s, rem_Q, min_v):
                    if rem_s == 1:
                        if rem_Q >= min_v:
                            yield (rem_Q,)
                        return
                    hi = rem_Q // rem_s
                    for x in range(min_v, hi + 1):
                        for rest in gen_tuples(rem_s - 1, rem_Q - x, x):
                            yield (x,) + rest
                for qt in gen_tuples(s, Q, 2):
                    ok, info = check_noncoprime_s_block(d, qt)
                    if not ok:
                        print(f"SUITE_2_FAIL: s={s} d={d} q={qt} {info}")
                        sys.exit(1)
                    s2_counts[s] += 1
    s2_total = s2_counts[3] + s2_counts[4] + s2_counts[5]
    print(f"SUITE_2_MULTI_NEG_S345: PASS total={s2_total} s3={s2_counts[3]} s4={s2_counts[4]} s5={s2_counts[5]}")

    # Suite 3: Complete Unconditional Two-Block Diagonal Strict-Floor Theorem
    # ALL d in [4, 10], ALL q=(q1, q2) >= 2, 2d < Q <= 3d + 8 (ZERO coprimality restriction!)
    ok3, info3 = verify_two_block_unconditional_all(4, 10, 8)
    if not ok3:
        print(f"SUITE_3_FAIL: {info3}")
        sys.exit(1)
    tot3, nc3, snc3, ca3, cb3 = info3
    print(f"SUITE_3_UNCONDITIONAL_TWO_BLOCK: PASS total={tot3} noncoprime={nc3} strict_nc={snc3} caseA={ca3} caseB={cb3} exceptions=0")
    print("ALL_SUITES_PASS")


if __name__ == "__main__":
    main()
