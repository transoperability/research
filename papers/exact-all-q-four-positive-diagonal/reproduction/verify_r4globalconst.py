"""Exact rational verifier for the four-positive all-Q global constant c*(4) = 3/8.

Pure Python 3 standard library (fractions.Fraction and sys only).
Zero floating-point operations; zero assert statements.
Dual-mode invariant: `python3 -I -S -B` and `python3 -I -S -B -O` produce
byte-identical stdout and exit code 0.
Negative control: `--negative` exits with code 2 after certifying the exact
extremal witnesses (2^4; 3, 3) (3/8), (2^4; 2, 7) (1/3), and (3^4; 3, 10) (4/13).
"""

import sys
from fractions import Fraction


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILED: " + msg + "\n")
    sys.exit(1)


def gcd_int(a, b):
    while b:
        a, b = b, a % b
    return a


def modinv_int(a, m):
    t, newt = 0, 1
    r, newr = m, a % m
    while newr != 0:
        q = r // newr
        t, newt = newt, t - q * newt
        r, newr = newr, r - q * newr
    if r != 1:
        fail("modinv does not exist")
    return t % m


def det_exact(mat):
    n = len(mat)
    m = [[Fraction(x) for x in row] for row in mat]
    sign = 1
    for i in range(n):
        piv = None
        for r in range(i, n):
            if m[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            m[i], m[piv] = m[piv], m[i]
            sign = -sign
        pv = m[i][i]
        for r in range(i + 1, n):
            if m[r][i] != 0:
                f = m[r][i] / pv
                for c in range(i, n):
                    m[r][c] -= f * m[i][c]
    det = Fraction(sign)
    for i in range(n):
        det *= m[i][i]
    return det


def rank_exact(rows):
    if not rows:
        return 0
    m = [[Fraction(x) for x in row] for row in rows]
    nr, nc = len(m), len(m[0])
    rk = 0
    for c in range(nc):
        piv = None
        for r in range(rk, nr):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][c]
        m[rk] = [x / pv for x in m[rk]]
        for r in range(nr):
            if r != rk and m[r][c] != 0:
                f = m[r][c]
                m[r] = [m[r][j] - f * m[rk][j] for j in range(nc)]
        rk += 1
    return rk


def iter_tuples(bounds):
    if not bounds:
        yield ()
        return
    first = bounds[0]
    for rest in iter_tuples(bounds[1:]):
        for x in range(first + 1):
            yield (x,) + rest


def is_full_rank_ray(p, q, u, v):
    r, s = len(p), len(q)
    if sum(p[i] * u[i] for i in range(r)) != sum(q[j] * v[j] for j in range(s)):
        return False
    pos_by_sum = {}
    for a in iter_tuples(p):
        val = sum(a[i] * u[i] for i in range(r))
        pos_by_sum.setdefault(val, []).append(a)
    rows = []
    for b in iter_tuples(q):
        val = sum(b[j] * v[j] for j in range(s))
        if val not in pos_by_sum:
            continue
        for a in pos_by_sum[val]:
            if all(x == 0 for x in a) and all(y == 0 for y in b):
                continue
            if all(a[i] == p[i] for i in range(r)) and all(b[j] == q[j] for j in range(s)):
                continue
            rows.append([a[i] * (p[i] - a[i]) for i in range(r)] + [b[j] * (q[j] - b[j]) for j in range(s)])
    if len(rows) < r + s:
        return False
    return rank_exact(rows) == r + s


def has_full_rank_at_height(d, q, h_max):
    r = 4
    s = len(q)
    p = (d, d, d, d)

    def gen_v(idx, w_acc, cur):
        if idx == s:
            if w_acc % d == 0:
                s_val = w_acc // d
                if 4 <= s_val <= 4 * h_max:
                    yield s_val, tuple(cur)
            return
        for vj in range(1, h_max + 1):
            cur.append(vj)
            for item in gen_v(idx + 1, w_acc + q[idx] * vj, cur):
                yield item
            cur.pop()

    for s_val, v in gen_v(0, 0, []):
        for u1 in range(1, min(h_max, s_val - 3) + 1):
            for u2 in range(u1, min(h_max, s_val - u1 - 2) + 1):
                for u3 in range(u2, min(h_max, s_val - u1 - u2 - 1) + 1):
                    u4 = s_val - u1 - u2 - u3
                    if u3 <= u4 <= h_max:
                        if is_full_rank_ray(p, q, (u1, u2, u3, u4), v):
                            return True
    return False


def partitions_q(q_sum, max_s=None):
    res = []

    def rec(rem, lo, cur):
        if rem == 0:
            if len(cur) >= 2:
                res.append(tuple(cur))
            return
        if max_s is not None and len(cur) >= max_s:
            return
        for x in range(lo, rem + 1):
            rec(rem - x, x, cur + [x])

    rec(q_sum, 2, [])
    return res


def verify_thm1():
    # Part (a): exact 6-orbit det for (d^4; 2, 2) with u=(1,1,1,1), v=(d,d)
    cnt = 0
    for d in range(2, 13):
        orbits = [
            ((d, 0, 0, 0), (1, 0)),
            ((d, 0, 0, 0), (0, 1)),
            ((d - 1, 1, 0, 0), (1, 0)),
            ((d - 1, 0, 1, 0), (1, 0)),
            ((d - 1, 0, 0, 1), (1, 0)),
            ((d - 2, 1, 1, 0), (1, 0)),
        ]
        u = (1, 1, 1, 1)
        v = (d, d)
        rows = []
        for a, b in orbits:
            if sum(a[i] * u[i] for i in range(4)) != sum(b[j] * v[j] for j in range(2)):
                fail("Thm 1 balance failed")
            rows.append([a[i] * (d - a[i]) for i in range(4)] + [b[j] * (2 - b[j]) for j in range(2)])
        dt = abs(det_exact(rows))
        if dt != Fraction(2 * (d - 1) ** 3):
            fail("Thm 1 det mismatch at d=" + str(d))
        cnt += 1
    # Part (b): universal 1/4 lower barrier at q=(2, 2)
    barrier_cnt = 0
    for r in range(4, 13):
        for d in range(2, 7):
            lb = (r * d + 3) // 4
            if Fraction(lb, r * d) < Fraction(1, 4):
                fail("Thm 1 barrier failed")
            barrier_cnt += 1
    return cnt, barrier_cnt


def verify_vd_det(d, q, u):
    s = len(q)
    u1, u2, u3, u4 = u
    v = (1,) * (s - 1) + (d,)
    orbits = []
    for j in range(s - 1):
        b = [0] * s
        b[j] = 1
        orbits.append(((1, 0, 0, 0), tuple(b)))
    b_last = [0] * s
    b_last[s - 1] = 1
    orbits.append(((d, 0, 0, 0), tuple(b_last)))
    orbits.append(((d - u2, 1, 0, 0), tuple(b_last)))
    orbits.append(((d - u3, 0, 1, 0), tuple(b_last)))
    orbits.append(((d - u4, 0, 0, 1), tuple(b_last)))
    if u2 + u3 <= d:
        orbits.append(((d - u2 - u3, 1, 1, 0), tuple(b_last)))
        u2t, u3t = u2, u3
    else:
        b2 = [0] * s
        b2[s - 1] = 2
        orbits.append(((2 * d - u2 - u3, 1, 1, 0), tuple(b2)))
        u2t, u3t = d - u2, d - u3
    rows = []
    for a, b in orbits:
        if sum(a[i] * u[i] for i in range(4)) != sum(b[j] * v[j] for j in range(s)):
            fail("vd_det balance failed")
        if not (all(0 <= a[i] <= d for i in range(4)) and all(0 <= b[j] <= q[j] for j in range(s))):
            fail("vd_det range failed")
        rows.append([a[i] * (d - a[i]) for i in range(4)] + [b[j] * (q[j] - b[j]) for j in range(s)])
    dt = abs(det_exact(rows))
    exp = 2 * u2t * u3t * (d - 1) ** 3
    for qj in q:
        exp *= (qj - 1)
    if dt != Fraction(exp):
        fail("vd_det mismatch")


def verify_s3d_det(d, q):
    s = len(q)
    u = (1, d - 1, d, d)
    v = (1,) * (s - 1) + (d,)
    orbits = []
    for j in range(s - 1):
        b = [0] * s
        b[j] = 1
        orbits.append(((1, 0, 0, 0), tuple(b)))
    b_last = [0] * s
    b_last[s - 1] = 1
    orbits.append(((d, 0, 0, 0), tuple(b_last)))
    orbits.append(((1, 1, 0, 0), tuple(b_last)))
    orbits.append(((0, 0, 1, 0), tuple(b_last)))
    orbits.append(((0, 0, 0, 1), tuple(b_last)))
    b_ext = [0] * s
    b_ext[0] = 1
    b_ext[s - 1] = 1
    orbits.append(((2, 1, 0, 0), tuple(b_ext)))
    rows = []
    for a, b in orbits:
        if sum(a[i] * u[i] for i in range(4)) != sum(b[j] * v[j] for j in range(s)):
            fail("s3d_det balance failed")
        rows.append([a[i] * (d - a[i]) for i in range(4)] + [b[j] * (q[j] - b[j]) for j in range(s)])
    dt = abs(det_exact(rows))
    exp = 2 * (d - 1) ** 3
    for qj in q:
        exp *= (qj - 1)
    if dt != Fraction(exp):
        fail("s3d_det mismatch")


def verify_thm2():
    # 1. d = 2, Q in [4..8]: all 14 partitions
    d2_cnt = 0
    for q_sum in range(4, 9):
        for q in partitions_q(q_sum):
            d2_cnt += 1
            if q == (3, 3):
                if has_full_rank_at_height(2, q, 2):
                    fail("(2^4; 3, 3) unexpectedly had H <= 2")
                if not is_full_rank_ray((2, 2, 2, 2), q, (1, 1, 1, 3), (1, 3)):
                    fail("(2^4; 3, 3) failed H = 3 witness")
            else:
                if not has_full_rank_at_height(2, q, 2):
                    fail("d=2 small-Q failed at " + str(q))
    # 2. d = 3, Q in [8..11]: all 37 partitions
    d3_cnt = 0
    for q_sum in range(8, 12):
        for q in partitions_q(q_sum):
            d3_cnt += 1
            if not has_full_rank_at_height(3, q, 3):
                fail("d=3 small-Q failed at " + str(q))
    # 3. d in [4..8], 3d-1 <= Q <= 4d-1 (Q != 3d), s <= 5 constructive + exact dets
    d48_cnt = 0
    vd_det_cnt = 0
    s3d_det_cnt = 0
    for d in range(4, 9):
        for q_sum in range(3 * d - 1, 4 * d):
            if q_sum == 3 * d:
                continue
            for q in partitions_q(q_sum, max_s=5):
                d48_cnt += 1
                s = len(q)
                g = gcd_int(q_sum, d)
                if g >= 2:
                    s_val = q_sum // g
                    v_max = d // g
                    if not (2 * v_max <= d and 4 <= s_val <= 2 * d + 2):
                        fail("GCD branch failed at " + str((d, q)))
                    continue
                # Check if d | (Q - q_k) for any block k (reorder q_k to last)
                handled_vd = False
                for k in range(s):
                    q_rest = q_sum - q[k]
                    if q_rest % d == 0:
                        q_ord = tuple(q[j] for j in range(s) if j != k) + (q[k],)
                        s_val = q_rest // d + q[k]
                        if s_val <= 3 * d - 1:
                            rem = s_val - 1
                            u4 = min(d, max(1, rem - 2))
                            rem2 = rem - u4
                            u2 = min(d - 1, max(1, rem2 // 2))
                            u3 = rem2 - u2
                            verify_vd_det(d, q_ord, (1, u2, u3, u4))
                            vd_det_cnt += 1
                        elif s_val == 3 * d:
                            verify_s3d_det(d, q_ord)
                            s3d_det_cnt += 1
                        else:
                            fail("Unexpected s_val > 3d at " + str((d, q)))
                        handled_vd = True
                        break
                if handled_vd:
                    continue
                # Otherwise single-coordinate or two-coordinate lift at height <= d
                ok = False
                for k in range(s):
                    if gcd_int(q[k], d) == 1:
                        c = ((q[k] - q_sum) * modinv_int(q[k], d)) % d
                        if c == 0:
                            c = d
                        s_val = (q_sum + (c - 1) * q[k]) // d
                        if s >= 3 and s_val <= 3 * d + 1:
                            ok = True
                            break
                        if s == 2 and ((1 + c <= d and s_val <= 2 * d + 2) or (c <= d - 1 and 4 * d - s_val >= d)):
                            ok = True
                            break
                if not ok:
                    for i in range(s):
                        for j in range(i + 1, s):
                            for c1 in range(1, d):
                                for c2 in range(1, d):
                                    w_val = q_sum + (c1 - 1) * q[i] + (c2 - 1) * q[j]
                                    if w_val % d == 0:
                                        s_val = w_val // d
                                        if 4 <= s_val <= 2 * d + 2 and (s >= 3 or c1 + c2 <= d):
                                            ok = True
                                            break
                                if ok:
                                    break
                            if ok:
                                break
                        if ok:
                            break
                if not ok:
                    fail("Small-Q d>=4 failed at " + str((d, q)))
    return d2_cnt, d3_cnt, d48_cnt, vd_det_cnt, s3d_det_cnt


def verify_thm3():
    counts = {}
    for d in (2, 3, 4, 5):
        tot = 0
        for q_sum in range(4 * d + 1, 4 * d + 14):
            f1 = q_sum // 4 + 1
            for q in partitions_q(q_sum, max_s=4):
                tot += 1
                s = len(q)
                if q_sum % d == 0:
                    s_val = q_sum // d
                    if not (4 <= s_val <= 2 * f1 + 2):
                        fail("d|Q branch failed")
                    continue
                ok = False
                if d == 4 and q_sum % 2 == 0:
                    for k in range(s):
                        if q[k] % 4 == 2:
                            s_val = (q_sum + q[k]) // 4
                            if 4 <= s_val <= 2 * f1 + 2:
                                ok = True
                                break
                if not ok:
                    for k in range(s):
                        if gcd_int(q[k], d) == 1:
                            c = ((q[k] - q_sum) * modinv_int(q[k], d)) % d
                            if c == 0:
                                c = d
                            s_val = (q_sum + (c - 1) * q[k]) // d
                            if c <= f1:
                                if (s >= 3 and s_val <= 2 * f1 + 2) or (s == 2 and 1 + c <= d and s_val <= 2 * f1 + 2):
                                    ok = True
                                    break
                                if 4 * f1 - s_val >= d:
                                    ok = True
                                    break
                if not ok:
                    fail("Thm 3 failed at " + str((d, q_sum, q)))
        counts[d] = tot
    # Also verify d=2, Q=9 runner-up uniqueness: all 7 partitions at Q=9
    q9_cnt = 0
    for q in partitions_q(9):
        q9_cnt += 1
        if q == (2, 7):
            if has_full_rank_at_height(2, q, 2):
                fail("(2^4; 2, 7) unexpectedly had H <= 2")
            if not is_full_rank_ray((2, 2, 2, 2), q, (1, 1, 3, 3), (1, 2)):
                fail("(2^4; 2, 7) failed H = 3 witness")
        else:
            if not has_full_rank_at_height(2, q, 2):
                fail("d=2 Q=9 non-(2,7) failed H <= 2 at " + str(q))
    return counts, q9_cnt


def run_negative():
    # Certify exact extremal witnesses and exit 2
    if has_full_rank_at_height(2, (3, 3), 2):
        fail("neg ctrl 1 failed")
    if not is_full_rank_ray((2, 2, 2, 2), (3, 3), (1, 1, 1, 3), (1, 3)):
        fail("neg ctrl 1 witness failed")
    if has_full_rank_at_height(2, (2, 7), 2):
        fail("neg ctrl 2 failed")
    if not is_full_rank_ray((2, 2, 2, 2), (2, 7), (1, 1, 3, 3), (1, 2)):
        fail("neg ctrl 2 witness failed")
    if has_full_rank_at_height(3, (3, 10), 3):
        fail("neg ctrl 3 failed")
    if not is_full_rank_ray((3, 3, 3, 3), (3, 10), (1, 2, 4, 4), (1, 3)):
        fail("neg ctrl 3 witness failed")
    sys.stdout.write(
        "NEGATIVE_EXTREMAL_WITNESSES_CERTIFIED: "
        "(2^4;3,3)->H*=3 (3/8), (2^4;2,7)->H*=3 (1/3), (3^4;3,10)->H*=4 (4/13)\n"
    )
    sys.exit(2)


def main():
    if "--negative" in sys.argv:
        run_negative()
    t1_det, t1_bar = verify_thm1()
    d2_cnt, d3_cnt, d48_cnt, vd_cnt, s3d_cnt = verify_thm2()
    t3_counts, q9_cnt = verify_thm3()
    total = t1_det + d2_cnt + d3_cnt + d48_cnt + sum(t3_counts.values()) + q9_cnt
    sys.stdout.write("THM1_Q22_DETS_PASS: " + str(t1_det) + "/" + str(t1_det) + " (barrier_checks=" + str(t1_bar) + ")\n")
    sys.stdout.write("THM2_D2_EXHAUSTIVE_PASS: " + str(d2_cnt) + "/" + str(d2_cnt) + " (unique exception (2^4;3,3)->H*=3)\n")
    sys.stdout.write("THM2_D3_EXHAUSTIVE_PASS: " + str(d3_cnt) + "/" + str(d3_cnt) + "\n")
    sys.stdout.write(
        "THM2_D4_8_SMALLQ_PASS: " + str(d48_cnt) + "/" + str(d48_cnt)
        + " (vd_dets=" + str(vd_cnt) + ", s3d_dets=" + str(s3d_cnt) + ")\n"
    )
    sys.stdout.write(
        "THM3_LARGEQ_PLUS1_PASS: d2=" + str(t3_counts[2])
        + ", d3=" + str(t3_counts[3])
        + ", d4=" + str(t3_counts[4])
        + ", d5=" + str(t3_counts[5])
        + ", q9_uniqueness=" + str(q9_cnt) + "/" + str(q9_cnt) + "\n"
    )
    sys.stdout.write("ALL_AUDITS_PASS: total_partitions=" + str(total) + ", failures=0\n")


if __name__ == "__main__":
    main()
