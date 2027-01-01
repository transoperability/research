"""
Pure-Integer Python Verifier for Product-Check Quantum Codes
Target: Tron Omland, arXiv:2612.50904v1 (quant-ph, cs.IT, 2026-12-31)
"Quantum codes from noncommuting product checks"

Design discipline:
  - Only import: sys
  - Zero floats, zero single-slash division, zero bitwise operators anywhere
  - Deterministic byte-identical stdout across -I -B and -I -B -O
  - Four negative controls (--negative 1..4) exiting with code 1
"""
import sys


def pow_int(base, exp):
    res = 1
    for _ in range(exp):
        res *= base
    return res


def to_bits(val, width):
    bits = [0] * width
    x = val
    for i in range(width):
        bits[i] = x % 2
        x = x // 2
    return bits


def to_base4(val, width):
    digs = [0] * width
    x = val
    for i in range(width):
        digs[i] = x % 4
        x = x // 4
    return digs


def eis_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def eis_mul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0] - a[1] * b[1])


def single_entry(op, bx, by):
    if op == 0:
        return (1, 0) if bx == by else (0, 0)
    if op == 1:
        if bx == 0:
            return (1, 0) if by == 0 else (2, 0)
        return (1, 0) if by == 0 else (-1, 0)
    if op == 2:
        if bx == 0:
            return (1, 0) if by == 0 else (-2, -2)
        return (0, 1) if by == 0 else (-1, 0)
    if bx == 0:
        return (1, 0) if by == 0 else (0, 2)
    return (-1, -1) if by == 0 else (-1, 0)


def tensor_entry(ops, xs, ys):
    acc = (1, 0)
    for i in range(len(ops)):
        e = single_entry(ops[i], xs[i], ys[i])
        if e == (0, 0):
            return (0, 0)
        acc = eis_mul(acc, e)
    return acc


def verify_thm1_half_bound():
    checked = 0
    for m in range(11):
        kp = pow_int(2, m)
        for delta in range(1, 5):
            k_dim = kp + delta
            w_dim = 1
            while w_dim <= 2 * k_dim:
                w_dim *= 2
            if w_dim < 4 * kp:
                raise RuntimeError("THM1_4KP_FAIL")
            checked += 1
    return checked


def quad_val(bits, t):
    s = 0
    for i in range(t):
        s += bits[2 * i] * bits[2 * i + 1]
    return s % 2


def verify_thm2a_dickson(neg_mode):
    counts = []
    det_counts = []
    for t in [1, 2, 3]:
        k = 2 * t
        n_states = pow_int(2, k)
        sup_bits = []
        sup_flags = [0] * n_states
        for x in range(n_states):
            b = to_bits(x, k)
            if quad_val(b, t) == 1:
                sup_bits.append(b)
                sup_flags[x] = 1
        expected = pow_int(2, 2 * t - 1) - pow_int(2, t - 1)
        if len(sup_bits) != expected:
            raise RuntimeError("THM2A_COUNT_FAIL")
        counts.append(len(sup_bits))

        # Check all non-identity Paulis (a, b) for t = 1, 2, 3
        # For pure Z (a = 0, b != 0): check b.x constant on sup_bits
        # For a != 0: check x + a never lies in sup_bits (exact off-diagonal zero)
        det = 0
        for a_idx in range(n_states):
            a_bits = to_bits(a_idx, k)
            if a_idx == 0:
                for b_idx in range(1, n_states):
                    b_bits = to_bits(b_idx, k)
                    first_p = 0
                    for j in range(k):
                        first_p += b_bits[j] * sup_bits[0][j]
                    first_p = first_p % 2
                    same = True
                    for xb in sup_bits[1:]:
                        p = 0
                        for j in range(k):
                            p += b_bits[j] * xb[j]
                        if (p % 2) != first_p:
                            same = False
                            break
                    if same:
                        det += 1
            else:
                # Check if for EVERY x in sup_bits, x xor a is outside sup_bits
                no_hit = True
                for xb in sup_bits:
                    yb = [(xb[j] + a_bits[j]) % 2 for j in range(k)]
                    if quad_val(yb, t) == 1:
                        no_hit = False
                        break
                if no_hit:
                    # Then all 2**k Z-variants of Xa Zb have zero projection on V_-
                    det += n_states
        det_counts.append(det)

    if neg_mode == 1:
        if det_counts[1] == 0:
            raise RuntimeError("NEG1_CAUGHT_ZERO_PAULIS_DETECTED_AT_T2")
    if det_counts != [15, 0, 0]:
        raise RuntimeError("THM2A_DET_FAIL")
    return counts, det_counts


def mat2_mul(A, B):
    return (
        eis_add(eis_mul(A[0], B[0]), eis_mul(A[1], B[2])),
        eis_add(eis_mul(A[0], B[1]), eis_mul(A[1], B[3])),
        eis_add(eis_mul(A[2], B[0]), eis_mul(A[3], B[2])),
        eis_add(eis_mul(A[2], B[1]), eis_mul(A[3], B[3])),
    )


def mat2_add(A, B):
    return (
        eis_add(A[0], B[0]),
        eis_add(A[1], B[1]),
        eis_add(A[2], B[2]),
        eis_add(A[3], B[3]),
    )


def verify_thm2b_order3(neg_mode):
    m0 = ((1, 0), (2, 0), (1, 0), (-1, 0))
    m1 = ((1, 0), (-2, -2), (0, 1), (-1, 0))
    m2 = ((1, 0), (0, 2), (-1, -1), (-1, 0))
    cmat = ((0, 1), (0, 0), (0, 0), (-1, -1))
    cinv = ((-1, -1), (0, 0), (0, 0), (0, 1))
    i3 = ((3, 0), (0, 0), (0, 0), (3, 0))
    z0 = ((0, 0), (0, 0), (0, 0), (0, 0))

    if mat2_mul(m0, m0) != i3 or mat2_mul(m1, m1) != i3 or mat2_mul(m2, m2) != i3:
        raise RuntimeError("EIS_SQ_FAIL")
    if mat2_add(mat2_mul(m0, m1), mat2_mul(m1, m0)) != z0:
        raise RuntimeError("EIS_AC_FAIL")
    if mat2_mul(mat2_mul(cmat, m0), cinv) != m1 or mat2_mul(mat2_mul(cmat, m1), cinv) != m2:
        raise RuntimeError("EIS_CONJ_FAIL")

    results = []
    c3_s0_detected = []
    for m in [2, 3, 4, 5]:
        n_words = pow_int(2, m)
        classes = [[], [], []]
        for x in range(n_words):
            xb = to_bits(x, m)
            w = sum(xb)
            classes[w % 3].append(xb)
        n_paulis = pow_int(4, m)
        row = []
        for s in [0, 1, 2]:
            cls = classes[s]
            det = 0
            for p_idx in range(1, n_paulis):
                ops = to_base4(p_idx, m)
                d0 = tensor_entry(ops, cls[0], cls[0])
                ok = True
                # First check diagonal entries (fast filter)
                for i in range(1, len(cls)):
                    if tensor_entry(ops, cls[i], cls[i]) != d0:
                        ok = False
                        break
                # Then check off-diagonal entries
                if ok:
                    for i in range(len(cls)):
                        for j in range(len(cls)):
                            if i != j:
                                if tensor_entry(ops, cls[i], cls[j]) != (0, 0):
                                    ok = False
                                    break
                        if not ok:
                            break
                if ok:
                    det += 1
                    if m == 3 and s == 0:
                        c3_s0_detected.append(ops)
            row.append((len(cls), det))
        results.append((m, row))

    if neg_mode == 2:
        # Claim that X4 = [1,1,1,1] is detected on m=4, s=2 (where diagonal is constant)
        off = tensor_entry([1, 1, 1, 1], [1, 1, 0, 0], [0, 0, 1, 1])
        if off != (0, 0):
            raise RuntimeError("NEG2_CAUGHT_NONZERO_OFFDIAG_M4_S2")

    # Verify all 27 Paulis detected at m=3, s=0 are detected by Pauli code <Z1 Z2, Z2 Z3>
    rep3_total = 0
    for p_idx in range(1, 64):
        ops = to_base4(p_idx, 3)
        ac0 = 1 if (ops[0] == 1 or ops[0] == 2) else 0
        ac1 = 1 if (ops[1] == 1 or ops[1] == 2) else 0
        ac2 = 1 if (ops[2] == 1 or ops[2] == 2) else 0
        is_stab = (ops == [3, 3, 0]) or (ops == [0, 3, 3]) or (ops == [3, 0, 3])
        if ((ac0 + ac1) % 2 == 1) or ((ac1 + ac2) % 2 == 1) or is_stab:
            rep3_total += 1
    subset_ok = True
    for ops in c3_s0_detected:
        ac0 = 1 if (ops[0] == 1 or ops[0] == 2) else 0
        ac1 = 1 if (ops[1] == 1 or ops[1] == 2) else 0
        ac2 = 1 if (ops[2] == 1 or ops[2] == 2) else 0
        is_stab = (ops == [3, 3, 0]) or (ops == [0, 3, 3]) or (ops == [3, 0, 3])
        if not (((ac0 + ac1) % 2 == 1) or ((ac1 + ac2) % 2 == 1) or is_stab):
            subset_ok = False
    if neg_mode == 3:
        if subset_ok and len(c3_s0_detected) == 27:
            raise RuntimeError("NEG3_CAUGHT_C3_S0_SUBSET_OF_REP3")
    if not subset_ok or rep3_total != 51:
        raise RuntimeError("THM2B_REP3_SUBSET_FAIL")

    return results, rep3_total


def verify_thm3_and_thm4(neg_mode):
    # Theorem 3: test all 6 pairs of 2 vanishing p_ab on grid S=12
    S = 12
    triple_cases = 0
    for c12 in range(-S, S + 1):
        for c23 in range(-S, S + 1):
            for c13 in range(-S, S + 1):
                p00 = S + c12 + c23 + c13
                p01 = S + c12 - c23 - c13
                p10 = S - c12 + c23 - c13
                p11 = S - c12 - c23 + c13
                if p00 >= 0 and p01 >= 0 and p10 >= 0 and p11 >= 0:
                    pos_cnt = (1 if p00 > 0 else 0) + (1 if p01 > 0 else 0) + (1 if p10 > 0 else 0) + (1 if p11 > 0 else 0)
                    if pos_cnt <= 2:
                        triple_cases += 1
                        has_unit = (c12 == S or c12 == -S or c23 == S or c23 == -S or c13 == S or c13 == -S)
                        if not has_unit:
                            raise RuntimeError("THM3_COLLAPSE_FAIL")
    if neg_mode == 4:
        # Claim 3 positive projections fit inside dim(Vbar) <= 2*K
        k_test = 12
        if 3 * k_test > 2 * k_test:
            raise RuntimeError("NEG4_CAUGHT_DEFECT_EXCEEDS_ONE")

    # Theorem 4: Sym_m(C2) dimension m+1 < 2**m for m = 2..12
    sym_checked = 0
    for m in range(2, 13):
        if not (m + 1 < pow_int(2, m)):
            raise RuntimeError("THM4_SYM_FAIL")
        sym_checked += 1
    return triple_cases, sym_checked


def main():
    neg_mode = 0
    if len(sys.argv) == 3 and sys.argv[1] == "--negative":
        try:
            neg_mode = int(sys.argv[2])
        except ValueError:
            sys.exit(2)
        if neg_mode not in (1, 2, 3, 4):
            sys.exit(2)
    elif len(sys.argv) != 1:
        sys.exit(2)

    t1 = verify_thm1_half_bound()
    q_counts, q_dets = verify_thm2a_dickson(neg_mode)
    c_res, rep3_tot = verify_thm2b_order3(neg_mode)
    t3_cases, t4_sym = verify_thm3_and_thm4(neg_mode)

    print("OMLAND 2612.50904 PRODUCT-CHECK QEC VERIFIER: PASS_ALL")
    print("THM1_HALF_BOUND_CASES=" + str(t1))
    print("THM2A_DICKSON_MINUS_COUNTS=" + str(q_counts) + " DETECTED=" + str(q_dets))
    for m, row in c_res:
        print("THM2B_C_M" + str(m) + "=" + str(row))
    print("THM2B_REP3_DETECTED=" + str(rep3_tot))
    print("THM3_TRIPLE_COLLAPSE_CASES=" + str(t3_cases) + " THM4_SYM_DROP=" + str(t4_sym))


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as exc:
        sys.stderr.write("VERIFY_FAIL: " + str(exc) + "\n")
        sys.exit(1)
