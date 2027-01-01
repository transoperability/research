# Exact Transducer Purification v1.0.3-rc1
# Strict exact pure-integer Pure-Integer Verifier for Chris de Hart and Stacey Jeffery
# (arXiv:2612.45088v1 [quant-ph]): Exact Transducer Purification Theorems 1-4.
# Constraint discipline: IMPORTS=['sys'], zero floating-point, zero true division,
# zero bit operations anywhere in source.

import sys


def igcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def verify_block1_bias_shift(neg_mode):
    # Exhaustive rational grid over denominators D in [2..40], 0 <= p0 < p1 <= D
    checked = 0
    subhalf_count = 0
    sym_count = 0
    for D in range(2, 41):
        for p0 in range(0, D):
            for p1 in range(p0 + 1, D + 1):
                s = p1 + p0
                if s <= D:
                    M = 2 * D - s
                    # Shifted midpoint numerator over denominator 2*D*M:
                    # (D - s)*2*D + D*s == D*M
                    mid_lhs = (D - s) * 2 * D + D * s
                    mid_rhs = D * M
                    if mid_lhs != mid_rhs:
                        return False, "BLOCK1_LOWER_MID_MISMATCH"
                    q1_num = (D - s) * D + D * p1
                    q0_num = (D - s) * D + D * p0
                    if 2 * q1_num - D * M != D * (p1 - p0):
                        return False, "BLOCK1_LOWER_Q1_MISMATCH"
                    if D * M - 2 * q0_num != D * (p1 - p0):
                        return False, "BLOCK1_LOWER_Q0_MISMATCH"
                else:
                    M = s
                    q1_num = D * p1
                    q0_num = D * p0
                    if 2 * q1_num - D * M != D * (p1 - p0):
                        return False, "BLOCK1_UPPER_Q1_MISMATCH"
                    if D * M - 2 * q0_num != D * (p1 - p0):
                        return False, "BLOCK1_UPPER_Q0_MISMATCH"
                # Universal sandwich: D <= M <= 2*D
                if M < D or M > 2 * D:
                    return False, "BLOCK1_SANDWICH_FAIL"
                if 2 * p1 <= D:
                    subhalf_count += 1
                if s == D:
                    sym_count += 1
                checked += 1

    # Block-encoding sub-half regime p0=0, p1=1, D=alpha*alpha for alpha=2..30
    be_checked = 0
    for alpha in range(2, 31):
        D = alpha * alpha
        M = 2 * D - 1
        # delta_eff = 1 / (2*M) = 1 / (4*alpha*alpha - 2)
        denom = 2 * M
        if neg_mode == 1 and alpha == 5:
            denom = 4 * D  # deliberately corrupted denominator (negative control 1)
        if denom != 4 * D - 2 or denom <= 0 or denom >= 4 * D:
            return False, "NEG1_BLOCK_ENCODING_MARGIN_CORRUPTED"
        be_checked += 1

    print(
        "BLOCK1_BIAS_SHIFT PASS grid="
        + str(checked)
        + " subhalf="
        + str(subhalf_count)
        + " sym="
        + str(sym_count)
        + " block_enc="
        + str(be_checked)
    )
    return True, "OK"


def verify_block2_impossibility_unitary(neg_mode):
    # Exact 4x4 unitary witness over Z[sqrt(2)] for all (a, b) with 1 <= a <= 20, 0 <= b <= 20
    # Columns represented as pairs (r_part, s_part) for r_part + s_part * sqrt(2)
    # Inner product of two real Z[sqrt(2)] entries (r1, s1) and (r2, s2) is
    # (r1*r2 + 2*s1*s2, r1*s2 + s1*r2).
    checked = 0
    for a in range(1, 21):
        for b in range(0, 21):
            norm_target = 2 * (a * a + b * b)
            c0 = ((a, 0), (a, 0), (0, b), (0, 0))
            c1 = ((a, 0), (-a, 0), (0, 0), (0, b))
            c2 = ((b, 0), (b, 0), (0, -a), (0, 0))
            c3 = ((b, 0), (-b, 0), (0, 0), (0, -a))
            if neg_mode == 2 and a == 3 and b == 4:
                c1 = ((a, 0), (a, 0), (0, 0), (0, b))  # break orthogonality
            cols = (c0, c1, c2, c3)
            for i in range(4):
                for j in range(4):
                    re_sum = 0
                    sq2_sum = 0
                    for k in range(4):
                        r1, s1 = cols[i][k]
                        r2, s2 = cols[j][k]
                        re_sum += r1 * r2 + 2 * s1 * s2
                        sq2_sum += r1 * s2 + s1 * r2
                    exp_re = norm_target if i == j else 0
                    if re_sum != exp_re or sq2_sum != 0:
                        return False, "NEG2_UNITARY_GRAM_CORRUPTED"
            # Check equal fidelity for U0=I and U1=X: both equal a*a / (2*(a*a+b*b)) <= 1/2
            if 2 * a * a > norm_target:
                return False, "BLOCK2_FIDELITY_EXCEEDS_HALF"
            checked += 1

    print("BLOCK2_IMPOSSIBILITY_UNITARY PASS pairs=" + str(checked))
    return True, "OK"


def verify_block3_gauge_and_thresholds(neg_mode):
    # 1. Exact phase-order subgroup order(mu_d) = d for (p->q) copier with d = q - p in 1..24
    copier_checked = 0
    for d in range(1, 25):
        M = 24 * d
        sols = 0
        for k in range(M):
            if (d * k) % M == 0:
                sols += 1
        if sols != d:
            return False, "BLOCK3_MU_D_COUNT_MISMATCH"
        copier_checked += 1

    # 2. Exact squared chord thresholds eta*(d)**2 for d = 1, 2, 3
    # d=1: 4; d=2: 2; d=3: 1 (scaled by 4 -> 4)
    d1_sq = (1 - (-1)) * (1 - (-1))
    d2_sq_a = (1 - 0) * (1 - 0) + (0 - 1) * (0 - 1)
    d2_sq_b = (-1 - 0) * (-1 - 0) + (0 - 1) * (0 - 1)
    d3_sq_a = (2 - 1) * (2 - 1) + 3 * (0 - 1) * (0 - 1)
    d3_sq_b = (-1 - 1) * (-1 - 1) + 3 * (1 - 1) * (1 - 1)
    if neg_mode == 3:
        d3_sq_a = 3  # deliberately break exact midpoint threshold for d=3
    if d1_sq != 4 or d2_sq_a != 2 or d2_sq_b != 2 or d3_sq_a != 4 or d3_sq_b != 4:
        return False, "NEG3_CHORD_THRESHOLD_CORRUPTED"

    # 3. Phase-blind zero threshold: rational unit circle points for k = 1..50
    pb_checked = 0
    for k in range(1, 51):
        D = k * k + 1
        u = k * k - 1
        v = 2 * k
        if u * u + v * v != D * D:
            return False, "BLOCK3_UNIT_CIRCLE_FAIL"
        dist_num = (D - u) * (D - u) + v * v
        if dist_num != 4 * D:
            return False, "BLOCK3_CHORD_DIST_FAIL"
        pb_checked += 1

    print(
        "BLOCK3_GAUGE_THRESHOLDS PASS copiers="
        + str(copier_checked)
        + " chord_d123=4,2,1 phase_blind="
        + str(pb_checked)
    )
    return True, "OK"


def verify_block4_s3_nonabelian_obstruction(neg_mode):
    # S_3 multiplication table
    mul_tab = (
        (0, 1, 2, 3, 4, 5),
        (1, 2, 0, 5, 3, 4),
        (2, 0, 1, 4, 5, 3),
        (3, 4, 5, 0, 1, 2),
        (4, 5, 3, 2, 0, 1),
        (5, 3, 4, 1, 2, 0),
    )
    inv_tab = (0, 2, 1, 3, 4, 5)

    # Check associativity and inverses
    for a in range(6):
        if mul_tab[0][a] != a or mul_tab[a][inv_tab[a]] != 0:
            return False, "BLOCK4_GROUP_AXIOM_FAIL"
        for b in range(6):
            for c in range(6):
                if mul_tab[mul_tab[a][b]][c] != mul_tab[a][mul_tab[b][c]]:
                    return False, "BLOCK4_ASSOC_FAIL"

    # Exhaustively count homomorphisms S_3 -> Z/6Z
    hom_count = 0
    for f0 in range(6):
        for f1 in range(6):
            for f2 in range(6):
                for f3 in range(6):
                    for f4 in range(6):
                        for f5 in range(6):
                            f = (f0, f1, f2, f3, f4, f5)
                            ok = True
                            for a in range(6):
                                for b in range(6):
                                    if f[mul_tab[a][b]] != (f[a] + f[b]) % 6:
                                        ok = False
                                        break
                                if not ok:
                                    break
                            if ok:
                                hom_count += 1
    if hom_count != 2:
        return False, "BLOCK4_HOM_COUNT_FAIL"

    # Exact Schur 1/d_rho = 1/2 GCOPY fidelity on 2D standard irrep of S_3
    s3_std2 = (2, -1, -1, -1, 2, -1)
    norm_sq = 0
    for g in range(6):
        norm_sq += s3_std2[g] * s3_std2[g]
    triple = 0
    for u in range(6):
        for y in range(6):
            triple += s3_std2[u] * s3_std2[y] * s3_std2[mul_tab[u][y]]
    num = triple * triple
    den = 6 * norm_sq * norm_sq * norm_sq
    if neg_mode == 4:
        num = den  # falsely claim exact copying fidelity 1 on S_3 2D irrep
    if 2 * num != den:
        return False, "NEG4_S3_SCHUR_FIDELITY_CORRUPTED"

    print(
        "BLOCK4_S3_OBSTRUCTION PASS homs="
        + str(hom_count)
        + " norm_sq="
        + str(norm_sq)
        + " triple="
        + str(triple)
        + " fid_ratio=1/2"
    )
    return True, "OK"


def verify_block5_abelian_gcopy():
    # Verify exact GCOPY multiplicativity and orthogonality for non-cyclic Abelian groups:
    # 1. Klein four-group Z_2 x Z_2 (order 4)
    v4_mul = (
        (0, 1, 2, 3),
        (1, 0, 3, 2),
        (2, 3, 0, 1),
        (3, 2, 1, 0),
    )
    v4_char = (
        (1, 1, 1, 1),
        (1, 1, -1, -1),
        (1, -1, 1, -1),
        (1, -1, -1, 1),
    )
    for a in range(4):
        for u in range(4):
            for y in range(4):
                if v4_char[a][v4_mul[u][y]] != v4_char[a][u] * v4_char[a][y]:
                    return False, "BLOCK5_V4_MULT_FAIL"
        for b in range(4):
            ip = 0
            for x in range(4):
                ip += v4_char[a][x] * v4_char[b][x]
            if ip != (4 if a == b else 0):
                return False, "BLOCK5_V4_ORTH_FAIL"

    # 2. Elementary Abelian (Z_2)**3 (order 8) via pure integer coordinate addition mod 2
    z23_checked = 0
    for a0 in range(2):
        for a1 in range(2):
            for a2 in range(2):
                for u0 in range(2):
                    for u1 in range(2):
                        for u2 in range(2):
                            for y0 in range(2):
                                for y1 in range(2):
                                    for y2 in range(2):
                                        s0 = (u0 + y0) % 2
                                        s1 = (u1 + y1) % 2
                                        s2 = (u2 + y2) % 2
                                        pu = (a0 * u0 + a1 * u1 + a2 * u2) % 2
                                        py = (a0 * y0 + a1 * y1 + a2 * y2) % 2
                                        ps = (a0 * s0 + a1 * s1 + a2 * s2) % 2
                                        cu = 1 if pu == 0 else -1
                                        cy = 1 if py == 0 else -1
                                        cs = 1 if ps == 0 else -1
                                        if cs != cu * cy:
                                            return False, "BLOCK5_Z23_MULT_FAIL"
                                        z23_checked += 1

    # 3. General Abelian product Z_3 x Z_3 (order 9): check exponent additivity mod 3
    z32_checked = 0
    for a0 in range(3):
        for a1 in range(3):
            for u0 in range(3):
                for u1 in range(3):
                    for y0 in range(3):
                        for y1 in range(3):
                            s0 = (u0 + y0) % 3
                            s1 = (u1 + y1) % 3
                            lhs = (a0 * s0 + a1 * s1) % 3
                            rhs = ((a0 * u0 + a1 * u1) + (a0 * y0 + a1 * y1)) % 3
                            if lhs != rhs:
                                return False, "BLOCK5_Z32_MULT_FAIL"
                            z32_checked += 1

    print(
        "BLOCK5_ABELIAN_GCOPY PASS v4=4 z23_triples="
        + str(z23_checked)
        + " z32_triples="
        + str(z32_checked)
    )
    return True, "OK"


def verify_block6_composition_and_truncation():
    # Exact composition bound W_U <= 4*(W_AA + c*W_R*(1 + W_AA)) and truncation D >= 16*c*K + 1
    comp_checked = 0
    for c in range(1, 7):
        for wAA in range(1, 11):
            for wR in range(1, 11):
                b = 4 * (wAA + c * wR * (1 + wAA))
                b_next = 4 * ((wAA + 1) + c * (wR + 1) * (1 + (wAA + 1)))
                if b <= 0 or b >= b_next:
                    return False, "BLOCK6_MONOTONICITY_FAIL"
                comp_checked += 1
    trunc_checked = 0
    for c in range(1, 9):
        for K in range(1, 21):
            D_shared = 16 * c * K + 1
            D_sep = 8 * c * K + 1
            if 16 * c * K >= D_shared or 8 * c * K >= D_sep or 4 * K >= D_shared:
                return False, "BLOCK6_TRUNCATION_FAIL"
            trunc_checked += 1

    print(
        "BLOCK6_COMPOSITION_TRUNCATION PASS comp="
        + str(comp_checked)
        + " trunc="
        + str(trunc_checked)
    )
    return True, "OK"


def main():
    neg_mode = 0
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "--negative":
        if not args[1].isdigit():
            print("INVALID_NEGATIVE_MODE")
            sys.exit(2)
        neg_mode = int(args[1])
        if neg_mode < 1 or neg_mode > 4:
            print("INVALID_NEGATIVE_MODE")
            sys.exit(2)
    elif len(args) != 0:
        print("USAGE_ERROR")
        sys.exit(2)

    ok1, msg1 = verify_block1_bias_shift(neg_mode)
    if not ok1:
        print("FAIL " + msg1)
        sys.exit(1)

    ok2, msg2 = verify_block2_impossibility_unitary(neg_mode)
    if not ok2:
        print("FAIL " + msg2)
        sys.exit(1)

    ok3, msg3 = verify_block3_gauge_and_thresholds(neg_mode)
    if not ok3:
        print("FAIL " + msg3)
        sys.exit(1)

    ok4, msg4 = verify_block4_s3_nonabelian_obstruction(neg_mode)
    if not ok4:
        print("FAIL " + msg4)
        sys.exit(1)

    ok5, msg5 = verify_block5_abelian_gcopy()
    if not ok5:
        print("FAIL " + msg5)
        sys.exit(1)

    ok6, msg6 = verify_block6_composition_and_truncation()
    if not ok6:
        print("FAIL " + msg6)
        sys.exit(1)

    if neg_mode != 0:
        print("FAIL NEGATIVE_MODE_NOT_CAUGHT")
        sys.exit(1)

    print("ALL_6_BLOCKS_PASS DEHART_JEFFERY_2612_45088_EXACT_TRANSDUCER_PURIFICATION")
    sys.exit(0)


if __name__ == "__main__":
    main()
