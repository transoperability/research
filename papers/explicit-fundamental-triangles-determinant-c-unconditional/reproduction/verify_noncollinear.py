"""Pure-rational exact verifier for:
Explicit Fundamental Triangles of Determinant +-c, Unconditional Odd-Sum
Non-Collinearity, and Complete Unshifted Single-Lift Classification for
Two-Block Diagonal Partitions on the Lorentz Cut-Cone Boundary (Version 1.0.1).

Standard library only: fractions.Fraction and sys.
Zero floating-point arithmetic, zero assert statements.
"""

from fractions import Fraction
import sys


def igcd(a, b):
    a = -a if a < 0 else a
    b = -b if b < 0 else b
    while b:
        a, b = b, a % b
    return a


def exact_rank_s2(d, q1, q2, u1, u2, c):
    """Exact Gaussian elimination over Q (Fraction) on all balanced orbits."""
    pos = {}
    for a1 in range(d + 1):
        for a2 in range(d + 1):
            pos.setdefault(u1 * a1 + u2 * a2, []).append((a1, a2))

    basis = {}
    for b1 in range(q1 + 1):
        for b2 in range(q2 + 1):
            alist = pos.get(b1 + c * b2)
            if alist is None:
                continue
            c3 = b1 * (q1 - b1)
            c4 = b2 * (q2 - b2)
            for a1, a2 in alist:
                if len(basis) == 4:
                    return 4
                row = [
                    Fraction(a1 * (d - a1)),
                    Fraction(a2 * (d - a2)),
                    Fraction(c3),
                    Fraction(c4),
                ]
                for col, prow in basis.items():
                    if row[col] != 0:
                        fac = row[col]
                        row = [row[k] - fac * prow[k] for k in range(4)]
                for k in range(4):
                    if row[k] != 0:
                        inv = Fraction(1, row[k])
                        basis[k] = [x * inv for x in row]
                        break
    return len(basis)


def fundamental_triangle(c, r):
    """Return explicit closed-form fundamental triangle (P0, P1, P2) in [0..d-2]^2
    for 3 <= c <= d and 1 <= r <= c - 2."""
    if c == 3:
        return ((1, 0), (0, 2), (2, 1))
    if r == 1:
        return ((c - 2, 0), (c - 4, 1), (2, c - 2))
    if r == c - 2:
        return ((c - 2, 0), (c - 3, 2), (0, c - 4))
    return ((c - 2, 0), (c - 3 - r, r), (r - 1, c - r))


def suite_1_fundamental_triangle_global():
    """Verify Theorem 1 closed-form fundamental triangles (box bounds, congruence,
    exact det = +-c, 0 <= b2 <= q2, and P0 having 0 < b2 = u1 < q2) across ALL
    d in [4..20], 2d < Q <= 3d + 15, q1 < 2c, S odd, c not dividing u1 and c not dividing u2."""
    checked = 0
    c3_cnt = 0
    r1_cnt = 0
    r_cm2_cnt = 0
    int_cnt = 0
    for d in range(4, 21):
        for Q in range(2 * d + 1, 3 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q2 in range(2, Q - 1):
                if igcd(q2, d) != 1:
                    continue
                q1 = Q - q2
                dl = None
                for x in range(1, d):
                    if (Q + x * q2) % d == 0:
                        dl = x
                        break
                c = 1 + dl
                if q1 >= 2 * c:
                    continue
                W = q1 + c * q2
                S = W // d
                if S % 2 == 0:
                    continue
                u1 = S // 2
                u2 = u1 + 1
                r = u1 % c
                if r == 0 or r == c - 1:
                    continue
                tri = fundamental_triangle(c, r)
                (x0, y0), (x1, y1), (x2, y2) = tri
                det = (x1 - x0) * (y2 - y0) - (y1 - y0) * (x2 - x0)
                if det != c and det != -c:
                    return False, f"det mismatch d={d} c={c} r={r} det={det}"
                for idx, (x, y) in enumerate(tri):
                    if not (0 <= x <= d - 2 and 0 <= y <= d - 2):
                        return False, f"box fail d={d} c={c} r={r} pt={(x, y)}"
                    w = u1 * x + u2 * (y + 2)
                    if (w - 2) % c != 0:
                        return False, f"mod fail d={d} c={c} r={r} pt={(x, y)}"
                    b2 = (w - 2) // c
                    if not (0 <= b2 <= q2):
                        return False, f"b2 fail d={d} q=({q1},{q2}) c={c} r={r} b2={b2}"
                    if idx == 0 and not (0 < b2 < q2 and b2 == u1):
                        return False, f"P0 b2 fail d={d} q=({q1},{q2}) b2={b2}"
                checked += 1
                if c == 3:
                    c3_cnt += 1
                elif r == 1:
                    r1_cnt += 1
                elif r == c - 2:
                    r_cm2_cnt += 1
                else:
                    int_cnt += 1
    return True, f"triangles={checked} c3={c3_cnt} r1={r1_cnt} r_cm2={r_cm2_cnt} interior={int_cnt}"


def suite_2_exact_rank_cross_check():
    """Cross-verify exact Fraction rank = 4 and H <= floor(Q/2) on all odd-S
    partitions with c not dividing u1 and c not dividing u2 for d in [4..12], 2d < Q <= 2d + 15."""
    certs = 0
    for d in range(4, 13):
        for Q in range(2 * d + 1, 2 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q2 in range(2, Q - 1):
                if igcd(q2, d) != 1:
                    continue
                q1 = Q - q2
                dl = None
                for x in range(1, d):
                    if (Q + x * q2) % d == 0:
                        dl = x
                        break
                c = 1 + dl
                if q1 >= 2 * c:
                    continue
                W = q1 + c * q2
                S = W // d
                if S % 2 == 0:
                    continue
                u1 = S // 2
                u2 = u1 + 1
                r = u1 % c
                if r == 0 or r == c - 1:
                    continue
                if max(u2, c) > Q // 2:
                    return False, f"height fail d={d} q=({q1},{q2})"
                rk = exact_rank_s2(d, q1, q2, u1, u2, c)
                if rk != 4:
                    return False, f"rank fail d={d} q=({q1},{q2})"
                certs += 1
    return True, f"certs={certs} exceptions=0"


def suite_3_t1_divisibility_clearing():
    """Verify Theorem 2 across d in [4..12], 2d < Q <= 2d + 15:
    t=1 shift clears L_even and L_odd for c >= 3, cannot clear L_odd at c = 2
    (since u1^(1) + u2^(1) = S is odd, exactly one shifted weight is even),
    and preserves u1^(1) >= 1, height <= floor(Q/2), and full rank 4 on all 168 instances."""
    even_cleared = 0
    odd_cleared_c3 = 0
    odd_cleared_cge4 = 0
    odd_c2_unclearable = 0
    for d in range(4, 13):
        for Q in range(2 * d + 1, 2 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q2 in range(2, Q - 1):
                if igcd(q2, d) != 1:
                    continue
                q1 = Q - q2
                dl = None
                for x in range(1, d):
                    if (Q + x * q2) % d == 0:
                        dl = x
                        break
                c = 1 + dl
                if q1 >= 2 * c:
                    continue
                W = q1 + c * q2
                S = W // d
                u1, u2 = S // 2, (S + 1) // 2
                if S % 2 == 0 and igcd(u1, c) > 1:
                    u1s, u2s = u1 - 1, u2 + 1
                    if u1s % c == 0 or u2s % c == 0:
                        return False, f"even clear fail d={d} q=({q1},{q2})"
                    if u1s < 1 or max(u2s, c) > Q // 2:
                        return False, f"even height fail d={d} q=({q1},{q2})"
                    if exact_rank_s2(d, q1, q2, u1s, u2s, c) != 4:
                        return False, f"even rank fail d={d} q=({q1},{q2})"
                    even_cleared += 1
                elif S % 2 == 1 and (u1 % c == 0 or u2 % c == 0):
                    u1s, u2s = u1 - 1, u2 + 1
                    if c >= 3:
                        if u1s % c == 0 or u2s % c == 0:
                            return False, f"odd clear fail d={d} q=({q1},{q2}) c={c}"
                    else:
                        if (u1s % 2 == 0) == (u2s % 2 == 0):
                            return False, f"c=2 parity fail d={d} q=({q1},{q2})"
                    if u1s < 1 or max(u2s, c) > Q // 2:
                        return False, f"odd height fail d={d} q=({q1},{q2})"
                    if exact_rank_s2(d, q1, q2, u1s, u2s, c) != 4:
                        return False, f"odd rank fail d={d} q=({q1},{q2})"
                    if c == 3:
                        odd_cleared_c3 += 1
                    elif c >= 4:
                        odd_cleared_cge4 += 1
                    else:
                        odd_c2_unclearable += 1
    odd_cleared_cge3 = odd_cleared_c3 + odd_cleared_cge4
    total_cleared = even_cleared + odd_cleared_cge3
    total = total_cleared + odd_c2_unclearable
    if (even_cleared, odd_cleared_c3, odd_cleared_cge4, odd_c2_unclearable) != (96, 11, 48, 13):
        return (
            False,
            f"count mismatch even={even_cleared} odd_c3={odd_cleared_c3} "
            f"odd_cge4={odd_cleared_cge4} odd_c2={odd_c2_unclearable}",
        )
    return (
        True,
        f"total={total} cleared={total_cleared} even_cleared={even_cleared} "
        f"odd_cleared_cge3={odd_cleared_cge3} (c3={odd_cleared_c3},cge4={odd_cleared_cge4}) "
        f"odd_c2_unclearable={odd_c2_unclearable} rank4_all={total}",
    )


def run_negative_control():
    """Falsification control: when c | u2 (r = c - 1) on d = 7, q = (7, 12),
    c = 7, u = (6, 7), all coupled starting points at b1 = 2 collapse onto the
    single vertical line x = d - 2 = 5 (all 2x2 determinants vanish identically)
    and rank drops to 3 < 4."""
    d, q1, q2, u1, u2, c = 7, 7, 12, 6, 7, 7
    pts = []
    for x in range(0, d - 1):
        for y in range(0, d - 1):
            w = u1 * x + u2 * (y + 2)
            if (w - 2) % c == 0:
                b2 = (w - 2) // c
                if 0 <= b2 <= q2:
                    pts.append((x, y))
    xs = sorted(set(p[0] for p in pts))
    rk = exact_rank_s2(d, q1, q2, u1, u2, c)
    print(
        f"NEGATIVE_CONTROL_RESULT: partition=(7,7;7,12) u=(6, 7) v=(1, 7) "
        f"coupled_pts={len(pts)} unique_x={xs} rank={rk} expected_full_rank=4"
    )
    if xs == [5] and rk == 3:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: collinear collapse on x=d-2 confirmed (exit 2)")
        return 2
    print("NEGATIVE_CONTROL_UNEXPECTED_RESULT")
    return 1


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        return run_negative_control()

    ok1, msg1 = suite_1_fundamental_triangle_global()
    if not ok1:
        print(f"SUITE_1_FUNDAMENTAL_TRIANGLE: FAIL {msg1}")
        return 1
    print(f"SUITE_1_FUNDAMENTAL_TRIANGLE: PASS {msg1}")

    ok2, msg2 = suite_2_exact_rank_cross_check()
    if not ok2:
        print(f"SUITE_2_EXACT_RANK_ODD: FAIL {msg2}")
        return 1
    print(f"SUITE_2_EXACT_RANK_ODD: PASS {msg2}")

    ok3, msg3 = suite_3_t1_divisibility_clearing()
    if not ok3:
        print(f"SUITE_3_T1_LOCUS_CLEARING: FAIL {msg3}")
        return 1
    print(f"SUITE_3_T1_LOCUS_CLEARING: PASS {msg3}")

    print("ALL_SUITES_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
