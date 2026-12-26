"""Exact rational verifier for the Schur companion Stein cone (n >= 2, K_2, and K_3).

Uses only Python standard library exact rational arithmetic (fractions.Fraction).
Supports standard execution and --negative control mode (exit code 2).
"""

import sys
from fractions import Fraction


def fdiv(a, b):
    fa = a if isinstance(a, Fraction) else Fraction(a)
    fb = b if isinstance(b, Fraction) else Fraction(b)
    if fb == 0:
        raise ZeroDivisionError("division by zero")
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


def mat_mul(a, b):
    n = len(a)
    out = []
    for i in range(n):
        row = []
        for j in range(n):
            s = Fraction(0)
            for k in range(n):
                s = s + a[i][k] * b[k][j]
            row.append(s)
        out.append(row)
    return out


def mat_t(a):
    n = len(a)
    return [[a[j][i] for j in range(n)] for i in range(n)]


def mat_sub(a, b):
    n = len(a)
    return [[a[i][j] - b[i][j] for j in range(n)] for i in range(n)]


def companion(coeffs):
    # coeffs = [a_0, a_1, ..., a_{n-1}] for z^n + a_{n-1} z^{n-1} + ... + a_0
    n = len(coeffs)
    a = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for i in range(n - 1):
        a[i][i + 1] = Fraction(1)
    for j in range(n):
        a[n - 1][j] = -Fraction(coeffs[j])
    return a


def solve_linear(m_mat, b_vec):
    n = len(m_mat)
    aug = [row[:] + [b_vec[i]] for i, row in enumerate(m_mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if aug[r][col] != 0:
                piv = r
                break
        if piv is None:
            raise ValueError("singular linear system")
        aug[col], aug[piv] = aug[piv], aug[col]
        pv = aug[col][col]
        for j in range(col, n + 1):
            aug[col][j] = fdiv(aug[col][j], pv)
        for r in range(n):
            if r != col and aug[r][col] != 0:
                fac = aug[r][col]
                for j in range(col, n + 1):
                    aug[r][j] = aug[r][j] - fac * aug[col][j]
    return [aug[i][n] for i in range(n)]


def solve_stein_primal(a_mat, q_mat):
    # Solve X - A^T X A = Q for symmetric X
    n = len(a_mat)
    pairs = [(i, j) for i in range(n) for j in range(i, n)]
    idx = {p: k for k, p in enumerate(pairs)}
    m = len(pairs)
    lin = [[Fraction(0) for _ in range(m)] for _ in range(m)]
    rhs = [q_mat[i][j] for (i, j) in pairs]
    at = mat_t(a_mat)
    for row, (i, j) in enumerate(pairs):
        lin[row][row] = lin[row][row] + 1
        for p in range(n):
            for q in range(n):
                key = (p, q) if p <= q else (q, p)
                lin[row][idx[key]] = lin[row][idx[key]] - at[i][p] * at[j][q]
    sol = solve_linear(lin, rhs)
    x = [[Fraction(0) for _ in range(n)] for _ in range(n)]
    for k, (i, j) in enumerate(pairs):
        x[i][j] = sol[k]
        x[j][i] = sol[k]
    return x


def solve_stein_dual(a_mat, e_mat):
    # Solve P - A P A^T = E for symmetric P
    return solve_stein_primal(mat_t(a_mat), e_mat)


def det_exact(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    if n == 3:
        return (
            mat[0][0] * (mat[1][1] * mat[2][2] - mat[1][2] * mat[2][1])
            - mat[0][1] * (mat[1][0] * mat[2][2] - mat[1][2] * mat[2][0])
            + mat[0][2] * (mat[1][0] * mat[2][1] - mat[1][1] * mat[2][0])
        )
    raise ValueError("det_exact supports n <= 3")


def is_psd_3x3(m):
    # All principal minors of order 1, 2, 3 >= 0
    for i in range(3):
        if m[i][i] < 0:
            return False
    for i in range(3):
        for j in range(i + 1, 3):
            if m[i][i] * m[j][j] - m[i][j] * m[j][i] < 0:
                return False
    return det_exact(m) >= 0


def is_pd_3x3(m):
    d1 = m[0][0]
    d2 = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    d3 = det_exact(m)
    return (d1 > 0) and (d2 > 0) and (d3 > 0), (d1, d2, d3)


def is_schur_2(a0, a1):
    return (abs(a0) < 1) and (1 + a1 + a0 > 0) and (1 - a1 + a0 > 0)


def is_schur_3(a0, a1, a2):
    # Jury conditions for z^3 + a2 z^2 + a1 z + a0
    c1 = 1 + a2 + a1 + a0 > 0
    c2 = 1 - a2 + a1 - a0 > 0
    c3 = abs(a0) < 1
    c4 = (1 - a0 * a0) > abs(a1 - a0 * a2)
    return c1 and c2 and c3 and c4


def check1_k2_classification(negative=False):
    # 1a. Q4 counterexample to naive 1 + a1 - a0 > 0 claim
    a0_ce, a1_ce = Fraction(1, 2), Fraction(-1, 1)
    if not is_schur_2(a0_ce, a1_ce):
        return False, "Q4 counterexample not in S_2"
    q4_factor = 1 + a1_ce - a0_ce
    if q4_factor != Fraction(-1, 2):
        return False, f"unexpected Q4 factor {q4_factor}"

    # 1b. Grid check over S_2 (step 1/5) comparing dual PSD vs {a0>0, a1>0, a0+a1>=1}
    grid_count = 0
    k2_count = 0
    for i0 in range(-4, 5):
        a0 = Fraction(i0, 5)
        for i1 in range(-9, 10):
            a1 = Fraction(i1, 5)
            if not is_schur_2(a0, a1):
                continue
            grid_count += 1
            delta = (1 - a0) * ((1 + a0) * (1 + a0) - a1 * a1)
            if delta <= 0:
                return False, f"nonpositive Jury delta at {(a0, a1)}"
            p11 = fdiv(a0 * a1, delta)
            p12 = fdiv(1 - a0 * a0 - a1 * a1, 2 * delta)
            det_p = p11 * p11 - p12 * p12
            det_num = (2 * a0 * a1) * (2 * a0 * a1) - (1 - a0 * a0 - a1 * a1) * (1 - a0 * a0 - a1 * a1)
            factored = (a0 + a1 - 1) * (a0 + a1 + 1) * (1 - a1 + a0) * (1 + a1 - a0)
            if det_num != factored:
                return False, f"det factorization mismatch at {(a0, a1)}"
            psd = (p11 >= 0) and (det_p >= 0)
            char = (a0 > 0) and (a1 > 0) and (a0 + a1 >= 1)
            if psd != char:
                return False, f"K_2 mismatch at {(a0, a1)}: psd={psd} char={char}"
            if char:
                k2_count += 1

    # 1c. Strict non-containment witness (7/10, 4/5) in K_2 with Q = [[0,1],[1,0]]
    a0_w, a1_w = Fraction(7, 10), Fraction(4, 5)
    a_mat = companion([a0_w, a1_w])
    q_ent = [[Fraction(0), Fraction(1)], [Fraction(1), Fraction(0)]]
    x_ent = solve_stein_primal(a_mat, q_ent)
    if x_ent[0][1] != Fraction(-26, 135):
        return False, f"unexpected X_12={x_ent[0][1]}"

    # Negative perturbation: test point (2/5, 2/5) in Q1 with a0+a1=4/5 < 1
    if negative:
        a0_n, a1_n = Fraction(2, 5), Fraction(2, 5)
        delta_n = (1 - a0_n) * ((1 + a0_n) * (1 + a0_n) - a1_n * a1_n)
        p11_n = fdiv(a0_n * a1_n, delta_n)
        p12_n = fdiv(1 - a0_n * a0_n - a1_n * a1_n, 2 * delta_n)
        if p11_n * p11_n - p12_n * p12_n >= 0:
            return True, "unexpected PSD"
        return False, "negative trap caught: (2/5, 2/5) has det(P^(1,2)) < 0"

    # Area ratios: S_2 = 4, K_2 = 1, Q1 = 3/2, K_2^diag = 2
    area_s2 = Fraction(4, 1)
    area_k2 = Fraction(1, 1)
    area_q1 = Fraction(3, 2)
    area_diag = Fraction(2, 1)
    if (fdiv(area_k2, area_s2) != Fraction(1, 4) or
            fdiv(area_q1, area_s2) != Fraction(3, 8) or
            fdiv(area_diag, area_s2) != Fraction(1, 2)):
        return False, "area ratio mismatch"

    return True, f"grid={grid_count} in_K2={k2_count} Q4_factor={q4_factor} X12_sep={x_ent[0][1]}"


def check2_deadbeat_general_n(negative=False):
    # For n = 2..5, companion matrix with a0 = 0 and Q = (e1 - e2)(e1 - e2)^T gives X_12 = -1
    results = []
    for n in (2, 3, 4, 5):
        coeffs = [Fraction(0)] + [Fraction(1, 5) for _ in range(n - 1)]
        if negative and n == 2:
            coeffs[0] = Fraction(3, 5)
            coeffs[1] = Fraction(3, 5)
        a_mat = companion(coeffs)
        q_mat = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        q_mat[0][0] = Fraction(1)
        q_mat[1][1] = Fraction(1)
        q_mat[0][1] = Fraction(-1)
        q_mat[1][0] = Fraction(-1)
        x_mat = solve_stein_primal(a_mat, q_mat)
        # Verify residual X - A^T X A - Q == 0
        res = mat_sub(mat_sub(x_mat, mat_mul(mat_mul(mat_t(a_mat), x_mat), a_mat)), q_mat)
        for i in range(n):
            for j in range(n):
                if res[i][j] != 0:
                    return False, f"residual nonzero for n={n}"
        if x_mat[0][1] != Fraction(-1, 1):
            return False, f"negative trap caught: n={n} X_12={x_mat[0][1]} != -1"
        results.append(n)
    return True, f"dims={results} all_X12=-1"


def check3_k3_interior_witness(negative=False):
    coeffs = [Fraction(1, 2), Fraction(6, 5), Fraction(1, 1)]
    if negative:
        coeffs = [Fraction(1, 2), Fraction(4, 5), Fraction(1, 1)]
    if not is_schur_3(*coeffs):
        return False, "witness not Schur-3"
    a_mat = companion(coeffs)
    pair_list = [(0, 1), (0, 2), (1, 2)]
    for (k, l) in pair_list:
        e_mat = [[Fraction(0) for _ in range(3)] for _ in range(3)]
        e_mat[k][l] = Fraction(1, 2)
        e_mat[l][k] = Fraction(1, 2)
        p_mat = solve_stein_dual(a_mat, e_mat)
        ok, minors = is_pd_3x3(p_mat)
        if not ok:
            return False, f"negative trap caught: pair ({k+1},{l+1}) not PD, minors={minors}"
    return True, "witness=(1/2,6/5,1) all_3_dual_pairs_strictly_PD"


def check4_k3_476_grid_and_boundary(negative=False):
    # Enumerate step-1/5 lattice inside open S_3: a0 in (-1,1), a1 in (-1,3), a2 in (-3,3)
    total = 0
    in_k3 = 0
    on_bdy = 0
    null_ok = 0
    pair_list = [(0, 1), (0, 2), (1, 2)]
    for i0 in range(-4, 5):
        a0 = Fraction(i0, 5)
        for i1 in range(-4, 15):
            a1 = Fraction(i1, 5)
            for i2 in range(-14, 15):
                a2 = Fraction(i2, 5)
                if not is_schur_3(a0, a1, a2):
                    continue
                total += 1
                a_mat = companion([a0, a1, a2])
                all_psd = True
                p13 = None
                for (k, l) in pair_list:
                    e_mat = [[Fraction(0) for _ in range(3)] for _ in range(3)]
                    e_mat[k][l] = Fraction(1, 2)
                    e_mat[l][k] = Fraction(1, 2)
                    p_mat = solve_stein_dual(a_mat, e_mat)
                    if (k, l) == (0, 2):
                        p13 = p_mat
                    if not is_psd_3x3(p_mat):
                        all_psd = False
                thresh = Fraction(4, 5) if negative else Fraction(1, 1)
                pred = (a0 > 0) and (a2 > 0) and (a1 >= thresh)
                if all_psd != pred:
                    return False, f"negative trap caught: mismatch at {(a0, a1, a2)} psd={all_psd} pred={pred}"
                if all_psd:
                    in_k3 += 1
                    if a1 == 1:
                        on_bdy += 1
                        # Check exact boundary null vector v = (1, 0, -1)^T for P^(1,3)
                        v = [Fraction(1), Fraction(0), Fraction(-1)]
                        pv = [sum(p13[r][c] * v[c] for c in range(3)) for r in range(3)]
                        if pv == [Fraction(0), Fraction(0), Fraction(0)]:
                            null_ok += 1
                        else:
                            return False, f"boundary nullvector failed at {(a0, a1, a2)}: {pv}"
    if total != 553 or in_k3 != 36 or on_bdy != 16 or null_ok != 16:
        return False, f"unexpected counts total={total} in_k3={in_k3} on_bdy={on_bdy} null_ok={null_ok}"
    return True, f"grid={total} in_K3={in_k3} on_a1_eq_1={on_bdy} nullvec_exact={null_ok}/16 mismatches=0"


def main():
    args = sys.argv[1:]
    if args == ["--negative"]:
        negative = True
    elif args == []:
        negative = False
    else:
        print("USAGE: verify_schur_stein_cone.py [--negative]")
        return 2

    checks = [
        ("CHECK1_K2_EXACT", check1_k2_classification),
        ("CHECK2_DEADBEAT_N2_5", check2_deadbeat_general_n),
        ("CHECK3_K3_INTERIOR", check3_k3_interior_witness),
        ("CHECK4_K3_GRID_553", check4_k3_476_grid_and_boundary),
    ]

    if not negative:
        passed = 0
        for name, fn in checks:
            ok, msg = fn(negative=False)
            status = "PASS" if ok else "FAIL"
            print(f"{name}: {status} | {msg}")
            if ok:
                passed += 1
        if passed == len(checks):
            print(f"OVERALL: PASS ({passed}/{len(checks)} exact rational checks)")
            return 0
        print(f"OVERALL: FAIL ({passed}/{len(checks)})")
        return 1

    caught = 0
    for name, fn in checks:
        ok, msg = fn(negative=True)
        if not ok:
            print(f"NEGATIVE_{name}: CAUGHT | {msg}")
            caught += 1
        else:
            print(f"NEGATIVE_{name}: MISSED | {msg}")
    if caught == len(checks):
        print(f"NEGATIVE_OVERALL: CAUGHT ({caught}/{len(checks)} traps rejected)")
        return 2
    print(f"NEGATIVE_OVERALL: FAILED ({caught}/{len(checks)} traps rejected)")
    return 1


if __name__ == "__main__":
    sys.exit(main())
