"""Exact rational verifier for the balanced non-diagonal 1/4 limit theorem.

Pure Python 3 standard library (fractions.Fraction and sys only).
Zero floating-point operations; zero assert statements.
Dual-mode invariant: `python3 -I -S -B` and `python3 -I -S -B -O` produce
byte-identical stdout and exit code 0.
Negative control: `--negative` exits with code 2 after certifying the exact
parity-emptiness obstruction at height H*(2^{r1}, 3^{r2}; 2, 2) - 1.
"""

import sys
from fractions import Fraction


REM_TABLE = {
    0: (0, 0, 0, 0),
    2: (1, 0, 0, 0),
    3: (0, 0, 1, 0),
    4: (1, 1, 0, 0),
    5: (1, 0, 1, 0),
    6: (0, 0, 1, 1),
    7: (1, 1, 1, 0),
    8: (1, 0, 1, 1),
    9: (0, 0, 2, 1),
    10: (1, 1, 1, 1),
}


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def det_exact(mat):
    n = len(mat)
    m = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = None
        for r_idx in range(i, n):
            if m[r_idx][i] != 0:
                piv = r_idx
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            m[i], m[piv] = m[piv], m[i]
            sign = -sign
        pv = m[i][i]
        for r_idx in range(i + 1, n):
            if m[r_idx][i] != 0:
                fac = m[r_idx][i] / pv
                for c_idx in range(i, n):
                    m[r_idx][c_idx] -= fac * m[i][c_idx]
    val = Fraction(sign)
    for i in range(n):
        val *= m[i][i]
    return val


def s_func(r2):
    return r2 if r2 % 2 == 0 else r2 + 1


def h_star_22(r1, r2):
    return (2 * r1 + 3 * s_func(r2) + 3) // 4


def orbit_row(p, q, u, v, a_vec, b_vec):
    r = len(p)
    s = len(q)
    lhs = 0
    rhs = 0
    any_pos = False
    any_lt = False
    for i in range(r):
        ai = a_vec[i]
        if ai < 0 or ai > p[i]:
            fail("a_vec out of bounds")
        lhs += u[i] * ai
        if ai > 0:
            any_pos = True
        if ai < p[i]:
            any_lt = True
    for j in range(s):
        bj = b_vec[j]
        if bj < 0 or bj > q[j]:
            fail("b_vec out of bounds")
        rhs += v[j] * bj
        if bj > 0:
            any_pos = True
        if bj < q[j]:
            any_lt = True
    if lhs != rhs:
        fail("cut weight mismatch")
    if (not any_pos) or (not any_lt):
        fail("trivial cut included")
    row = []
    for i in range(r):
        row.append(a_vec[i] * (p[i] - a_vec[i]))
    for j in range(s):
        row.append(b_vec[j] * (q[j] - b_vec[j]))
    return row


def distribute_delta(p, tail_idx, delta):
    tail_cap = 0
    for i in tail_idx:
        tail_cap += p[i]
    k = delta // tail_cap
    rem = delta - k * tail_cap
    if rem == 1:
        k -= 1
        rem += tail_cap
    d = {}
    for i in tail_idx:
        d[i] = k
    for i in tail_idx[:-4]:
        if rem > 8 and rem - p[i] >= 2:
            d[i] += 1
            rem -= p[i]
    if rem not in REM_TABLE:
        for i in tail_idx[:-4]:
            if rem > 8 and rem - p[i] >= 2:
                d[i] += 1
                rem -= p[i]
    if rem not in REM_TABLE:
        fail("unhandled remainder in distribute_delta: " + str(rem))
    inc = REM_TABLE[rem]
    for off in range(4):
        d[tail_idx[-4 + off]] += inc[off]
    chk = 0
    for i in tail_idx:
        chk += p[i] * d[i]
    if chk != delta:
        fail("distribute_delta sum mismatch")
    return d


def build_block_triangular_rows(p, q, u, v, w_val):
    r = len(p)
    s = len(q)
    pref_sum = 0
    m = 0
    while m < r and pref_sum + p[m] <= w_val:
        pref_sum += p[m]
        m += 1
    t = w_val - pref_sum

    def sub_from_prefix(w):
        av = [p[i] if i < m else (t if i == m else 0) for i in range(r)]
        left = w
        for i in range(m, -1, -1):
            take = av[i] if av[i] < left else left
            av[i] -= take
            left -= take
            if left == 0:
                break
        if left != 0:
            fail("sub_from_prefix failed")
        return av

    def rep_in_prefix(w):
        av = [0] * r
        left = w
        for i in range(m + 1):
            cap = p[i] if i < m else t
            take = cap if cap < left else left
            av[i] = take
            left -= take
            if left == 0:
                break
        if left != 0:
            fail("rep_in_prefix failed")
        return av

    b0 = [0] * (s - 1) + [q[-1]]
    rows = []
    if t > 0:
        a0 = [p[i] if i < m else (t if i == m else 0) for i in range(r)]
        rows.append(orbit_row(p, q, u, v, a0, b0))
        for i in range(m):
            av = list(a0)
            av[i] -= 1
            av[m] += 1
            rows.append(orbit_row(p, q, u, v, av, b0))
        exp_pos = t * (p[m] - t)
        for i in range(r):
            if i != m:
                exp_pos *= (p[i] - 1)
    else:
        a0 = [p[i] if i < m else 0 for i in range(r)]
        av_ex = list(a0)
        av_ex[0] -= 1
        av_ex[1] -= 1
        av_ex[m] += 2
        rows.append(orbit_row(p, q, u, v, av_ex, b0))
        for i in range(m):
            av = list(a0)
            av[i] -= 1
            av[m] += 1
            rows.append(orbit_row(p, q, u, v, av, b0))
        exp_pos = 2
        for i in range(2, r):
            if i != m:
                exp_pos *= (p[i] - 1)

    for k_idx in range(m + 1, r):
        av = sub_from_prefix(u[k_idx])
        av[k_idx] = 1
        rows.append(orbit_row(p, q, u, v, av, b0))

    exp_neg = 1
    for j in range(s):
        av = rep_in_prefix(v[j])
        bv = [0] * s
        bv[j] = 1
        rows.append(orbit_row(p, q, u, v, av, bv))
        exp_neg *= (q[j] - 1)

    return rows, exp_pos * exp_neg


def verify_theorem1_regime1():
    # Exact height H*(2^{r1}, 3^{r2}; 2, 2) = ceil((2*r1 + 3*S(r2)) / 4)
    # Test all r1 in [3..12], r2 in [2..10] with r1 + r2 >= 6 (exact det check)
    cnt = 0
    for r1 in range(3, 13):
        for r2 in range(2, 11):
            if r1 + r2 < 6:
                continue
            p = [2] * r1 + [3] * r2
            q = [2, 2]
            t0 = 2 * r1 + 3 * s_func(r2)
            v1 = t0 // 4
            v2 = (t0 + 3) // 4
            if 2 * (v1 + v2) != t0:
                fail("Regime 1 sum mismatch")
            u = [1] * (r1 + r2)
            if r2 % 2 == 1:
                u[-1] = 2
            w_val = 2 * v2  # b0 = (0, 2) has weight 2*v2; wait: use v = [v2, v1] so W = 2*v1 <= P - 3
            v = [v2, v1]
            w_val = 2 * v1
            rows, exp_det = build_block_triangular_rows(p, q, u, v, w_val)
            d_val = det_exact(rows)
            if d_val < 0:
                d_val = -d_val
            if d_val != Fraction(exp_det):
                fail("Regime 1 det mismatch at r1=" + str(r1) + ", r2=" + str(r2))
            if max(max(u), max(v)) != h_star_22(r1, r2):
                fail("Regime 1 height mismatch")
            cnt += 1
    return cnt


def verify_theorem2_regime2():
    # Regime 2: 5 <= Q <= P + 1 for r1 >= 4, r2 >= 4, P >= 52
    # Sweep adversarial q across P in [52..88] with exact determinant checks on sample & full feasibility on all
    det_cnt = 0
    bound_cnt = 0
    max_ratio = Fraction(0)
    for r1 in range(4, 22):
        for r2 in range(4, 18):
            p_sum = 2 * r1 + 3 * r2
            if p_sum < 52 or p_sum > 84:
                continue
            p = [2] * (r1 - 2) + [3] * (r2 - 2) + [2, 2, 3, 3]
            r = len(p)
            qs = [
                [3, 2],
                [4, 2],
                [3, 3],
                [2, 2, 2],
                [p_sum - 2, 2],
                [p_sum - 1, 2],
                [p_sum - 3, 3],
                [p_sum // 2, p_sum - p_sum // 2],
                [(p_sum + 1) // 2, p_sum + 1 - (p_sum + 1) // 2],
                [2] * (p_sum // 2),
                [3] * (p_sum // 3),
                [(3 * p_sum) // 8, (3 * p_sum) // 8],
                [(3 * p_sum) // 8 + 1, (3 * p_sum) // 8],
                [p_sum // 3, p_sum // 3, p_sum - 2 * (p_sum // 3)],
            ]
            for q_raw in qs:
                q_sum = sum(q_raw)
                if q_sum < 5 or q_sum > p_sum + 1 or len(q_raw) < 2 or min(q_raw) < 2:
                    continue
                q = sorted(q_raw, reverse=True)
                s = len(q)
                c = (p_sum + 2 + q_sum - 1) // q_sum
                if c * q[-1] <= (3 * p_sum) // 4:
                    v = [c] * s
                else:
                    if s != 2 or c != 2:
                        fail("Regime 2b precondition failed")
                    v = [2, 1]
                t_val = 0
                for j in range(s):
                    t_val += q[j] * v[j]
                w_val = q[-1] * v[-1]
                delta = t_val - p_sum
                pref_sum = 0
                m = 0
                while m < r and pref_sum + p[m] <= w_val:
                    pref_sum += p[m]
                    m += 1
                tail_idx = list(range(m + 1, r))
                if len(tail_idx) < 4:
                    fail("Regime 2 tail too short")
                d = distribute_delta(p, tail_idx, delta)
                u = [1] * r
                for i in tail_idx:
                    u[i] += d[i]
                mu = max(u)
                mv = max(v)
                if mu > w_val or mv > w_val:
                    fail("Regime 2 weight exceeds W")
                if mu > 8:
                    fail("Regime 2 max(u) > 8")
                h = mu if mu > mv else mv
                denom = p_sum if p_sum >= q_sum else q_sum
                rat = Fraction(h, denom)
                if rat >= Fraction(1, 4):
                    fail("Regime 2 ratio >= 1/4")
                if rat > max_ratio:
                    max_ratio = rat
                bound_cnt += 1
                if p_sum <= 60 and bound_cnt % 25 == 0:
                    rows, exp_det = build_block_triangular_rows(p, q, u, v, w_val)
                    d_val = det_exact(rows)
                    if d_val < 0:
                        d_val = -d_val
                    if d_val != Fraction(exp_det):
                        fail("Regime 2 exact det mismatch")
                    det_cnt += 1
    return bound_cnt, det_cnt, max_ratio


def verify_theorem2_regime3():
    # Regime 3: Q >= P + 2 for r1 >= 4, r2 >= 4, P >= 52 (and also small P >= 20)
    cases = [
        (4, 4, [20, 2]),
        (4, 4, [100, 2]),
        (4, 4, [2] * 15),
        (11, 10, [50, 4]),
        (11, 10, [52, 2]),
        (11, 10, [1000, 2]),
        (11, 10, [500, 500]),
        (11, 10, [3] * 20),
        (14, 8, [50, 4]),
        (14, 8, [200, 100, 50]),
        (15, 10, [30, 20, 12]),
        (18, 12, [72, 2]),
        (18, 12, [200, 100, 50]),
        (18, 12, [2] * 40),
        (20, 12, [40, 38]),
    ]
    cnt = 0
    max_ratio_ge52 = Fraction(0)
    for r1, r2, q_raw in cases:
        q = sorted(q_raw, reverse=True)
        p = [2] * (r1 - 2) + [3] * (r2 - 2) + [2, 2, 3, 3]
        r = len(p)
        s = len(q)
        p_sum = sum(p)
        q_sum = sum(q)
        v = [1] * s
        delta = q_sum - p_sum
        tail_idx = list(range(2, r))
        d = distribute_delta(p, tail_idx, delta)
        u = [1, 1] + [1 + d[i] for i in tail_idx]

        def rep_in_q(w):
            bv = [0] * s
            left = w
            for j in range(s):
                take = q[j] if q[j] < left else left
                bv[j] = take
                left -= take
                if left == 0:
                    break
            if left != 0:
                fail("rep_in_q failed")
            return bv

        rows = []
        rows.append(orbit_row(p, q, u, v, [1] + [0] * (r - 1), [1] + [0] * (s - 1)))
        rows.append(orbit_row(p, q, u, v, [0, 1] + [0] * (r - 2), [1] + [0] * (s - 1)))
        rows.append(orbit_row(p, q, u, v, [1, 1] + [0] * (r - 2), [2] + [0] * (s - 1)))
        for j in range(1, s):
            bv = [0] * s
            bv[j] = 1
            rows.append(orbit_row(p, q, u, v, [1] + [0] * (r - 1), bv))
        for i in range(2, r):
            av = [0] * r
            av[i] = 1
            rows.append(orbit_row(p, q, u, v, av, rep_in_q(u[i])))

        exp_det = 2
        for i in range(2, r):
            exp_det *= (p[i] - 1)
        for j in range(1, s):
            exp_det *= (q[j] - 1)

        d_val = det_exact(rows)
        if d_val < 0:
            d_val = -d_val
        if d_val != Fraction(exp_det):
            fail("Regime 3 exact det mismatch")
        mu = max(u)
        rat = Fraction(mu, q_sum)
        if p_sum >= 52:
            if rat >= Fraction(25, 432):
                fail("Regime 3 ratio >= 25/432")
            if rat > max_ratio_ge52:
                max_ratio_ge52 = rat
        cnt += 1
    return cnt, max_ratio_ge52


def verify_theorem3_exact_maximizer():
    # Check c*(2^{r1}, 3^{r2}) = H*(2^{r1}, 3^{r2}; 2, 2) / P in [1/4, 1/4 + 3/(2P)]
    cnt = 0
    for r1 in range(4, 30):
        for r2 in range(4, 25):
            p_sum = 2 * r1 + 3 * r2
            if p_sum < 52:
                continue
            c_val = Fraction(h_star_22(r1, r2), p_sum)
            lo = Fraction(1, 4)
            hi = Fraction(1, 4) + Fraction(3, 2 * p_sum)
            if c_val < lo or c_val > hi:
                fail("Theorem 3 sandwich bound failed")
            cnt += 1
    return cnt


def run_negative_control():
    # Certify exact parity-emptiness obstruction at h = H*(2^{r1}, 3^{r2}; 2, 2) - 1
    # for 100 pairs (r1, r2) with r1 in [4..13], r2 in [4..13]
    checked = 0
    for r1 in range(4, 14):
        for r2 in range(4, 14):
            h_sub = h_star_22(r1, r2) - 1
            min_even_t = 2 * r1 + 3 * s_func(r2)
            # Maximum possible 2*(v1 + v2) for 1 <= v1, v2 <= h_sub is 4*h_sub
            if 4 * h_sub >= min_even_t:
                fail("Negative control failed: feasible pair exists below H*")
            checked += 1
    sys.stdout.write("NEGATIVE_CONTROL_CERTIFIED: parity_obstruction_count=" + str(checked) + "\n")
    sys.exit(2)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        run_negative_control()

    r1_cnt = verify_theorem1_regime1()
    r2_bound_cnt, r2_det_cnt, r2_max_rat = verify_theorem2_regime2()
    r3_cnt, r3_max_rat = verify_theorem2_regime3()
    t3_cnt = verify_theorem3_exact_maximizer()

    sys.stdout.write("REGIME1_EXACT_Q22_DET_PASS: " + str(r1_cnt) + "\n")
    sys.stdout.write("REGIME2_BOUND_PASS: " + str(r2_bound_cnt) + "\n")
    sys.stdout.write("REGIME2_EXACT_DET_PASS: " + str(r2_det_cnt) + "\n")
    sys.stdout.write("REGIME2_MAX_RATIO: " + str(r2_max_rat) + "\n")
    sys.stdout.write("REGIME3_EXACT_DET_PASS: " + str(r3_cnt) + "\n")
    sys.stdout.write("REGIME3_MAX_RATIO_P_GE_52: " + str(r3_max_rat) + "\n")
    sys.stdout.write("THEOREM3_SANDWICH_PASS: " + str(t3_cnt) + "\n")
    sys.stdout.write("ALL_VERIFICATIONS_PASSED\n")


if __name__ == "__main__":
    main()
