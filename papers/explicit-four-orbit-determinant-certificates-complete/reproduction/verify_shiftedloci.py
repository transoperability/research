"""Pure-rational exact verifier for:
Explicit Four-Orbit Determinant Certificates, Complete Resolution of the
Shifted Divisibility Loci, and the Unconditional Case A Two-Block Diagonal
Strict-Floor Theorem on the Lorentz Cut-Cone Boundary.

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


def det4_exact(rows):
    """Exact 4x4 determinant over Q (Fraction) via Gaussian elimination."""
    A = [[Fraction(x) for x in r] for r in rows]
    det = Fraction(1)
    for i in range(4):
        piv = None
        for r in range(i, 4):
            if A[r][i] != 0:
                piv = r
                break
        if piv is None:
            return Fraction(0)
        if piv != i:
            A[i], A[piv] = A[piv], A[i]
            det = -det
        det *= A[i][i]
        for r in range(i + 1, 4):
            fac = A[r][i] / A[i][i]
            for c in range(i, 4):
                A[r][c] -= fac * A[i][c]
    return det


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


def single_lift_c(d, q1, q2):
    Q = q1 + q2
    for delta in range(1, d):
        if (Q + delta * q2) % d == 0:
            return 1 + delta
    return None


def phi_row(d, q1, q2, orb):
    a1, a2, b1, b2 = orb
    return [a1 * (d - a1), a2 * (d - a2), b1 * (q1 - b1), b2 * (q2 - b2)]


def valid_orbit(d, q1, q2, u1, u2, c, orb):
    a1, a2, b1, b2 = orb
    return (
        0 <= a1 <= d
        and 0 <= a2 <= d
        and 0 <= b1 <= q1
        and 0 <= b2 <= q2
        and u1 * a1 + u2 * a2 == b1 + c * b2
    )


def build_four_orbits(d, q1, q2, c, S, is_even):
    """Construct the explicit 4-orbit certificate of Theorem 1 and its exact
    closed-form determinant magnitude."""
    if is_even:
        u1, u2, du = S // 2 - 1, S // 2 + 1, 2
    else:
        u1, u2, du = (S - 1) // 2 - 1, (S + 1) // 2 + 1, 3

    if c < d and S <= q2:
        E1 = (c, 0, 0, u1)
        E2 = (0, c, 0, u2)
        E3 = (c, c, 0, S)
        if q1 > du:
            E4 = (c - 1, 1, du, u1)
            tag = "R1_direct"
        elif is_even:
            j = None
            for cand in range(c // 2):
                if ((c - 1) * u1 + 2 * cand) % c == 1:
                    j = cand
                    break
            if j is None:
                return None, 0, "ERR"
            b2 = ((c - 1) * u1 + 2 * j - 1) // c
            E4 = (c - 1 - j, j, 1, b2)
            tag = "R1_even_q1_2"
        else:
            if c % 3 != 0:
                j = None
                for cand in range(c):
                    if ((c - 1) * u1 + 3 * cand) % c == 1:
                        j = cand
                        break
                if j is None:
                    return None, 0, "ERR"
                b2 = ((c - 1) * u1 + 3 * j - 1) // c
                E4 = (c - 1 - j, j, 1, b2)
                tag = "R1_odd_3ndivc"
            else:
                if (u1 + 1) % 3 == 0:
                    j = None
                    for cand in range(c // 3):
                        if ((c - 1) * u1 + 3 * cand) % c == 1:
                            j = cand
                            break
                    if j is None:
                        return None, 0, "ERR"
                    b2 = ((c - 1) * u1 + 3 * j - 1) // c
                    E4 = (c - 1 - j, j, 1, b2)
                    tag = "R1_odd_3div_u10"
                else:
                    j = None
                    for cand in range(c // 3):
                        if ((c - 2) * u1 + 3 * cand) % c == 1:
                            j = cand
                            break
                    if j is None:
                        return None, 0, "ERR"
                    b2 = ((c - 2) * u1 + 3 * j - 1) // c
                    E4 = (c - 2 - j, j, 1, b2)
                    tag = "R1_odd_3div_u20"
        b1_4 = E4[2]
        exp_abs_det = 2 * (c * c) * ((d - c) * (d - c)) * u1 * u2 * b1_4 * (q1 - b1_4)
        return [E1, E2, E3, E4], exp_abs_det, tag

    if c < d and S == q2 + 1:
        E1 = (c, 0, 0, u1)
        E2 = (0, c, 0, u2)
        E3 = (c, c, c, q2)
        E4 = (0, c, c, u2 - 1)
        exp_abs_det = 2 * (c * c * c) * ((d - c) * (d - c)) * (q1 - c) * u1 * (u2 - 1)
        return [E1, E2, E3, E4], exp_abs_det, "R2_S_eq_q2p1"

    if c != d or q1 != d or q2 != S - 1:
        return None, 0, "ERR"
    S1 = (d - 1, 1, du, u1)
    S2 = (d, 0, 0, u1)
    S4 = (0, 1, u2 % d, u2 // d)
    if is_even:
        g = igcd(S // 2, d)
        S3 = (d // g, d // g, 0, S // g)
        exp_abs_det = 2 * (d - 1) * (d - 2) * (d // g) * (d - d // g) * u1 * (u2 - 1)
        return [S3, S1, S2, S4], exp_abs_det, "R3_cd_even"
    if d >= 7:
        S3 = (d - 2, 2, 6, u1)
        exp_abs_det = 12 * d * (d - 1) * u1 * (u2 - 1)
        return [S1, S3, S2, S4], exp_abs_det, "R3_cd_odd_dge7"
    if d != 5:
        return None, 0, "ERR"
    S3 = (3, 2, 1, u1 + 1)
    exp_abs_det = 20 * (d - 1) * u1 * (u2 - 1)
    return [S1, S3, S2, S4], exp_abs_det, "R3_cd_odd_d5"


def suite_1_four_orbit_certificates():
    """Verify Theorem 1 explicit 4-orbit certificates and exact closed-form
    determinant formulas across all shifted-loci partitions d in [4..24],
    2d < Q <= 3d + 15."""
    total = 0
    r1_cnt = 0
    r2_cnt = 0
    r3_cnt = 0
    even_cnt = 0
    odd_cnt = 0
    for d in range(4, 25):
        for Q in range(2 * d + 1, 3 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q1 in range(2, Q - 1):
                q2 = Q - q1
                if igcd(q2, d) != 1:
                    continue
                c = single_lift_c(d, q1, q2)
                if c is None or q1 >= 2 * c:
                    continue
                W = q1 + c * q2
                S = W // d
                in_even = S % 2 == 0 and igcd(S // 2, c) > 1
                in_odd = S % 2 == 1 and (((S - 1) // 2) * ((S + 1) // 2)) % c == 0
                if not (in_even or in_odd):
                    continue
                u1 = S // 2 - 1 if in_even else (S - 1) // 2 - 1
                u2 = S // 2 + 1 if in_even else (S + 1) // 2 + 1
                if u1 < 1 or max(u2, c) > Q // 2:
                    return False, f"height/pos fail at {(d, q1, q2, c, S)}"
                orbs, exp_abs, tag = build_four_orbits(d, q1, q2, c, S, in_even)
                if orbs is None or exp_abs <= 0:
                    return False, f"construction fail at {(d, q1, q2, c, S)}"
                for o in orbs:
                    if not valid_orbit(d, q1, q2, u1, u2, c, o):
                        return False, f"invalid orbit {o} at {(d, q1, q2, c, S)}"
                det_val = det4_exact([phi_row(d, q1, q2, o) for o in orbs])
                abs_det = -det_val if det_val < 0 else det_val
                if abs_det != Fraction(exp_abs):
                    return False, f"det mismatch at {(d, q1, q2, c, S)}: got {abs_det}, exp {exp_abs}"
                total += 1
                if in_even:
                    even_cnt += 1
                else:
                    odd_cnt += 1
                if tag.startswith("R1"):
                    r1_cnt += 1
                elif tag.startswith("R2"):
                    r2_cnt += 1
                else:
                    r3_cnt += 1
    return True, (
        f"SUITE_1_FOUR_ORBIT_CERTS: PASS total={total} even={even_cnt} odd={odd_cnt} "
        f"R1={r1_cnt} R2={r2_cnt} R3={r3_cnt}"
    )


def suite_2_unconditional_case_a_rank():
    """Cross-verify Corollary 1 (Complete Case A Two-Block Diagonal Strict-Floor
    Theorem) via full exact Q-rank on ALL Case A partitions d in [4..10],
    2d < Q <= 3d + 10 using t=0 outside L_even U L_odd and t=1 on L_even U L_odd."""
    total = 0
    t0_cnt = 0
    t1_cnt = 0
    for d in range(4, 11):
        for Q in range(2 * d + 1, 3 * d + 11):
            if igcd(Q, d) != 1:
                continue
            for q1 in range(2, Q - 1):
                q2 = Q - q1
                if igcd(q2, d) != 1:
                    continue
                c = single_lift_c(d, q1, q2)
                if c is None:
                    return False, f"missing c at {(d, q1, q2)}"
                S = (q1 + c * q2) // d
                in_even = q1 < 2 * c and S % 2 == 0 and igcd(S // 2, c) > 1
                in_odd = (
                    q1 < 2 * c
                    and S % 2 == 1
                    and (((S - 1) // 2) * ((S + 1) // 2)) % c == 0
                )
                if in_even or in_odd:
                    u1 = S // 2 - 1
                    u2 = (S + 1) // 2 + 1
                    t1_cnt += 1
                else:
                    u1 = S // 2
                    u2 = (S + 1) // 2
                    t0_cnt += 1
                if u1 < 1 or max(u2, c) > Q // 2:
                    return False, f"height fail at {(d, q1, q2)}"
                rk = exact_rank_s2(d, q1, q2, u1, u2, c)
                if rk != 4:
                    return False, f"rank {rk} < 4 at {(d, q1, q2, c, S, u1, u2)}"
                total += 1
    return True, f"SUITE_2_CASE_A_COMPLETE: PASS total={total} t0={t0_cnt} t1={t1_cnt} exceptions=0"


def negative_control():
    """Falsification control: at c = d = 4 on L_even (d=4, q=(4, 7), c=4, S=8),
    the unshifted realization t=0 (u=(4, 4), v=(1, 4)) collapses to rank 3 < 4,
    whereas the shifted realization t=1 (u=(3, 5), v=(1, 4)) attains full rank 4
    with exact 4-orbit determinant 432."""
    d, q1, q2, c = 4, 4, 7, 4
    rk_t0 = exact_rank_s2(d, q1, q2, 4, 4, c)
    rk_t1 = exact_rank_s2(d, q1, q2, 3, 5, c)
    orbs, exp_abs, _ = build_four_orbits(d, q1, q2, c, 8, True)
    det_t1 = det4_exact([phi_row(d, q1, q2, o) for o in orbs])
    abs_det = -det_t1 if det_t1 < 0 else det_t1
    sys.stdout.write(
        f"NEGATIVE_CONTROL_RESULT: partition=(4,4;4,7) c=4 S=8 "
        f"t0_rank={rk_t0} expected_full_rank=4 t1_rank={rk_t1} "
        f"t1_abs_det={abs_det} expected_abs_det={exp_abs}\n"
    )
    if rk_t0 < 4 and rk_t1 == 4 and abs_det == Fraction(exp_abs):
        return 2
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        sys.exit(negative_control())

    ok1, msg1 = suite_1_four_orbit_certificates()
    sys.stdout.write(msg1 + "\n")
    if not ok1:
        sys.exit(1)

    ok2, msg2 = suite_2_unconditional_case_a_rank()
    sys.stdout.write(msg2 + "\n")
    if not ok2:
        sys.exit(1)

    sys.stdout.write("ALL_SUITES_PASS\n")
    sys.exit(0)


if __name__ == "__main__":
    main()
