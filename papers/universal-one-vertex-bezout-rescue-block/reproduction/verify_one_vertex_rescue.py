#!/usr/bin/env python3
"""Exact rational verifier for:
Universal One-Vertex Bezout Rescue and Block-Size Asymmetry on the
Lorentzian Boundary of Diagonally Scaled Cut Cones.

Pure Python standard library (fractions.Fraction, zero floats, zero asserts).
Supports default certification mode and --negative control mode.
"""

import fractions
import hashlib
import json
import math
import sys

F = fractions.Fraction


def mod_inverse(a, m):
    """Exact modular inverse via extended Euclidean algorithm (Python 3.9+ safe)."""
    t, new_t = 0, 1
    r, new_r = m, a % m
    while new_r != 0:
        q = r // new_r
        t, new_t = new_t, t - q * new_t
        r, new_r = new_r, r - q * new_r
    if r != 1:
        raise ValueError("Not invertible")
    return t % m


def minimal_bezout(p, q):
    """For coprime p > q >= 3, return (m, k, eps) with p*k - q*m = eps in {+1, -1}
    and 1 <= k <= (q - 1) // 2."""
    k1 = mod_inverse(p, q)
    m1 = (p * k1 - 1) // q
    l1 = q - k1
    l2 = p - m1
    if k1 < l1:
        return m1, k1, 1
    return l2, l1, -1


def orbit_averages_B_split(p, q, r1, r2):
    """Exact orbit-averaged entries of T_{(r1, r2, 0)} on (A, B1, v0),
    where |A| = p, |B1| = q - 1, |{v0}| = 1."""
    e_AA = F(2 * r1 * (p - r1), p * (p - 1))
    e_AB1 = F(r1 * (q - 1 - r2) + (p - r1) * r2, p * (q - 1))
    e_Av0 = F(r1, p)
    e_B1v0 = F(r2, q - 1)
    if q >= 3:
        e_B1B1 = F(2 * r2 * (q - 1 - r2), (q - 1) * (q - 2))
    else:
        e_B1B1 = None
    return {
        "AA": e_AA,
        "B1B1": e_B1B1,
        "AB1": e_AB1,
        "Av0": e_Av0,
        "B1v0": e_B1v0,
    }


def verify_B_split_exact_realization(p, q, m, k, a_val, perturb_weight=False):
    """Verify exact 5-orbit matrix identity D * (lam1 * T1 + lamJ * TJ) * D = M_{p,q}(a, b)
    on the Lorentzian boundary a*b = pq / ((p-1)(q-1))."""
    b_val = F(p * q, (p - 1) * (q - 1)) / a_val
    x = F(m, k)
    y = F(p) - F(q - 1) * x
    if y <= 0:
        return False, "nonpositive y"
    J = (q - 1) // k
    lhs = 2 * (p - J * m)
    mid = q * y
    rhs = 2 * (p - m)
    if not (lhs <= mid <= rhs):
        return False, "double inequality failed"

    # Diagonal scaling entries normalizing w = D*v to (1^p, (-x)^(q-1), -y):
    # v_A = q, v_B = -(p-1)*a_val  =>  d_A = 1/q, d_B1 = x/((p-1)*a_val), d_v0 = y/((p-1)*a_val)
    d_A = F(1, q)
    d_B1 = x / (F(p - 1) * a_val)
    d_v0 = y / (F(p - 1) * a_val)

    # Check global balance sum(w) = 0
    if p * (d_A * q) + (q - 1) * (d_B1 * (-(p - 1) * a_val)) + (d_v0 * (-(p - 1) * a_val)) != 0:
        return False, "global balance failed"

    # Closed-form nonnegative weights for T_{(m, k, 0)} and T_{(Jm, Jk, 0)}
    if J == 1:
        lam1 = F(p * q * (p - 1), m) * a_val / y
        lamJ = F(0)
    else:
        lam1 = (F(p * q * (p - 1)) * a_val / (F(2 * (J - 1) * m * m) * y)) * (mid - lhs)
        lamJ = (F(p * q * (p - 1)) * a_val / (F(2 * J * (J - 1) * m * m) * y)) * (rhs - mid)

    if perturb_weight:
        lam1 = lam1 + F(1, 1000)

    if lam1 < 0 or lamJ < 0:
        return False, "negative cut weight"

    # Check exact cut balance for active orbits
    if lam1 > 0 and (m * F(1) - k * x != 0):
        return False, "orbit 1 not balanced"
    if lamJ > 0 and (J * m * F(1) - J * k * x != 0):
        return False, "orbit J not balanced"

    T1 = orbit_averages_B_split(p, q, m, k)
    TJ = orbit_averages_B_split(p, q, J * m, J * k)

    # Reconstruct D * C * D on all 5 edge orbits
    M_AA = d_A * d_A * (lam1 * T1["AA"] + lamJ * TJ["AA"])
    M_AB1 = d_A * d_B1 * (lam1 * T1["AB1"] + lamJ * TJ["AB1"])
    M_Av0 = d_A * d_v0 * (lam1 * T1["Av0"] + lamJ * TJ["Av0"])
    M_B1v0 = d_B1 * d_v0 * (lam1 * T1["B1v0"] + lamJ * TJ["B1v0"])

    if M_AA != a_val or M_AB1 != F(1) or M_Av0 != F(1) or M_B1v0 != b_val:
        return False, "orbit mismatch"

    if q >= 3:
        M_B1B1 = d_B1 * d_B1 * (lam1 * T1["B1B1"] + lamJ * TJ["B1B1"])
        if M_B1B1 != b_val:
            return False, "B1B1 mismatch"

    return True, {
        "p": p,
        "q": q,
        "m": m,
        "k": k,
        "J": J,
        "y": str(y),
        "lam1": str(lam1),
        "lamJ": str(lamJ),
    }


def has_A_split_solution(p, q):
    """Exhaustively check if splitting one vertex off the larger block A
    admits any rational solution x = m/k to the exact Theorem 2 double inequality."""
    for k in range(1, p):
        m_max = (q * k - 1) // (p - 1)
        if m_max < 1:
            continue
        J = (p - 1) // k
        for m in range(1, m_max + 1):
            if math.gcd(m, k) != 1:
                continue
            yA = F(q * k - (p - 1) * m, k)
            if yA > 0 and 2 * (q - J * m) <= p * yA <= 2 * (q - m):
                return True, (m, k, J, yA)
    return False, None



def exact_matrix_rank(rows):
    """Exact rank of a matrix of Fractions via Gaussian elimination."""
    A = [[F(v) for v in r] for r in rows]
    m = len(A)
    n = len(A[0]) if m else 0
    rank = 0
    for c in range(n):
        piv = None
        for r in range(rank, m):
            if A[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        A[rank], A[piv] = A[piv], A[rank]
        pv = A[rank][c]
        A[rank] = [v / pv for v in A[rank]]
        for r in range(m):
            if r != rank and A[r][c] != 0:
                fac = A[r][c]
                A[r] = [A[r][j] - fac * A[rank][j] for j in range(n)]
        rank += 1
    return rank


def balanced_subspace_dim(p, q, x):
    """Exact dimension of V_w = {G-invariant hollow symmetric X : Xw = 0}."""
    y = F(p) - F(q - 1) * x
    if q == 2:
        # 4 orbit variables: (X_AA, X_AB1, X_Av0, X_B1v0)
        rows = [
            [F(0), F(0), F(p), -x],
            [F(p - 1), -x, -y, F(0)],
            [F(0), F(p), F(0), -y],
        ]
        return 4 - exact_matrix_rank(rows)
    # 5 orbit variables: (X_AA, X_B1B1, X_AB1, X_Av0, X_B1v0)
    rows = [
        [F(0), F(0), F(0), F(p), -F(q - 1) * x],
        [F(p - 1), F(0), -F(q - 1) * x, -y, F(0)],
        [F(0), -F(q - 2) * x, F(p), F(0), -y],
    ]
    return 5 - exact_matrix_rank(rows)


def run_all(negative=False):
    # 1. Exact 5-orbit matrix identity for all coprime 2 <= q < p <= 20
    #    at both a = 1 and a = 3/5
    matrix_verified = 0
    for p in range(3, 21):
        for q in range(2, p):
            if math.gcd(p, q) != 1:
                continue
            if q == 2:
                m, k = 1, 1
            else:
                m, k, _ = minimal_bezout(p, q)
            for a_val in (F(1), F(3, 5)):
                perturb = negative and (p == 5 and q == 3 and a_val == F(1))
                ok, info = verify_B_split_exact_realization(p, q, m, k, a_val, perturb_weight=perturb)
                if not ok:
                    return False, "B-split realization failed at (%d,%d): %s" % (p, q, info)
            matrix_verified += 1

    # 2. Universal Bezout rescue double inequality across all coprime 2 <= q < p <= 65
    bezout_q2 = 0
    bezout_qge3 = 0
    for p in range(3, 66):
        for q in range(2, p):
            if math.gcd(p, q) != 1:
                continue
            if q == 2:
                ok, _ = verify_B_split_exact_realization(p, q, 1, 1, F(1))
                if not ok:
                    return False, "q=2 rescue failed at p=%d" % p
                bezout_q2 += 1
            else:
                m, k, eps = minimal_bezout(p, q)
                if not (1 <= k <= (q - 1) // 2):
                    return False, "k out of range at (%d,%d)" % (p, q)
                if p * k - q * m != eps:
                    return False, "Bezout identity failed at (%d,%d)" % (p, q)
                y = F(m + eps, k)
                if y != F(p) - F(q - 1) * F(m, k) or y <= 0:
                    return False, "y identity failed at (%d,%d)" % (p, q)
                J = (q - 1) // k
                if not (2 * (p - J * m) <= q * y <= 2 * (p - m)):
                    return False, "Bezout double inequality failed at (%d,%d)" % (p, q)
                bezout_qge3 += 1

    # 3. Theorem 4: Strict block-size asymmetry (A-split impossibility)
    consec_A_blocked = 0
    for q in range(2, 26):
        found, _ = has_A_split_solution(q + 1, q)
        if found:
            return False, "Unexpected A-split for consecutive (%d,%d)" % (q + 1, q)
        consec_A_blocked += 1

    small_q_A_blocked = 0
    for q in (2, 3, 4):
        for p in range(q + 1, 41):
            if math.gcd(p, q) != 1:
                continue
            found, _ = has_A_split_solution(p, q)
            if found:
                return False, "Unexpected A-split for coprime (%d,%d)" % (p, q)
            small_q_A_blocked += 1

    # 4a. Explicit A-split impossibility at (p, q) = (7, 5)
    found_75, _ = has_A_split_solution(7, 5)
    if found_75:
        return False, "Unexpected A-split for (7,5)"

    # 4b. Verify both two-weight collapse points d_A=d_{B1} (a=qm/((p-1)k)) and d_A=d_{v0} (a=qy/(p-1))
    for (cp, cq, cm, ck, cy) in ((5, 3, 2, 1, F(1)), (7, 4, 2, 1, F(1))):
        a_col1 = F(cq * cm, (cp - 1) * ck)
        a_col2 = F(cq, cp - 1) * cy
        ok1, _ = verify_B_split_exact_realization(cp, cq, cm, ck, a_col1)
        ok2, _ = verify_B_split_exact_realization(cp, cq, cm, ck, a_col2)
        if not ok1 or not ok2:
            return False, "Special collapse point verification failed at (%d,%d)" % (cp, cq)
        dA = F(1, cq)
        dB1_c1 = F(cm, ck * (cp - 1)) / a_col1
        dv0_c1 = cy / ((cp - 1) * a_col1)
        dB1_c2 = F(cm, ck * (cp - 1)) / a_col2
        dv0_c2 = cy / ((cp - 1) * a_col2)
        if not (dA == dB1_c1 and dA != dv0_c1 and dB1_c1 != dv0_c1):
            return False, "Collapse point 1 weight check failed at (%d,%d)" % (cp, cq)
        if not (dA == dv0_c2 and dA != dB1_c2 and dB1_c2 != dv0_c2):
            return False, "Collapse point 2 weight check failed at (%d,%d)" % (cp, cq)

    # 4c. Exact rational rank certification of dim V_w (dim 1 for q=2, dim 2 for q>=3)
    dim_cases = [
        (3, 2, F(1), 1),
        (5, 2, F(1), 1),
        (7, 2, F(3), 1),
        (4, 3, F(1), 2),
        (5, 3, F(2), 2),
        (7, 4, F(2), 2),
    ]
    for dp, dq, dx, exp_dim in dim_cases:
        got_dim = balanced_subspace_dim(dp, dq, dx)
        if got_dim != exp_dim:
            return False, "dim V_w mismatch at (%d,%d,%s): got %d expected %d" % (dp, dq, dx, got_dim, exp_dim)

    # 4. Minimal coprime A-split witness at (p, q) = (8, 5)
    #    Swapping roles (p, q) -> (5, 8) in B-split verifier certifies A-split of M_{8,5}(a, b)
    found_85, sol_85 = has_A_split_solution(8, 5)
    if not found_85 or sol_85[:3] != (2, 3, 2) or sol_85[3] != F(1, 3):
        return False, "Minimal A-split witness (8,5) mismatch"
    ok_85, info_85 = verify_B_split_exact_realization(5, 8, 2, 3, F(1))
    if not ok_85:
        return False, "Minimal A-split witness (8,5) exact realization failed"

    summary = {
        "matrix_identity_coprime_pairs_p_le_20": matrix_verified,
        "matrix_identity_a_values_per_pair": 2,
        "bezout_q2_odd_p_le_65": bezout_q2,
        "bezout_qge3_coprime_p_le_65": bezout_qge3,
        "A_split_blocked_consecutive_q_le_25": consec_A_blocked,
        "A_split_blocked_coprime_q_in_2_3_4_p_le_40": small_q_A_blocked,
        "A_split_blocked_7_5": True,
        "two_weight_collapse_points_checked": 2,
        "dim_Vw_rank_cases_checked": len(dim_cases),
        "minimal_coprime_A_split_witness": {
            "p": 8,
            "q": 5,
            "m": 2,
            "k": 3,
            "J": 2,
            "y_A": str(sol_85[3]),
            "lam1": info_85["lam1"],
            "lamJ": info_85["lamJ"],
        },
        "status": "PASS",
    }
    return True, summary


def main():
    negative = "--negative" in sys.argv[1:]
    ok, payload = run_all(negative=negative)
    if negative:
        if ok:
            sys.stdout.write("NEGATIVE_CONTROL_FAILED: perturbation was not detected\n")
            return 1
        sys.stdout.write("NEGATIVE_CONTROL_TRIGGERED: %s\n" % payload)
        return 2
    if not ok:
        sys.stdout.write("VERIFICATION_FAILED: %s\n" % payload)
        return 1
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(canonical.encode("utf-8")).hexdigest()
    sys.stdout.write(canonical + "\n")
    sys.stdout.write("VERIFICATION_SHA256=" + digest + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
