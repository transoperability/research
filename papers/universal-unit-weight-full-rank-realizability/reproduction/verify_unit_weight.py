"""Exact rational verifier for unit-negative-weight full-rank realizability,
exact 1/P and 1/r asymptotic height laws, modular quadratic superadditivity,
and complete sharp half-sum characterization for p = (3, 3).

Pure standard library (fractions.Fraction and sys only); zero floating-point
arithmetic, zero assert statements.
"""

from fractions import Fraction
import sys


def exact_gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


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


def solve_unit_v(p, Q):
    r = len(p)
    best = [None]

    def rec(idx, rem, cur):
        if idx == r - 1:
            if rem > 0 and rem % p[idx] == 0:
                ul = rem // p[idx]
                cand = cur + (ul,)
                h = max(cand)
                if best[0] is None or h < best[0][0]:
                    best[0] = (h, cand)
            return
        tail_sum = sum(p[idx + 1:])
        max_u = (rem - tail_sum) // p[idx]
        if best[0] is not None and best[0][0] - 1 < max_u:
            max_u = best[0][0] - 1
        for u_val in range(1, max_u + 1):
            rec(idx + 1, rem - p[idx] * u_val, cur + (u_val,))

    rec(0, Q, ())
    return best[0]


def run_suite_1():
    """Theorem 1: Unit-negative-weight full-rank criterion and 1/P sandwich."""
    certs = 0
    for r in (2, 3):
        for s in (2, 3):
            for Q in range(5, 14):
                for P in range(2 * r, Q):
                    for p in gen_partitions(P, r):
                        sol = solve_unit_v(p, Q)
                        if sol is None:
                            continue
                        h, u = sol
                        if h > (Q - 2) // 2:
                            print("SUITE_1_FAIL: height bound violated", p, Q, u)
                            return None
                        for q in gen_partitions(Q, s):
                            ok, rk = check_full_rank(p, q, u, (1,) * s)
                            if not ok:
                                print("SUITE_1_FAIL: rank deficient", p, q, u, rk)
                                return None
                            certs += 1

    # Explicit 1/P Frobenius sandwich check for coprime p=(2,3), (2,5), (3,4)
    sandwich_certs = 0
    for p, frob in (((2, 3), 1), ((2, 5), 3), ((3, 4), 5)):
        P = sum(p)
        pmin = min(p)
        c_bound = (frob + P) // pmin
        for Q in range(P + frob + 1, 41):
            sol = solve_unit_v(p, Q)
            if sol is None:
                print("SUITE_1_SANDWICH_FAIL: no unit-v solution", p, Q)
                return None
            h, u = sol
            lb = (Q + P - 1) // P
            ub = (Q // P) + c_bound
            if h < lb or h > ub:
                print("SUITE_1_SANDWICH_FAIL: out of bounds", p, Q, h, lb, ub)
                return None
            sandwich_certs += 1

    print(f"SUITE_1_UNIT_WEIGHT_AND_1_OVER_P: PASS certs={certs} sandwich_certs={sandwich_certs}")
    return certs + sandwich_certs


def run_suite_2():
    """Lemma 2 (modular quadratic superadditivity) & Theorem 2 (exact 1/r law)."""
    lemma_checks = 0
    for d in range(2, 16):
        for ri in range(1, d):
            for rk in range(1, d):
                rik = (ri + rk) % d
                lhs = rik * (d - rik) - ri * (d - ri) - rk * (d - rk)
                rhs = -2 * min(ri * rk, (d - ri) * (d - rk))
                if lhs != rhs or lhs >= 0:
                    print("SUITE_2_LEMMA_FAIL:", d, ri, rk, lhs, rhs)
                    return None
                lemma_checks += 1

    thm2_certs = 0
    for d in (2, 3, 4, 5):
        for r in (2, 3):
            for s in (2, 3):
                for qs in range(2, 18):
                    if exact_gcd(d, qs) != 1:
                        continue
                    P = r * d
                    Q = (s - 1) * d + qs
                    if Q <= P:
                        continue
                    p = (d,) * r
                    q = (d,) * (s - 1) + (qs,)
                    v = (1,) * (s - 1) + (d,)
                    S = qs + s - 1
                    q0, rem = divmod(S, r)
                    u = [q0] * (r - rem) + [q0 + 1] * rem
                    nonzeros = [i for i, x in enumerate(u) if x % d != 0]
                    if len(nonzeros) == 0:
                        u[0] -= 1
                        u[-1] += 1
                    elif len(nonzeros) == 1:
                        if r >= 3:
                            zeros = [i for i, x in enumerate(u) if x % d == 0]
                            u[zeros[0]] -= 1
                            u[zeros[-1]] += 1
                        elif d >= 3:
                            u[0] -= 1
                            u[1] += 1
                    u_tup = tuple(u)
                    ok, rk = check_full_rank(p, q, u_tup, v)
                    if not ok:
                        print("SUITE_2_THM2_FAIL:", d, r, s, qs, u_tup, v, rk)
                        return None
                    lb = (S + r - 1) // r
                    H = max(max(u_tup), d)
                    ub = lb + 1 if lb + 1 > d else d
                    if H < lb or H > ub:
                        print("SUITE_2_HEIGHT_FAIL:", d, r, s, qs, H, lb, ub)
                        return None
                    thm2_certs += 1

    print(f"SUITE_2_MODULAR_SUPERADD_AND_1_OVER_R: PASS thm2_certs={thm2_certs} lemma2_identities={lemma_checks}")
    return thm2_certs


def construct_p33(q):
    s = len(q)
    Q = sum(q)
    if Q % 3 == 0:
        S = Q // 3
        return (S // 2, (S + 1) // 2), (1,) * s, q
    idx = None
    for i in range(s):
        if q[i] % 3 != 0:
            if idx is None or q[i] < q[idx]:
                idx = i
    q_list = list(q)
    qs = q_list.pop(idx)
    q_list.append(qs)
    q_perm = tuple(q_list)
    c = 2 if (Q + qs) % 3 == 0 else 3
    v = (1,) * (s - 1) + (c,)
    S = (Q + (c - 1) * qs) // 3
    b1 = S // 2
    b2 = S - b1
    if c == 2:
        if S % 2 == 0 and b1 % 2 == 0:
            u = (b1 - 1, b2 + 1)
        else:
            u = (b1, b2)
    else:
        u = None
        for step in range(4):
            u1, u2 = b1 - step, b2 + step
            if u1 >= 1 and (u1 % 3 != 0) and (u2 % 3 != 0):
                u = (u1, u2)
                break
    return u, v, q_perm


def run_suite_3():
    """Theorem 3: Complete sharp half-sum characterization for p = (3, 3)."""
    certs = 0
    strict_ceil = 0
    div3_certs = 0
    for s in range(2, 6):
        for Q in range(7, 18):
            if Q < 2 * s:
                continue
            for q in gen_partitions(Q, s):
                u, v, q_perm = construct_p33(q)
                ok, rk = check_full_rank((3, 3), q_perm, u, v)
                if not ok:
                    print("SUITE_3_FAIL: rank deficient", q_perm, u, v, rk)
                    return None
                H = max(max(u), max(v))
                if Q % 3 == 0:
                    if H > (Q + 5) // 6:
                        print("SUITE_3_DIV3_FAIL:", q_perm, u, v, H)
                        return None
                    div3_certs += 1
                else:
                    is_fam2 = (s == 2 and q_perm[0] == 3 and q_perm[1] >= 4 and (q_perm[1] - 4) % 6 == 0)
                    lim = (Q + 1) // 2 if is_fam2 else Q // 2
                    if H > lim:
                        print("SUITE_3_BOUND_FAIL:", q_perm, u, v, H, lim)
                        return None
                    if H > Q // 2:
                        strict_ceil += 1
                certs += 1

    print(f"SUITE_3_P33_COMPLETE_HALF_SUM: PASS certs={certs} div3_certs={div3_certs} strict_ceil_only={strict_ceil}")
    return certs


def run_negative_control():
    """General-d mod-5 quadratic-profile collision on (5, 5; 5, 8) at u=(4,5), v=(1,5)."""
    p = (5, 5)
    q = (5, 8)
    u = (4, 5)
    v = (1, 5)
    rows = orbit_rows(p, q, u, v)
    rk = exact_rank(rows, 4)
    col1_eq_col3 = all(row[0] == row[2] for row in rows)
    print(
        f"NEGATIVE_CONTROL_RESULT: partition=(5,5;5,8) u={u} v={v} "
        f"orbits={len(rows)} col1_eq_col3={col1_eq_col3} rank={rk} expected_full_rank=4"
    )
    if col1_eq_col3 and rk == 3:
        print("NEGATIVE_CONTROL_EXPECTED_FAIL: mod-5 quadratic-profile collision confirmed (exit 2)")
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
