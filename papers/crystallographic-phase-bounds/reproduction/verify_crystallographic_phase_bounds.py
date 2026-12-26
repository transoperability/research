# Exact Rational Verifier: Crystallographic Phase Boundaries, Slack-Width Collapse, and Discrete Sayre Energy
# Standard library only (Python 3.9+); zero float, zero assert, zero division operator, zero eval/exec.

import ast
from fractions import Fraction
from itertools import product
import sys


def fail(msg):
    sys.stderr.write("VERIFICATION FAILED: " + msg + "\n")
    sys.exit(1)


def check(cond, msg):
    if not cond:
        fail(msg)


def self_audit_ast():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    float_type_name = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            fail("assert statement is forbidden")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            fail("division operator is forbidden")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == float_type_name:
            fail("floating-point literal is forbidden")
        if isinstance(node, ast.Name) and node.id in (float_type_name, "eval", "exec"):
            fail("forbidden builtin name: " + node.id)


def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def c_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def c_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_conj(a):
    return (a[0], -a[1])


def c_abs2(a):
    return a[0] * a[0] + a[1] * a[1]


def c_scale(q, a):
    return (q * a[0], q * a[1])


def q5_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def q5_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def q5_mul(a, b):
    return (a[0] * b[0] + 5 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def q5_scale(q, a):
    return (q * a[0], q * a[1])


def q5_sign(a):
    x, y = a[0], a[1]
    if x == 0 and y == 0:
        return 0
    if y == 0:
        return 1 if x > 0 else -1
    if x == 0:
        return 1 if y > 0 else -1
    if x > 0 and y > 0:
        return 1
    if x < 0 and y < 0:
        return -1
    diff = x * x - 5 * y * y
    if x > 0:
        return 1 if diff > 0 else -1
    return 1 if diff < 0 else -1


def matvec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def det_small(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return M[0][0] * M[1][1] - M[0][1] * M[1][0]
    total = Fraction(0, 1)
    for col in range(n):
        sub = []
        for r in range(1, n):
            row = []
            for c in range(n):
                if c != col:
                    row.append(M[r][c])
            sub.append(row)
        sign = Fraction(1, 1) if (col % 2 == 0) else Fraction(-1, 1)
        total += sign * M[0][col] * det_small(sub)
    return total


def det_q5(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    if n == 2:
        return q5_sub(q5_mul(M[0][0], M[1][1]), q5_mul(M[0][1], M[1][0]))
    total = (Fraction(0, 1), Fraction(0, 1))
    for col in range(n):
        sub = []
        for r in range(1, n):
            row = []
            for c in range(n):
                if c != col:
                    row.append(M[r][c])
            sub.append(row)
        sign = Fraction(1, 1) if (col % 2 == 0) else Fraction(-1, 1)
        total = q5_add(total, q5_scale(sign, q5_mul(M[0][col], det_q5(sub))))
    return total


def four_atom_u(h):
    cos_6 = [Fraction(1, 1), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 1), Fraction(-1, 2), Fraction(1, 2)]
    cos_4 = [Fraction(1, 1), Fraction(0, 1), Fraction(-1, 1), Fraction(0, 1)]
    return Fraction(1, 2) * (cos_6[h % 6] + cos_4[h % 4])


def gate1_karle_hauptman_disc_equivalence():
    samples = [
        ((Fraction(3, 5), Fraction(0, 1)), (Fraction(0, 1), Fraction(4, 5)), (Fraction(0, 1), Fraction(-3, 5)), True),
        ((Fraction(1, 2), Fraction(1, 4)), (Fraction(-1, 3), Fraction(1, 2)), (Fraction(1, 4), Fraction(-1, 5)), True),
        ((Fraction(-1, 2), Fraction(0, 1)), (Fraction(-1, 2), Fraction(0, 1)), (Fraction(-1, 2), Fraction(0, 1)), True),
        ((Fraction(3, 4), Fraction(0, 1)), (Fraction(3, 4), Fraction(0, 1)), (Fraction(-3, 4), Fraction(0, 1)), False),
    ]
    for uh, uk, ul, expect_nonneg in samples:
        uh2 = c_abs2(uh)
        uk2 = c_abs2(uk)
        ul2 = c_abs2(ul)
        prod = c_mul(c_mul(uh, uk), ul)
        det_k3 = Fraction(1, 1) - uh2 - uk2 - ul2 + 2 * prod[0]
        uhk = c_conj(ul)
        diff = c_sub(uhk, c_mul(uh, uk))
        disc_lhs = (Fraction(1, 1) - uh2) * (Fraction(1, 1) - uk2) - c_abs2(diff)
        check(det_k3 == disc_lhs, "3x3 Karle-Hauptman disc identity failed")
        if expect_nonneg:
            check(det_k3 >= Fraction(0, 1), "Expected det(K3) >= 0 failed")
        else:
            check(det_k3 < Fraction(0, 1), "Expected det(K3) < 0 failed")


def gate2_cubic_factorization_and_threshold():
    u_vals = [Fraction(k, 12) for k in range(13)]
    for u in u_vals:
        det_minus = Fraction(1, 1) - 3 * u * u - 2 * u * u * u
        factored = (Fraction(1, 1) + u) ** 2 * (Fraction(1, 1) - 2 * u)
        check(det_minus == factored, "Cubic factorization failed")
        if u <= Fraction(1, 2):
            check(det_minus >= Fraction(0, 1), "Feasible regime u <= 1/2 failed")
        else:
            check(det_minus < Fraction(0, 1), "Forbidden regime u > 1/2 failed")


def gate3_boundary_det_zero_vs_positive_measure_realizability():
    # Case A: (1,1,-2) with (-1/2,-1/2,-1/2) realized at x in {1/3, 2/3}
    u1_a = Fraction(-1, 2)
    u2_a = Fraction(-1, 2)
    K3_a = [
        [Fraction(1, 1), u1_a, u2_a],
        [u1_a, Fraction(1, 1), u1_a],
        [u2_a, u1_a, Fraction(1, 1)],
    ]
    check(det_small(K3_a) == Fraction(0, 1), "Case A det(K3) != 0")
    check(matvec(K3_a, [Fraction(1, 1), Fraction(1, 1), Fraction(1, 1)]) == [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
          "Case A nullvector (1,1,1) failed")
    check(u2_a == 2 * u1_a * u1_a - Fraction(1, 1), "Case A 2-atom compatibility failed")
    re_za = Fraction(-1, 2)
    check(Fraction(1, 1) + re_za + (2 * re_za * re_za - Fraction(1, 1)) == Fraction(0, 1), "Case A zero set Re check failed")

    # Case B: (1,1,-2) with (+1/2,+1/2,-1/2) realized at x in {1/6, 5/6}
    u1_b = Fraction(1, 2)
    u2_b = Fraction(-1, 2)
    K3_b = [
        [Fraction(1, 1), u1_b, u2_b],
        [u1_b, Fraction(1, 1), u1_b],
        [u2_b, u1_b, Fraction(1, 1)],
    ]
    check(det_small(K3_b) == Fraction(0, 1), "Case B det(K3) != 0")
    check(matvec(K3_b, [Fraction(1, 1), Fraction(-1, 1), Fraction(-1, 1)]) == [Fraction(1, 1), Fraction(-1, 1), Fraction(-2, 1)],
          "Case B non-nullvector (1,-1,-1) product mismatch")
    check(matvec(K3_b, [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1)]) == [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
          "Case B nullvector (1,-1,1) failed")
    check(u2_b == 2 * u1_b * u1_b - Fraction(1, 1), "Case B 2-atom compatibility failed")
    re_zb = Fraction(1, 2)
    check(Fraction(1, 1) - re_zb + (2 * re_zb * re_zb - Fraction(1, 1)) == Fraction(0, 1), "Case B zero set Re check failed")

    # Case C: (1,2,-3) with (+1/2,+1/2,-1/2) has det(K3)=0 on (0,1,3), nullvector (1,-1,1),
    # forcing 1 - z + z^3 = 0 on |z|=1, which forces |z-1|=1 => Re(z)=1/2 => Re(z^3)=-1 != Re(z-1)=-1/2.
    u1_c = Fraction(1, 2)
    u2_c = Fraction(1, 2)
    u3_c = Fraction(-1, 2)
    K3_c = [
        [Fraction(1, 1), u1_c, u3_c],
        [u1_c, Fraction(1, 1), u2_c],
        [u3_c, u2_c, Fraction(1, 1)],
    ]
    check(det_small(K3_c) == Fraction(0, 1), "Case C det(K3) != 0")
    check(matvec(K3_c, [Fraction(1, 1), Fraction(-1, 1), Fraction(1, 1)]) == [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
          "Case C nullvector (1,-1,1) failed")
    re_zc = Fraction(1, 2)
    re_z3 = 4 * re_zc * re_zc * re_zc - 3 * re_zc
    check(re_z3 == Fraction(-1, 1) and re_z3 != re_zc - Fraction(1, 1), "Case C unit-circle obstruction failed")


def gate4_harker_kasper_and_benchmark_table():
    expected = [
        (0, Fraction(1, 1), Fraction(1, 1), Fraction(1, 1), Fraction(0, 1)),
        (1, Fraction(1, 4), Fraction(-3, 4), Fraction(-7, 8), Fraction(1, 8)),
        (2, Fraction(-3, 4), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)),
        (3, Fraction(-1, 2), Fraction(0, 1), Fraction(-1, 2), Fraction(1, 2)),
        (4, Fraction(1, 4), Fraction(1, 4), Fraction(-7, 8), Fraction(9, 8)),
        (6, Fraction(0, 1), Fraction(1, 1), Fraction(-1, 1), Fraction(2, 1)),
    ]
    for h, exp_uh, exp_u2h, exp_lb, exp_slack in expected:
        uh = four_atom_u(h)
        u2h = four_atom_u(2 * h)
        lb = 2 * uh * uh - Fraction(1, 1)
        slack = Fraction(1, 1) + u2h - 2 * uh * uh
        check(uh == exp_uh and u2h == exp_u2h, "Benchmark U_h mismatch")
        check(lb == exp_lb and slack == exp_slack, "Benchmark LB/slack mismatch")
        check(slack >= Fraction(0, 1), "Negative slack")


def gate5_slack_width_collapse():
    for h in range(7):
        for k in range(7):
            uh = four_atom_u(h)
            uk = four_atom_u(k)
            u2h = four_atom_u(2 * h)
            u2k = four_atom_u(2 * k)
            s_val = four_atom_u(h + k) + four_atom_u(abs(h - k))
            lower = (uh + uk) ** 2 - Fraction(1, 1) - Fraction(1, 2) * (u2h + u2k)
            upper = Fraction(1, 1) + Fraction(1, 2) * (u2h + u2k) - (uh - uk) ** 2
            check(lower <= s_val <= upper, "Sum-diff sandwich violated")
            slack_h = Fraction(1, 1) + u2h - 2 * uh * uh
            slack_k = Fraction(1, 1) + u2k - 2 * uk * uk
            check(upper - lower == slack_h + slack_k, "Slack-width identity failed")

    # Zero-slack collapse at u_h = u_k = -1/2, u_2h = u_2k = -1/2
    ua = Fraction(-1, 2)
    ub = Fraction(-1, 2)
    u2a = 2 * ua * ua - Fraction(1, 1)
    u2b = 2 * ub * ub - Fraction(1, 1)
    low_t = (ua + ub) ** 2 - Fraction(1, 1) - Fraction(1, 2) * (u2a + u2b)
    up_t = Fraction(1, 1) + Fraction(1, 2) * (u2a + u2b) - (ua - ub) ** 2
    check(low_t == up_t and low_t == 2 * ua * ub, "Zero-slack collapse failed")


def root4(exp):
    table = [
        (Fraction(1, 1), Fraction(0, 1)),
        (Fraction(0, 1), Fraction(1, 1)),
        (Fraction(-1, 1), Fraction(0, 1)),
        (Fraction(0, 1), Fraction(-1, 1)),
    ]
    return table[exp % 4]


def gate6_discrete_sayre_and_triplet_energy():
    M = 4
    G = M * M
    atoms = [(0, 0), (1, 0), (0, 1), (2, 1), (3, 2)]
    N = len(atoms)
    U = {}
    for hx in range(M):
        for hy in range(M):
            acc = (Fraction(0, 1), Fraction(0, 1))
            for ax, ay in atoms:
                acc = c_add(acc, root4(hx * ax + hy * ay))
            U[(hx, hy)] = c_scale(Fraction(1, N), acc)
    parseval = sum(c_abs2(val) for val in U.values())
    check(parseval == Fraction(G, N), "Parseval-Wilson sum rule failed")
    for hx in range(M):
        for hy in range(M):
            conv = (Fraction(0, 1), Fraction(0, 1))
            for kx in range(M):
                for ky in range(M):
                    conv = c_add(conv, c_mul(U[(kx, ky)], U[((hx - kx) % M, (hy - ky) % M)]))
            check(c_scale(Fraction(N, G), conv) == U[(hx, hy)], "Discrete Sayre equation failed")
    triplet_sum = Fraction(0, 1)
    for hx in range(M):
        for hy in range(M):
            u_h_conj = c_conj(U[(hx, hy)])
            for kx in range(M):
                for ky in range(M):
                    term = c_mul(u_h_conj, c_mul(U[(kx, ky)], U[((hx - kx) % M, (hy - ky) % M)]))
                    triplet_sum += term[0]
    check(triplet_sum == Fraction(G, N) ** 2, "Positive triplet-sum energy identity failed")


def gate7_exact_four_moment_sign_rays():
    one = (Fraction(1, 1), Fraction(0, 1))
    zero = (Fraction(0, 1), Fraction(0, 1))
    u_one = (Fraction(1, 1), Fraction(0, 1))
    u_third = (Fraction(1, 3), Fraction(0, 1))
    u_inv_sqrt5 = (Fraction(0, 1), Fraction(1, 5))

    x_1 = (Fraction(1, 1), Fraction(0, 1))
    x_m1 = (Fraction(-1, 1), Fraction(0, 1))
    x_0 = (Fraction(0, 1), Fraction(0, 1))
    x_p_hi = (Fraction(1, 4), Fraction(1, 4))
    x_m_hi = (Fraction(-1, 4), Fraction(-1, 4))
    x_p_lo = (Fraction(-1, 4), Fraction(1, 4))
    x_m_lo = (Fraction(1, 4), Fraction(-1, 4))

    specs = [
        ((1, 1, 1), u_one, [(x_1, Fraction(1, 1))]),
        ((-1, 1, -1), u_one, [(x_m1, Fraction(1, 1))]),
        ((-1, -1, -1), u_third, [(x_m1, Fraction(1, 3)), (x_0, Fraction(2, 3))]),
        ((1, -1, 1), u_third, [(x_1, Fraction(1, 3)), (x_0, Fraction(2, 3))]),
        ((1, 1, -1), u_inv_sqrt5, [(x_m1, Fraction(1, 5)), (x_p_hi, Fraction(4, 5))]),
        ((-1, 1, 1), u_inv_sqrt5, [(x_1, Fraction(1, 5)), (x_m_hi, Fraction(4, 5))]),
        ((1, -1, -1), u_inv_sqrt5, [(x_1, Fraction(1, 5)), (x_p_lo, Fraction(4, 5))]),
        ((-1, -1, 1), u_inv_sqrt5, [(x_m1, Fraction(1, 5)), (x_m_lo, Fraction(4, 5))]),
    ]
    check(len(specs) == 8, "Expected all 8 sign triples")

    for (s1, s2, s3), u_max, atoms in specs:
        # 1. Build 4x4 Toeplitz moment matrix K4 at u = u_max and verify det(K4) == 0 and block PSD
        u1 = q5_scale(Fraction(s1, 1), u_max)
        u2 = q5_scale(Fraction(s2, 1), u_max)
        u3 = q5_scale(Fraction(s3, 1), u_max)
        K4 = [
            [one, u1, u2, u3],
            [u1, one, u1, u2],
            [u2, u1, one, u1],
            [u3, u2, u1, one],
        ]
        check(det_q5(K4) == zero, "K4 not singular at u_max")
        Bp = [
            [q5_add(one, u3), q5_add(u1, u2)],
            [q5_add(u1, u2), q5_add(one, u1)],
        ]
        Bm = [
            [q5_sub(one, u3), q5_sub(u1, u2)],
            [q5_sub(u1, u2), q5_sub(one, u1)],
        ]
        check(q5_mul(det_q5(Bp), det_q5(Bm)) == zero, "Block determinant product != 0 at u_max")
        check(q5_sign(det_q5(Bp)) >= 0 and q5_sign(det_q5(Bm)) >= 0, "Block determinant < 0 at u_max")
        check(q5_sign(Bp[0][0]) >= 0 and q5_sign(Bp[1][1]) >= 0, "Bp diagonal < 0")
        check(q5_sign(Bm[0][0]) >= 0 and q5_sign(Bm[1][1]) >= 0, "Bm diagonal < 0")

        # 2. Negative control: u_over > u_max must violate PSD (det < 0 or diagonal < 0)
        u_over = (Fraction(1, 2), Fraction(0, 1)) if u_max == u_inv_sqrt5 else (
            (Fraction(1, 2), Fraction(0, 1)) if u_max == u_third else (Fraction(5, 4), Fraction(0, 1))
        )
        v1 = q5_scale(Fraction(s1, 1), u_over)
        v2 = q5_scale(Fraction(s2, 1), u_over)
        v3 = q5_scale(Fraction(s3, 1), u_over)
        K4_over = [
            [one, v1, v2, v3],
            [v1, one, v1, v2],
            [v2, v1, one, v1],
            [v3, v2, v1, one],
        ]
        if u_max == u_one:
            check(q5_sign(q5_sub(one, u_over)) < 0, "Expected u > 1 to violate K4 PSD")
        else:
            check(q5_sign(det_q5(K4_over)) < 0, "Expected det(K4) < 0 above u_max")

        # 3. Sufficiency: explicit atomic cosine measure achieves (s1, s2, s3) * u_max
        w_sum = sum(w for _, w in atoms)
        check(w_sum == Fraction(1, 1), "Atomic weights do not sum to 1")
        e1 = zero
        e2 = zero
        e3 = zero
        for x, w in atoms:
            check(w > Fraction(0, 1), "Non-positive atomic weight")
            check(q5_sign(q5_sub(one, x)) >= 0 and q5_sign(q5_add(one, x)) >= 0, "Node |x| > 1")
            x2 = q5_mul(x, x)
            x3 = q5_mul(x2, x)
            t1 = x
            t2 = q5_sub(q5_scale(Fraction(2, 1), x2), one)
            t3 = q5_sub(q5_scale(Fraction(4, 1), x3), q5_scale(Fraction(3, 1), x))
            e1 = q5_add(e1, q5_scale(w, t1))
            e2 = q5_add(e2, q5_scale(w, t2))
            e3 = q5_add(e3, q5_scale(w, t3))
        check(e1 == u1 and e2 == u2 and e3 == u3, "Atomic measure failed to achieve sign ray u_max")


def gate8_covariance_slack_product():
    # 1. Benchmark 4-atom model across all h, k in 0..6
    for h in range(7):
        for k in range(7):
            uh = four_atom_u(h)
            uk = four_atom_u(k)
            sh = Fraction(1, 1) + four_atom_u(2 * h) - 2 * uh * uh
            sk = Fraction(1, 1) + four_atom_u(2 * k) - 2 * uk * uk
            err = four_atom_u(h + k) + four_atom_u(abs(h - k)) - 2 * uh * uk
            check(sh >= Fraction(0, 1) and sk >= Fraction(0, 1), "Negative slack in benchmark")
            check(err * err <= sh * sk, "Covariance slack product violated in benchmark")
            if sh == Fraction(0, 1) or sk == Fraction(0, 1):
                check(err == Fraction(0, 1), "Single zero slack did not pin S = 2 U_h U_k")

    # 2. Exhaustive finite family: 4^4 - 1 = 255 nonzero integer weights in 0..3 on 6th roots of unity
    c = [Fraction(1, 1), Fraction(1, 2), Fraction(-1, 2), Fraction(-1, 1), Fraction(-1, 2), Fraction(1, 2)]
    pairs_checked = 0
    distinct_slack_pairs = 0
    single_zero_slack_pairs = 0
    for w in product(range(4), repeat=4):
        w_tot = sum(w)
        if w_tot == 0:
            continue
        u_vals = {}
        for idx in range(1, 13):
            u_vals[idx] = sum(Fraction(a, w_tot) * c[(j * idx) % 6] for j, a in enumerate(w))
        u_vals[0] = Fraction(1, 1)
        for h in range(1, 7):
            uh = u_vals[h]
            sh = Fraction(1, 1) + u_vals[2 * h] - 2 * uh * uh
            check(sh >= Fraction(0, 1), "Negative slack in exhaustive family")
            for k in range(1, 7):
                uk = u_vals[k]
                sk = Fraction(1, 1) + u_vals[2 * k] - 2 * uk * uk
                err = u_vals[h + k] + u_vals[abs(h - k)] - 2 * uh * uk
                check(err * err <= sh * sk, "Covariance slack product violated")
                check(4 * sh * sk <= (sh + sk) * (sh + sk), "AM-GM slack comparison failed")
                pairs_checked += 1
                if sh != sk:
                    check(4 * sh * sk < (sh + sk) * (sh + sk), "Strict AM-GM failed for distinct slacks")
                    distinct_slack_pairs += 1
                if (sh == Fraction(0, 1)) != (sk == Fraction(0, 1)):
                    check(err == Fraction(0, 1), "Single zero slack failed to pin S = 2 U_h U_k")
                    single_zero_slack_pairs += 1
    check(pairs_checked == 9180, "Unexpected pair count")
    check(distinct_slack_pairs == 5790, "Unexpected distinct slack pair count")
    check(single_zero_slack_pairs == 2682, "Unexpected single zero slack pair count")


def main():
    self_audit_ast()
    gate1_karle_hauptman_disc_equivalence()
    gate2_cubic_factorization_and_threshold()
    gate3_boundary_det_zero_vs_positive_measure_realizability()
    gate4_harker_kasper_and_benchmark_table()
    gate5_slack_width_collapse()
    gate6_discrete_sayre_and_triplet_energy()
    gate7_exact_four_moment_sign_rays()
    gate8_covariance_slack_product()
    sys.stdout.write("ALL 8 GATES PASSED: CRYSTALLOGRAPHIC PHASE BOUNDARIES VERIFIED\n")


if __name__ == "__main__":
    main()
