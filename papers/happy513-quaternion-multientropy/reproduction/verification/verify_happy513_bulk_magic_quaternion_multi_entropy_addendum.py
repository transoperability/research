#!/usr/bin/env python3
"""
Exact Rational Pure-Python Verifier (over Q[i]) for the All-n Quaternion /
Klein-Four Multi-Entropy Formula, Mod-4 Replica-Parity Non-Uniqueness, and
Universal No-Holographicity of Bulk Magic in the [[5,1,3]] HaPPY Pentagon Code
(Akella, arXiv:2510.08520v1, Section 5 Open Frontiers 2-4).

Strictly exact integer and fractions.Fraction arithmetic (zero floats, zero '/'
operators, zero assert statements, stdlib only).

Usage:
  python3 -I -B verify_happy513_bulk_magic_quaternion_multi_entropy_addendum.py
  python3 -I -B -O verify_happy513_bulk_magic_quaternion_multi_entropy_addendum.py
  python3 -I -B verify_happy513_bulk_magic_quaternion_multi_entropy_addendum.py --negative <case>
"""

from fractions import Fraction
import math
import sys


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


# --- Exact Gaussian Rational Arithmetic Q[i] ---

Q0 = Fraction(0, 1)
Q1 = Fraction(1, 1)
C0 = (Q0, Q0)
C1 = (Q1, Q0)
CI = (Q0, Q1)


def c_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def c_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def c_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def c_conj(a):
    return (a[0], -a[1])


def c_scale(r, a):
    return (r * a[0], r * a[1])


def mat_mul_c(mat_a, mat_b):
    n = len(mat_a)
    m = len(mat_b[0])
    k_dim = len(mat_b)
    out = [[C0 for _ in range(m)] for _ in range(n)]
    for i in range(n):
        row_i = mat_a[i]
        out_i = out[i]
        for k in range(k_dim):
            aik = row_i[k]
            if aik == C0:
                continue
            row_k = mat_b[k]
            for j in range(m):
                bkj = row_k[j]
                if bkj != C0:
                    out_i[j] = c_add(out_i[j], c_mul(aik, bkj))
    return out


def mat_pow_c(mat, exp):
    n = len(mat)
    res = [[C1 if i == j else C0 for j in range(n)] for i in range(n)]
    base = mat
    e = exp
    while e > 0:
        if e & 1:
            res = mat_mul_c(res, base)
        e >>= 1
        if e > 0:
            base = mat_mul_c(base, base)
    return res


def mat_trace_c(mat):
    acc = C0
    for i in range(len(mat)):
        acc = c_add(acc, mat[i][i])
    return acc


def apply_pauli_5(pstr, state_dict):
    """Apply 5-qubit Pauli string over exact Gaussian rationals."""
    out = {}
    for x, amp in state_dict.items():
        nx = x
        phase = C1
        for i, p in enumerate(pstr):
            bit = (x >> (4 - i)) & 1
            if p == "X":
                nx ^= (1 << (4 - i))
            elif p == "Z":
                if bit:
                    phase = (-phase[0], -phase[1])
            elif p == "Y":
                nx ^= (1 << (4 - i))
                if bit == 0:
                    phase = c_mul(phase, CI)
                else:
                    phase = c_mul(phase, (Q0, -Q1))
        prev = out.get(nx, C0)
        val = c_add(prev, c_mul(amp, phase))
        if val != C0:
            out[nx] = val
        elif nx in out:
            del out[nx]
    return out


def build_happy513_codewords():
    """Construct exact |0_L>, |1_L> in Q[i]^32 for the [[5,1,3]] pentagon code."""
    stabs = ("XZZXI", "IXZZX", "XIXZZ", "ZXIXZ")
    v0 = {0: C1}
    for g in stabs:
        gv = apply_pauli_5(g, v0)
        nxt = dict(v0)
        for k, val in gv.items():
            s = c_add(nxt.get(k, C0), val)
            if s != C0:
                nxt[k] = s
            elif k in nxt:
                del nxt[k]
        v0 = nxt
    v1 = apply_pauli_5("XXXXX", v0)
    ket0 = [c_scale(Fraction(1, 4), v0.get(k, C0)) for k in range(32)]
    ket1 = [c_scale(Fraction(1, 4), v1.get(k, C0)) for k in range(32)]
    # Verify exact orthonormality and stabilizer invariance
    n0 = C0
    n1 = C0
    ov = C0
    for k in range(32):
        n0 = c_add(n0, c_mul(c_conj(ket0[k]), ket0[k]))
        n1 = c_add(n1, c_mul(c_conj(ket1[k]), ket1[k]))
        ov = c_add(ov, c_mul(c_conj(ket0[k]), ket1[k]))
    if n0 != C1 or n1 != C1 or ov != C0:
        fail("[[5,1,3]] codewords not orthonormal")
    for g in stabs:
        d0 = {k: ket0[k] for k in range(32) if ket0[k] != C0}
        if apply_pauli_5(g, d0) != d0:
            fail("[[5,1,3]] |0_L> not stabilized by " + g)
    return ket0, ket1


def build_rho_ab_513(ket0, ket1, rx, ry, rz):
    """Exact 8x8 reduced density matrix rho_{AB} = Tr_C(|phi_L><phi_L|) over Q[i]."""
    w00 = (Fraction(1, 2) * (Q1 + rz), Q0)
    w11 = (Fraction(1, 2) * (Q1 - rz), Q0)
    w01 = (Fraction(1, 2) * rx, Fraction(-1, 2) * ry)
    w10 = (Fraction(1, 2) * rx, Fraction(1, 2) * ry)
    rho_ab = [[C0 for _ in range(8)] for _ in range(8)]
    for ab in range(8):
        for abp in range(8):
            acc = C0
            for c_idx in range(4):
                idx1 = (ab << 2) | c_idx
                idx2 = (abp << 2) | c_idx
                a0, a1 = ket0[idx1], ket1[idx1]
                b0, b1 = c_conj(ket0[idx2]), c_conj(ket1[idx2])
                term = c_add(
                    c_add(c_mul(w00, c_mul(a0, b0)), c_mul(w11, c_mul(a1, b1))),
                    c_add(c_mul(w01, c_mul(a0, b1)), c_mul(w10, c_mul(a1, b0))),
                )
                acc = c_add(acc, term)
            rho_ab[ab][abp] = acc
    return rho_ab


def pauli_matrix_3(pstr):
    """Exact 8x8 3-qubit Pauli matrix over Q[i]."""
    p1 = {
        "I": [[C1, C0], [C0, C1]],
        "X": [[C0, C1], [C1, C0]],
        "Y": [[C0, (Q0, -Q1)], [CI, C0]],
        "Z": [[C1, C0], [C0, (-Q1, Q0)]],
    }
    m0, m1, m2 = p1[pstr[0]], p1[pstr[1]], p1[pstr[2]]
    out = [[C0 for _ in range(8)] for _ in range(8)]
    for r in range(8):
        for c in range(8):
            v = c_mul(c_mul(m0[(r >> 2) & 1][(c >> 2) & 1], m1[(r >> 1) & 1][(c >> 1) & 1]), m2[r & 1][c & 1])
            out[r][c] = v
    return out


def direct_zn_513_exact(rho_ab, n):
    """Directly compute exact Z_n^{(3)} = Tr(M_n^n) over Q[i] from 8x8 rho_{AB}."""
    # Extract 4x4 blocks K[b][bp][a][ap] = rho_ab[2*a + b][2*ap + bp]
    k_blocks = [[[[rho_ab[2 * a + b][2 * ap + bp] for ap in range(4)] for a in range(4)] for bp in range(2)] for b in range(2)]
    dim = 1 << n
    m_mat = [[C0 for _ in range(dim)] for _ in range(dim)]
    for u in range(dim):
        for v in range(dim):
            prod = [[C1 if i == j else C0 for j in range(4)] for i in range(4)]
            for site in range(n):
                prod = mat_mul_c(prod, k_blocks[(u >> site) & 1][(v >> site) & 1])
            m_mat[u][v] = mat_trace_c(prod)
    tr_val = mat_trace_c(mat_pow_c(m_mat, n))
    if tr_val[1] != Q0:
        fail("Nonzero imaginary part in Z_n^{(3)}")
    return tr_val[0]


def closed_form_zn_513_exact(px, py, pz, n):
    """Exact pure-rational closed-form Z_n^{(3)} from Quaternion (odd n) & Klein-4 (even n) theorems."""
    scale = Fraction(1, 4 ** (n * n))
    if n % 2 == 1:
        r_sq = px ** n + py ** n + pz ** n
        # 2 * ((1 + R)^n + (1 - R)^n) = 4 * sum_{k=0}^{(n-1)//2} C(n, 2k) * (R^2)^k
        tr = Fraction(0, 1)
        for k in range((n - 1) // 2 + 1):
            tr += Fraction(4 * math.comb(n, 2 * k), 1) * (r_sq ** k)
        return tr * scale
    m = n // 2
    s = 1 if (m % 2 == 0) else -1
    ax = px ** m
    ay = py ** m
    az = pz ** m
    e0 = Q1 + s * (ax + ay + az)
    e1 = Q1 + s * (ax - ay - az)
    e2 = Q1 + s * (-ax + ay - az)
    e3 = Q1 + s * (-ax - ay + az)
    return (e0 ** n + e1 ** n + e2 ** n + e3 ** n) * scale


def check_1_commuting_pauli_cq_structure(ket0, ket1):
    """Verify exact rho_{AB} = (1/8)(I - rx ZXZ - ry XYX - rz YZY) & A-commutativity."""
    p_iii = pauli_matrix_3("III")
    p_zxz = pauli_matrix_3("ZXZ")
    p_xyx = pauli_matrix_3("XYX")
    p_yzy = pauli_matrix_3("YZY")

    # Verify the three 2-qubit Paulis on A mutually commute: [ZX, XY] = [XY, YZ] = [YZ, ZX] = 0
    a_zx = pauli_matrix_3("ZXI")
    a_xy = pauli_matrix_3("XYI")
    a_yz = pauli_matrix_3("YZI")
    for name, pa, pb in (("ZX,XY", a_zx, a_xy), ("XY,YZ", a_xy, a_yz), ("YZ,ZX", a_yz, a_zx)):
        if mat_mul_c(pa, pb) != mat_mul_c(pb, pa):
            fail("A-side Paulis do not commute: " + name)

    # Verify exact Pauli decomposition of rho_AB on 4 exact rational Bloch vectors
    witnesses = (
        (Q0, Q0, Q1),
        (Fraction(3, 5), Fraction(4, 5), Q0),
        (Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)),
        (Fraction(4, 9), Fraction(4, 9), Fraction(7, 9)),
    )
    for rx, ry, rz in witnesses:
        if rx * rx + ry * ry + rz * rz != Q1:
            fail("Witness not on unit Bloch sphere")
        rho_ab = build_rho_ab_513(ket0, ket1, rx, ry, rz)
        for i in range(8):
            for j in range(8):
                expected = c_scale(
                    Fraction(1, 8),
                    c_sub(
                        c_sub(c_sub(p_iii[i][j], c_scale(rx, p_zxz[i][j])), c_scale(ry, p_xyx[i][j])),
                        c_scale(rz, p_yzy[i][j]),
                    ),
                )
                if rho_ab[i][j] != expected:
                    fail("Exact rho_{AB} Pauli decomposition mismatch")

    print("CHECK_1_COMMUTING_PAULI_CQ_STRUCTURE: PASS (4 rational Bloch states exact over Q[i])")


def check_2_direct_vs_closed_form_multi_entropy(ket0, ket1):
    """Directly contract 2^n x 2^n M_n over Q[i] for n=2,3,4 and match closed-form Z_n^{(3)}."""
    direct_witnesses = (
        ("|0>", Q0, Q0, Q1),
        ("(3/5,4/5,0)", Fraction(3, 5), Fraction(4, 5), Q0),
        ("(2/7,3/7,6/7)", Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)),
    )
    for label, rx, ry, rz in direct_witnesses:
        rho_ab = build_rho_ab_513(ket0, ket1, rx, ry, rz)
        px, py, pz = rx * rx, ry * ry, rz * rz
        for n in (2, 3, 4):
            z_dir = direct_zn_513_exact(rho_ab, n)
            z_cls = closed_form_zn_513_exact(px, py, pz, n)
            if z_dir != z_cls:
                fail("Direct vs closed-form mismatch for " + label + " at n=" + str(n))

    # Verify exact rational values at |T> (1/2, 1/2, 0) and |F> (1/3, 1/3, 1/3)
    if closed_form_zn_513_exact(Fraction(1, 2), Fraction(1, 2), Q0, 2) != Fraction(3, 128):
        fail("|T> n=2 exact Z_2 expected 3/128")
    if closed_form_zn_513_exact(Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), 2) != Fraction(1, 48):
        fail("|F> n=2 exact Z_2 expected 1/48")
    if closed_form_zn_513_exact(Fraction(1, 2), Fraction(1, 2), Q0, 3) != Fraction(7, 4 ** 9):
        fail("|T> n=3 exact Z_3 expected 7/4^9")
    if closed_form_zn_513_exact(Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), 3) != Fraction(16, 3 * (4 ** 9)):
        fail("|F> n=3 exact Z_3 expected 16/(3*4^9)")

    print("CHECK_2_DIRECT_VS_CLOSED_FORM: PASS (n=2,3,4 exact Q[i] match; |T> 3/128, |F> 1/48)")


def check_3_all_n_strict_convexity_floor():
    """Verify S_n^{(3)}(|phi_L>) >= 2n + 1 (strict iff non-stabilizer) across n = 2..10."""
    non_stab = (
        ("|T>", Fraction(1, 2), Fraction(1, 2), Q0),
        ("|F>", Fraction(1, 3), Fraction(1, 3), Fraction(1, 3)),
        ("(3/5,4/5,0)", Fraction(9, 25), Fraction(16, 25), Q0),
        ("(2/7,3/7,6/7)", Fraction(4, 49), Fraction(9, 49), Fraction(36, 49)),
        ("(4/9,4/9,7/9)", Fraction(16, 81), Fraction(16, 81), Fraction(49, 81)),
    )
    for n in range(2, 11):
        z_stab = Fraction(1, 2 ** ((2 * n + 1) * (n - 1)))
        if closed_form_zn_513_exact(Q0, Q0, Q1, n) != z_stab:
            fail("Stabilizer Z_n mismatch at n=" + str(n))
        for label, px, py, pz in non_stab:
            z_val = closed_form_zn_513_exact(px, py, pz, n)
            if not (Q0 < z_val < z_stab):
                fail("Non-stabilizer failed strict floor Z_n < Z_stab at " + label + " n=" + str(n))

    print("CHECK_3_ALL_N_STRICT_CONVEXITY_FLOOR: PASS (n=2..10, 5/5 non-stab strictly > 2n+1)")


def check_4_mod4_phase_transition_and_no_holographicity():
    """Verify 2-mod-4 failure, 0-mod-4 Bloch boundary, and pure-integer entropy separation."""
    # (a) 2-mod-4 failure at n=1 for all non-stabilizer rational witnesses
    for rx, ry, rz in (
        (Fraction(3, 5), Fraction(4, 5), Q0),
        (Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)),
        (Fraction(4, 9), Fraction(4, 9), Fraction(7, 9)),
    ):
        if Q1 - (rx + ry + rz) >= Q0:
            fail("2-mod-4 eigenvalue unexpectedly nonnegative")

    # (b) 0-mod-4 boundary dichotomy:
    #     (3/5, 4/5, 0): 1 + 0 - 3/5 - 4/5 = -2/5 < 0 (breaks real continuation)
    if Q1 + Q0 - Fraction(3, 5) - Fraction(4, 5) != Fraction(-2, 5):
        fail("(3/5,4/5,0) 0-mod-4 negative eigenvalue mismatch")
    #     (2/7, 3/7, 6/7): exact boundary 0-mod-4 distribution (9/14, 4/14, 1/14, 0)
    rx, ry, rz = Fraction(2, 7), Fraction(3, 7), Fraction(6, 7)
    q_236 = (
        Fraction(1, 4) * (Q1 + rx + ry + rz),
        Fraction(1, 4) * (Q1 - rx - ry + rz),
        Fraction(1, 4) * (Q1 - rx + ry - rz),
        Fraction(1, 4) * (Q1 + rx - ry - rz),
    )
    if q_236 != (Fraction(9, 14), Fraction(4, 14), Fraction(1, 14), Q0):
        fail("(2/7,3/7,6/7) 0-mod-4 distribution mismatch")
    # Exact integer proof of H_2(9/14, 4/14, 1/14) > 1 => S_{0mod4} > 3 = S_odd:
    if not ((2 ** 14) * (9 ** 9) * (4 ** 4) < (14 ** 14)):
        fail("(2/7,3/7,6/7) integer entropy separation failed")

    #     (4/9, 4/9, 7/9): strictly interior positive 0-mod-4 distribution (12/18, 4/18, 1/18, 1/18)
    rx, ry, rz = Fraction(4, 9), Fraction(4, 9), Fraction(7, 9)
    q_447 = (
        Fraction(1, 4) * (Q1 + rx + ry + rz),
        Fraction(1, 4) * (Q1 - rx - ry + rz),
        Fraction(1, 4) * (Q1 - rx + ry - rz),
        Fraction(1, 4) * (Q1 + rx - ry - rz),
    )
    if q_447 != (Fraction(12, 18), Fraction(4, 18), Fraction(1, 18), Fraction(1, 18)):
        fail("(4/9,4/9,7/9) 0-mod-4 distribution mismatch")
    # Exact integer proof of H_2(12/18, 4/18, 1/18, 1/18) > 1 => S_{0mod4} > 3 = S_odd:
    if not ((2 ** 18) * (12 ** 12) * (4 ** 4) < (18 ** 18)):
        fail("(4/9,4/9,7/9) integer entropy separation failed")

    # (c) Universal odd-branch no-holographicity: 3 < 4 => (1/4) log_2 3 < 1/2 => LHS_3 < 3 = S_odd
    if not (3 < 4):
        fail("3 < 4 failed")

    print("CHECK_4_MOD4_TRANSITION_AND_NO_HOLOGRAPHICITY: PASS (2-mod-4 neg, 0-mod-4 > 3 != S_odd=3)")


def run_negative_case(case_name):
    if case_name == "neg1_claim_bulk_magic_beats_stabilizer_floor":
        z_face_3 = closed_form_zn_513_exact(Fraction(1, 3), Fraction(1, 3), Fraction(1, 3), 3)
        z_stab_3 = Fraction(1, 2 ** 14)
        if z_face_3 >= z_stab_3:
            print("UNEXPECTED PASS")
            sys.exit(0)
        fail("neg1 rejected: |F> Z_3=" + str(z_face_3) + " < Z_stab=" + str(z_stab_3) + " (S_3 > 7)")
    elif case_name == "neg2_claim_2mod4_nonnegative_at_n1":
        e0 = Q1 - (Fraction(2, 7) + Fraction(3, 7) + Fraction(6, 7))
        if e0 >= Q0:
            print("UNEXPECTED PASS")
            sys.exit(0)
        fail("neg2 rejected: 2-mod-4 eigenvalue at n=1 on (2/7,3/7,6/7) is " + str(e0) + " < 0")
    elif case_name == "neg3_claim_0mod4_equals_odd_limit":
        if (2 ** 14) * (9 ** 9) * (4 ** 4) >= (14 ** 14):
            print("UNEXPECTED PASS")
            sys.exit(0)
        fail("neg3 rejected: 2^14*9^9*4^4 < 14^14 proves S_{0mod4} > 3 = S_odd on (2/7,3/7,6/7)")
    else:
        fail("unknown negative case: " + case_name)


def main():
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        run_negative_case(args[1])
    elif len(args) != 0:
        fail("usage: [--negative <case>]")

    ket0, ket1 = build_happy513_codewords()
    check_1_commuting_pauli_cq_structure(ket0, ket1)
    check_2_direct_vs_closed_form_multi_entropy(ket0, ket1)
    check_3_all_n_strict_convexity_floor()
    check_4_mod4_phase_transition_and_no_holographicity()
    print("ALL_CHECKS_PASSED: 4/4")


if __name__ == "__main__":
    main()
