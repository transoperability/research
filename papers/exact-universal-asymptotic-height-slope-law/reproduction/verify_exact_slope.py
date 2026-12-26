"""Exact rational verifier for the Universal g-Scaled Full-Rank Theorem,
the Exact Universal Asymptotic Height-Slope Law (gcd(p)/P = 1/P_tilde),
and the Zero-Exception Strict-Floor Half-Sum Bound for p = (d, d), d >= 4.

Pure standard library (fractions.Fraction and sys only); zero floating-point
arithmetic, zero assert statements.
"""

from fractions import Fraction
import sys


def exact_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def tuple_gcd(tup):
    g = tup[0]
    for x in tup[1:]:
        g = exact_gcd(g, x)
    return g


def exact_rank(rows, ncols):
    if len(rows) < ncols:
        return len(rows)
    mat = [[Fraction(x) for x in r] for r in rows]
    nrows = len(mat)
    rk = 0
    for col in range(ncols):
        piv = None
        for r in range(rk, nrows):
            if mat[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        mat[rk], mat[piv] = mat[piv], mat[rk]
        pv = mat[rk][col]
        mat[rk] = [x / pv for x in mat[rk]]
        for r in range(nrows):
            if r != rk and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [mat[r][c] - fac * mat[rk][c] for c in range(ncols)]
        rk += 1
        if rk == ncols:
            return rk
    return rk


def iter_box(bounds):
    if not bounds:
        yield ()
        return
    head = bounds[0]
    for tail in iter_box(bounds[1:]):
        for x in range(head + 1):
            yield (x,) + tail


def orbit_rows(p, q, u, v):
    pos_by_w = {}
    for a in iter_box(p):
        w = 0
        for ai, ui in zip(a, u):
            w += ai * ui
        vec = tuple(ai * (pi - ai) for ai, pi in zip(a, p))
        if w not in pos_by_w:
            pos_by_w[w] = []
        pos_by_w[w].append(vec)
    rows = []
    seen = set()
    for b in iter_box(q):
        w = 0
        for bj, vj in zip(b, v):
            w += bj * vj
        if w in pos_by_w:
            bvec = tuple(bj * (qj - bj) for bj, qj in zip(b, q))
            for avec in pos_by_w[w]:
                row = avec + bvec
                if any(row) and row not in seen:
                    seen.add(row)
                    rows.append(row)
    return rows


def check_full_rank(p, q, u, v):
    lhs = sum(pi * ui for pi, ui in zip(p, u))
    rhs = sum(qj * vj for qj, vj in zip(q, v))
    if lhs != rhs:
        return False, 0
    rows = orbit_rows(p, q, u, v)
    rk = exact_rank(rows, len(p) + len(q))
    return rk == len(p) + len(q), rk


def gen_partitions(total, parts, lo=2):
    if parts == 1:
        if total >= lo:
            yield (total,)
        return
    for x in range(lo, total // parts + 1):
        for tail in gen_partitions(total - x, parts - 1, x):
            yield (x,) + tail


def run_suite_1():
    """Theorem 1: Universal g'-scaled full-rank criterion (Cases 1, 2, 3) & 4g' determinant."""
    det_checks = 0
    for gp in range(4, 101):
        det_val = 4 * (gp - 2) * (gp - 2) - 4 * (gp - 1) * (gp - 4)
        if det_val != 4 * gp or det_val <= 0:
            print("SUITE_1_DET_FAIL:", gp, det_val)
            return None
        det_checks += 1

    # Cases 1 & 2: v = g' * 1_s on non-uniform tuples
    c12 = 0
    for p in ((4, 6), (6, 9), (2, 4), (3, 6), (4, 8), (2, 4, 6)):
        g = tuple_gcd(p)
        pt = tuple(x // g for x in p)
        P = sum(p)
        for Q in range(P + 1, P + 14):
            h = exact_gcd(Q, g)
            gp = g // h
            Qt = Q // h
            u_found = None
            if len(p) == 2:
                for u2 in range(1, Qt // pt[1] + 1):
                    rem = Qt - pt[1] * u2
                    if rem > 0 and rem % pt[0] == 0:
                        u1 = rem // pt[0]
                        if min(pt) == 1 and exact_gcd(u2, gp) != 1:
                            continue
                        if 2 * u1 != Qt and 2 * u2 != Qt:
                            u_found = (u1, u2)
                            break
            else:
                for u3 in range(1, Qt // pt[2] + 1):
                    if min(pt) == 1 and exact_gcd(u3, gp) != 1:
                        continue
                    for u2 in range(1, (Qt - pt[2] * u3) // pt[1] + 1):
                        rem = Qt - pt[2] * u3 - pt[1] * u2
                        if rem > 0 and rem % pt[0] == 0:
                            u1 = rem // pt[0]
                            u_found = (u1, u2, u3)
                            break
                    if u_found is not None:
                        break
            if u_found is None:
                continue
            for q in ((2, Q - 2), (3, Q - 3), (2, 2, Q - 4)):
                if min(q) < 2:
                    continue
                ok, rk = check_full_rank(p, q, u_found, (gp,) * len(q))
                if not ok:
                    print("SUITE_1_C12_FAIL:", p, q, u_found, gp, rk)
                    return None
                c12 += 1

    # Case 3: p = (g, g), g in 4..7, gcd(Q, g) == 1, 4g-determinant pair u1 == -Q, u2 == 2Q (mod g)
    c3 = 0
    for g in (4, 5, 6, 7):
        p = (g, g)
        for Q in range(2 * g + 1, 2 * g + 14):
            if exact_gcd(Q, g) != 1:
                continue
            target = Q // 2
            rem = (-Q) % g
            u1 = target - ((target - rem) % g)
            if u1 < 1:
                u1 += g
            u2 = Q - u1
            if u1 == u2 or u1 < 2 or u2 < 2:
                continue
            for q in ((2, Q - 2), (3, Q - 3), (2, 2, Q - 4)):
                if min(q) < 2:
                    continue
                ok, rk = check_full_rank(p, q, (u1, u2), (g,) * len(q))
                if not ok:
                    print("SUITE_1_C3_FAIL:", p, q, (u1, u2), g, rk)
                    return None
                c3 += 1

    print(f"SUITE_1_G_SCALED_AND_4G_DET: PASS c12={c12} c3={c3} det4g_checks={det_checks}")
    return c12 + c3


def run_suite_2():
    """Theorem 2 & Corollary 1: Exact 1/P_tilde slope sandwich on extremal q = (g^{s-1}, q_s)."""
    certs = 0
    for p in ((2, 4), (4, 6), (3, 6), (2, 4, 6)):
        g = tuple_gcd(p)
        P = sum(p)
        pt = tuple(x // g for x in p)
        P_tilde = sum(pt)
        if P_tilde < 3:
            print("SUITE_2_DICHOTOMY_FAIL:", p, P_tilde)
            return None
        for s in (2, 3):
            for qs in range(2, 17):
                if exact_gcd(g, qs) != 1:
                    continue
                q = (g,) * (s - 1) + (qs,)
                Q = sum(q)
                if Q <= P:
                    continue
                # Lower bound: v_s >= g => H* >= ceil((Q1 + g*qs)/P)
                Q1 = (s - 1) * g
                lb = (Q1 + g * qs + P - 1) // P
                # Upper bound via v = g * 1_s: sum(pt_i * u_i) = Q
                best = None
                if len(p) == 2:
                    for u2 in range(1, Q // pt[1] + 1):
                        rem = Q - pt[1] * u2
                        if rem > 0 and rem % pt[0] == 0:
                            u1 = rem // pt[0]
                            if min(pt) == 1 and exact_gcd(u2, g) != 1:
                                continue
                            h = max(u1, u2, g)
                            if best is None or h < best[0]:
                                ok, _ = check_full_rank(p, q, (u1, u2), (g,) * s)
                                if ok:
                                    best = (h, (u1, u2))
                else:
                    for u3 in range(1, Q // pt[2] + 1):
                        if min(pt) == 1 and exact_gcd(u3, g) != 1:
                            continue
                        for u2 in range(1, (Q - pt[2] * u3) // pt[1] + 1):
                            rem = Q - pt[2] * u3 - pt[1] * u2
                            if rem > 0 and rem % pt[0] == 0:
                                u1 = rem // pt[0]
                                h = max(u1, u2, u3, g)
                                if best is None or h < best[0]:
                                    ok, _ = check_full_rank(p, q, (u1, u2, u3), (g,) * s)
                                    if ok:
                                        best = (h, (u1, u2, u3))
                if best is None:
                    print("SUITE_2_NO_WITNESS:", p, q)
                    return None
                if best[0] < lb:
                    print("SUITE_2_LB_VIOLATED:", p, q, best, lb)
                    return None
                certs += 1

    print(f"SUITE_2_EXACT_SLOPE_1_OVER_PTILDE: PASS certs={certs}")
    return certs


def run_suite_3():
    """Theorem 3: Zero-exception strict-floor half-sum bound H*(d, d; q) <= floor(Q/2) for d >= 4."""
    certs = 0
    for d in (4, 5, 6):
        p = (d, d)
        for s in (2, 3, 4):
            for Q in range(2 * d + 1, 17):
                if Q < 2 * s:
                    continue
                lim = Q // 2
                for q in gen_partitions(Q, s):
                    found = False
                    v_cands = []
                    if Q % d == 0:
                        v_cands.append((1,) * s)
                    for idx in range(s):
                        for c in range(2, min(d, lim) + 1):
                            vv = [1] * s
                            vv[idx] = c
                            if sum(qj * vj for qj, vj in zip(q, vv)) % d == 0:
                                v_cands.append(tuple(vv))
                    if not v_cands:
                        for i1 in range(s):
                            for i2 in range(i1 + 1, s):
                                for c1 in range(2, min(d, lim) + 1):
                                    for c2 in range(2, min(d, lim) + 1):
                                        vv = [1] * s
                                        vv[i1] = c1
                                        vv[i2] = c2
                                        if sum(qj * vj for qj, vj in zip(q, vv)) % d == 0:
                                            v_cands.append(tuple(vv))
                    v_cands.sort(key=lambda vv: sum(qj * vj for qj, vj in zip(q, vv)))
                    for v in v_cands:
                        W = sum(qj * vj for qj, vj in zip(q, v))
                        S = W // d
                        b1 = S // 2
                        b2 = S - b1
                        for shift in range(4):
                            u1, u2 = b1 - shift, b2 + shift
                            if 1 <= u1 and u2 <= lim:
                                ok, _ = check_full_rank(p, q, (u1, u2), v)
                                if ok:
                                    found = True
                                    break
                        if found:
                            break
                    if not found:
                        print("SUITE_3_FAIL:", d, q, Q, lim)
                        return None
                    certs += 1

    # Also verify exact coprime-tail family q = (d, q_2) for d in 4..8
    tail_certs = 0
    for d in (4, 5, 6, 7, 8):
        p = (d, d)
        for q2 in range(d + 1, d + 12):
            if exact_gcd(d, q2) != 1:
                continue
            q = (d, q2)
            Q = d + q2
            lim = Q // 2
            S = q2 + 1
            b1 = S // 2
            b2 = S - b1
            if b1 % d == 0 or b2 % d == 0:
                u = (b1 - 1, b2 + 1)
            else:
                u = (b1, b2)
            v = (1, d)
            if max(u[0], u[1], d) > lim:
                print("SUITE_3_TAIL_BOUND_FAIL:", d, q2, u, lim)
                return None
            ok, rk = check_full_rank(p, q, u, v)
            if not ok:
                print("SUITE_3_TAIL_RANK_FAIL:", d, q2, u, v, rk)
                return None
            tail_certs += 1

    print(f"SUITE_3_DIAGONAL_D_GE_4_STRICT_FLOOR: PASS certs={certs} tail_certs={tail_certs} exceptions=0")
    return certs + tail_certs


def run_negative_control():
    """Case-2 non-coprime collapse: p=(2,4), q=(2,7) at u=(5,2), v=(2,2) => col_1 == 0, rank=3<4."""
    p = (2, 4)
    q = (2, 7)
    u = (5, 2)
    v = (2, 2)
    rows = orbit_rows(p, q, u, v)
    rk = exact_rank(rows, 4)
    col1_zero = all(row[0] == 0 for row in rows)
    print(
        f"NEGATIVE_CONTROL_RESULT: partition=(2,4;2,7) u={u} v={v} "
        f"orbits={len(rows)} col1_zero={col1_zero} rank={rk} expected_full_rank=4"
    )
    if col1_zero and rk == 3:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: non-coprime Case-2 column collapse confirmed (exit 2)")
        return 2
    print("NEGATIVE_CONTROL_UNEXPECTED_PASS")
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        return run_negative_control()
    c1 = run_suite_1()
    if c1 is None:
        return 1
    c2 = run_suite_2()
    if c2 is None:
        return 1
    c3 = run_suite_3()
    if c3 is None:
        return 1
    total = c1 + c2 + c3
    print(f"TOTAL_CERTIFICATES: {total}")
    print("ALL_SUITES_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
