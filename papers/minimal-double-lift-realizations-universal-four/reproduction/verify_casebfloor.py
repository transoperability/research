"""Pure-rational exact verifier for:
Minimal Double-Lift Realizations, Universal Four-Orbit Determinant
Certificates in Case B, and the Complete All-Coprime Two-Block Diagonal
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


def exact_rank_s2_v(d, q1, q2, u1, u2, v1, v2):
    """Exact Gaussian elimination over Q (Fraction) on all balanced orbits."""
    pos = {}
    for a1 in range(d + 1):
        for a2 in range(d + 1):
            pos.setdefault(u1 * a1 + u2 * a2, []).append((a1, a2))

    basis = {}
    for b1 in range(q1 + 1):
        for b2 in range(q2 + 1):
            alist = pos.get(v1 * b1 + v2 * b2)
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


def double_lift_v(d, q1, q2):
    """Return minimal double-lift weights (v1, v2) for Case B."""
    g1 = igcd(q1, d)
    g2 = igcd(q2, d)
    d0 = d // (g1 * g2)
    q1p = q1 // g1
    q2p = q2 // g2
    for w2 in range(1, d0 + 1):
        if (q1p + w2 * q2p) % d0 == 0:
            return g2, g1 * w2
    return None, None


def single_lift_c(d, q1, q2):
    Q = q1 + q2
    for delta in range(1, d):
        if (Q + delta * q2) % d == 0:
            return 1 + delta
    return None


def phi_row(d, q1, q2, orb):
    a1, a2, b1, b2 = orb
    return [a1 * (d - a1), a2 * (d - a2), b1 * (q1 - b1), b2 * (q2 - b2)]


def valid_orbit(d, q1, q2, u1, u2, v1, v2, orb):
    a1, a2, b1, b2 = orb
    return (
        0 <= a1 <= d
        and 0 <= a2 <= d
        and 0 <= b1 <= q1
        and 0 <= b2 <= q2
        and u1 * a1 + u2 * a2 == v1 * b1 + v2 * b2
    )


def build_case_b_four_orbits(d, q1, q2, v1, v2, S):
    """Construct the universal 4-orbit certificate for Case B with u = (1, S - 1)."""
    O1 = (v1, 0, 1, 0)
    O2 = (v2, 0, 0, 1)
    O3 = (v1 + v2, 0, 1, 1)
    if v2 * q2 >= S - 1:
        b1 = 0
        b2 = (S - 1 + v2 - 1) // v2
        a1 = v2 * b2 - (S - 1)
        branch = "B1"
    else:
        b2 = q2
        rem = (S - 1) - v2 * q2
        b1 = (rem + v1 - 1) // v1
        a1 = v1 * b1 + v2 * q2 - (S - 1)
        branch = "B2"
    O4 = (a1, 1, b1, b2)
    exp_abs_det = 2 * v1 * v2 * (q1 - 1) * (q2 - 1) * (d - 1)
    return [O1, O2, O3, O4], exp_abs_det, branch


def suite_1_case_b_certificates():
    """Verify Theorem 1 across all Case B partitions d in [6..28], 2d < Q <= 3d + 15."""
    total = 0
    b1_cnt = 0
    b2_cnt = 0
    strict_gap_ok = 0
    for d in range(6, 29):
        for Q in range(2 * d + 1, 3 * d + 16):
            if igcd(Q, d) != 1:
                continue
            for q1 in range(2, Q - 1):
                q2 = Q - q1
                g1 = igcd(q1, d)
                g2 = igcd(q2, d)
                if g1 == 1 or g2 == 1:
                    continue
                v1, v2 = double_lift_v(d, q1, q2)
                if v1 is None:
                    return False, f"no double lift at {(d, q1, q2)}"
                W = v1 * q1 + v2 * q2
                if W % d != 0:
                    return False, f"non-divisible W at {(d, q1, q2)}"
                S = W // d
                u1, u2 = 1, S - 1
                if u2 <= 1 or v1 + v2 >= d:
                    return False, f"bound fail at {(d, q1, q2, v1, v2, S)}"
                H = max(u2, v1, v2)
                if H > Q // 2 - 1:
                    return False, f"strict height fail at {(d, q1, q2)}: H={H}, Q//2={Q//2}"
                orbs, exp_abs, branch = build_case_b_four_orbits(d, q1, q2, v1, v2, S)
                for o in orbs:
                    if not valid_orbit(d, q1, q2, u1, u2, v1, v2, o):
                        return False, f"invalid orbit {o} at {(d, q1, q2, v1, v2, S)}"
                det_val = det4_exact([phi_row(d, q1, q2, o) for o in orbs])
                abs_det = -det_val if det_val < 0 else det_val
                if abs_det != Fraction(exp_abs) or abs_det == 0:
                    return False, f"det mismatch at {(d, q1, q2)}: got {abs_det}, exp {exp_abs}"
                total += 1
                strict_gap_ok += 1
                if branch == "B1":
                    b1_cnt += 1
                else:
                    b2_cnt += 1
    return True, (
        f"SUITE_1_CASE_B_CERTS: PASS total={total} B1={b1_cnt} B2={b2_cnt} "
        f"strict_H_lt_floor={strict_gap_ok}"
    )


def suite_2_all_coprime_complete():
    """Cross-verify Corollary 1 (Complete All-Coprime Two-Block Diagonal
    Strict-Floor Theorem) via exact Q-rank on ALL coprime partitions
    d in [4..10], 2d < Q <= 3d + 10, gcd(Q, d) = 1 (both Case A and Case B)."""
    total = 0
    case_a_cnt = 0
    case_b_cnt = 0
    for d in range(4, 11):
        for Q in range(2 * d + 1, 3 * d + 11):
            if igcd(Q, d) != 1:
                continue
            for q1 in range(2, Q - 1):
                q2 = Q - q1
                g1 = igcd(q1, d)
                g2 = igcd(q2, d)
                if g2 == 1 or g1 == 1:
                    # Case A (swap q1, q2 if g2 > 1 so second block is coprime to d)
                    aq1, aq2 = (q1, q2) if g2 == 1 else (q2, q1)
                    c = single_lift_c(d, aq1, aq2)
                    S = (aq1 + c * aq2) // d
                    in_even = aq1 < 2 * c and S % 2 == 0 and igcd(S // 2, c) > 1
                    in_odd = (
                        aq1 < 2 * c
                        and S % 2 == 1
                        and (((S - 1) // 2) * ((S + 1) // 2)) % c == 0
                    )
                    if in_even or in_odd:
                        u1, u2 = S // 2 - 1, (S + 1) // 2 + 1
                    else:
                        u1, u2 = S // 2, (S + 1) // 2
                    if u1 < 1 or max(u2, c) > Q // 2:
                        return False, f"Case A height fail at {(d, q1, q2)}"
                    rk = exact_rank_s2_v(d, aq1, aq2, u1, u2, 1, c)
                    if rk != 4:
                        return False, f"Case A rank {rk} < 4 at {(d, q1, q2)}"
                    case_a_cnt += 1
                else:
                    v1, v2 = double_lift_v(d, q1, q2)
                    S = (v1 * q1 + v2 * q2) // d
                    u1, u2 = 1, S - 1
                    if max(u2, v1, v2) > Q // 2 - 1:
                        return False, f"Case B height fail at {(d, q1, q2)}"
                    rk = exact_rank_s2_v(d, q1, q2, u1, u2, v1, v2)
                    if rk != 4:
                        return False, f"Case B rank {rk} < 4 at {(d, q1, q2)}"
                    case_b_cnt += 1
                total += 1
    return True, (
        f"SUITE_2_ALL_COPRIME_COMPLETE: PASS total={total} "
        f"caseA={case_a_cnt} caseB={case_b_cnt} exceptions=0"
    )


def negative_control():
    """Falsification control: at (6, 6; 3, 10) (d=6, g1=3, g2=2, Case B),
    no single-lift weight v=(1, c) makes d | (q1 + c*q2) (0 solutions),
    whereas the minimal double-lift v=(2, 3), u=(1, 5) attains full rank 4
    with exact four-orbit determinant 1080 and H = 5 < floor(13/2) = 6."""
    d, q1, q2 = 6, 3, 10
    single_hits = 0
    for c in range(1, d + 1):
        if (q1 + c * q2) % d == 0:
            single_hits += 1
    v1, v2 = double_lift_v(d, q1, q2)
    S = (v1 * q1 + v2 * q2) // d
    orbs, exp_abs, _ = build_case_b_four_orbits(d, q1, q2, v1, v2, S)
    det_val = det4_exact([phi_row(d, q1, q2, o) for o in orbs])
    abs_det = -det_val if det_val < 0 else det_val
    rk = exact_rank_s2_v(d, q1, q2, 1, S - 1, v1, v2)
    sys.stdout.write(
        f"NEGATIVE_CONTROL_RESULT: partition=(6,6;3,10) single_lift_hits={single_hits} "
        f"double_lift_v=({v1},{v2}) u=(1,{S-1}) rank={rk} "
        f"abs_det={abs_det} expected_abs_det={exp_abs}\n"
    )
    if single_hits == 0 and rk == 4 and abs_det == Fraction(exp_abs):
        return 2
    return 1


def main():
    if "--negative" in sys.argv[1:]:
        sys.exit(negative_control())

    ok1, msg1 = suite_1_case_b_certificates()
    sys.stdout.write(msg1 + "\n")
    if not ok1:
        sys.exit(1)

    ok2, msg2 = suite_2_all_coprime_complete()
    sys.stdout.write(msg2 + "\n")
    if not ok2:
        sys.exit(1)

    sys.stdout.write("ALL_SUITES_PASS\n")
    sys.exit(0)


if __name__ == "__main__":
    main()
