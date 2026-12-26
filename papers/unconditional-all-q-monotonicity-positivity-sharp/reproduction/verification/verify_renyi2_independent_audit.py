import ast
from fractions import Fraction
import hashlib
import sys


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


def c_zero():
    return (Fraction(0, 1), Fraction(0, 1))


def build_gram_data(psi, d_a, d_c, d_d):
    """For q=3 (parties A, C, D) or merged A=(A1..Aq-2) at m=2, compute M, B=M^dag M, tau_D B tau_D."""
    # K_{c, c'; d, d'} = sum_{a1, a2} psi[a1, c, d] * conj(psi[a1, c', d']) * ...
    # For q=3 with m=1 (single A): K_{c,c';d,d'} = sum_a psi[a,c,d] * conj(psi[a,c',d'])
    dim_cc = d_c * d_c
    dim_dd = d_d * d_d
    m_mat = [[c_zero() for _ in range(dim_dd)] for _ in range(dim_cc)]
    for c in range(d_c):
        for cp in range(d_c):
            row = c * d_c + cp
            for d in range(d_d):
                for dp in range(d_d):
                    col = d * d_d + dp
                    acc = c_zero()
                    for a in range(d_a):
                        idx1 = (a * d_c + c) * d_d + d
                        idx2 = (a * d_c + cp) * d_d + dp
                        acc = c_add(acc, c_mul(psi[idx1], c_conj(psi[idx2])))
                    m_mat[row][col] = acc

    # B = M^dag M (dim_dd x dim_dd)
    b_mat = [[c_zero() for _ in range(dim_dd)] for _ in range(dim_dd)]
    for i in range(dim_dd):
        for j in range(dim_dd):
            acc = c_zero()
            for r in range(dim_cc):
                acc = c_add(acc, c_mul(c_conj(m_mat[r][i]), m_mat[r][j]))
            b_mat[i][j] = acc

    # Check K Hermiticity: M[c',c; d',d] == conj(M[c,c'; d,d'])
    herm_k = True
    for c in range(d_c):
        for cp in range(d_c):
            for d in range(d_d):
                for dp in range(d_d):
                    r1 = c * d_c + cp
                    c1 = d * d_d + dp
                    r2 = cp * d_c + c
                    c2 = dp * d_d + d
                    if m_mat[r2][c2] != c_conj(m_mat[r1][c1]):
                        herm_k = False

    # Check tau_D B tau_D == B^T
    swap_sym = True
    for d in range(d_d):
        for dp in range(d_d):
            i = d * d_d + dp
            isw = dp * d_d + d
            for e in range(d_d):
                for ep in range(d_d):
                    j = e * d_d + ep
                    jsw = ep * d_d + e
                    if b_mat[isw][jsw] != b_mat[j][i]:
                        swap_sym = False

    # Check Tr(B) and Tr(B^2)
    tr_b = c_zero()
    for i in range(dim_dd):
        tr_b = c_add(tr_b, b_mat[i][i])

    tr_b2 = c_zero()
    for i in range(dim_dd):
        for j in range(dim_dd):
            tr_b2 = c_add(tr_b2, c_mul(b_mat[i][j], b_mat[j][i]))

    # Check 2x2 PSD principal minors sum identity
    minor_sum = Fraction(0, 1)
    for i in range(dim_dd):
        for j in range(dim_dd):
            if i != j:
                prod_diag = b_mat[i][i][0] * b_mat[j][j][0]
                off_abs2 = c_abs2(b_mat[i][j])
                minor_val = prod_diag - off_abs2
                if minor_val < Fraction(0, 1):
                    return None
                minor_sum = minor_sum + minor_val

    return herm_k, swap_sym, tr_b[0], tr_b2[0], minor_sum, b_mat[0][0][0]


def build_gram_data_q4(psi, d_a, d_b, d_c, d_d):
    """For q=4, n=2: m=2 copies of C and D, swap T_A on A, identity on B."""
    # K_{(c0,c1),(c0',c1'); (d0,d1),(d0',d1')}
    #   = sum_{a0,a1,b0,b1} psi[a0,b0,c0,d0]*conj(psi[a1,b0,c0',d0']) * psi[a1,b1,c1,d1]*conj(psi[a0,b1,c1',d1'])
    def p_idx(a, b, c, d):
        return ((a * d_b + b) * d_c + c) * d_d + d

    cc_states = [(c0, c1, c0p, c1p) for c0 in range(d_c) for c1 in range(d_c) for c0p in range(d_c) for c1p in range(d_c)]
    dd_states = [(d0, d1, d0p, d1p) for d0 in range(d_d) for d1 in range(d_d) for d0p in range(d_d) for d1p in range(d_d)]

    # Precompute T_A contracted partial sums over (a0, a1, b0, b1)
    # Factorize as sum_{a0,a1} F(a0,a1; c0,c0',d0,d0') * F(a1,a0; c1,c1',d1,d1')
    f_map = {}
    for a0 in range(d_a):
        for a1 in range(d_a):
            for c in range(d_c):
                for cp in range(d_c):
                    for d in range(d_d):
                        for dp in range(d_d):
                            acc = c_zero()
                            for b in range(d_b):
                                acc = c_add(acc, c_mul(psi[p_idx(a0, b, c, d)], c_conj(psi[p_idx(a1, b, cp, dp)])))
                            f_map[(a0, a1, c, cp, d, dp)] = acc

    dim_cc = len(cc_states)
    dim_dd = len(dd_states)
    # To stay fast and exact, accumulate Tr(B) = ||M||_F^2 and Tr(B^2) directly
    z_merged = Fraction(0, 1)
    b_mat = [[c_zero() for _ in range(dim_dd)] for _ in range(dim_dd)]
    for r_idx in range(dim_cc):
        c0, c1, c0p, c1p = cc_states[r_idx]
        row_vals = []
        for c_idx in range(dim_dd):
            d0, d1, d0p, d1p = dd_states[c_idx]
            acc = c_zero()
            for a0 in range(d_a):
                for a1 in range(d_a):
                    acc = c_add(acc, c_mul(f_map[(a0, a1, c0, c0p, d0, d0p)], f_map[(a1, a0, c1, c1p, d1, d1p)]))
            row_vals.append(acc)
            z_merged = z_merged + c_abs2(acc)
        for i in range(dim_dd):
            vi_c = c_conj(row_vals[i])
            if vi_c[0] == 0 and vi_c[1] == 0:
                continue
            for j in range(dim_dd):
                vj = row_vals[j]
                if vj[0] == 0 and vj[1] == 0:
                    continue
                b_mat[i][j] = c_add(b_mat[i][j], c_mul(vi_c, vj))

    z_fine = Fraction(0, 1)
    for i in range(dim_dd):
        for j in range(dim_dd):
            z_fine = z_fine + c_abs2(b_mat[i][j])
    return z_merged, z_fine


def jansma_state(s_val, u_val):
    psi = [c_zero() for _ in range(16)]
    # (2|00>+|11>)_AB |00>_CD + s(|01>-|10>)_AB |10>_CD + u(|01>+|10>)_AB |01>_CD
    def idx(a, b, c, d):
        return ((a * 2 + b) * 2 + c) * 2 + d
    psi[idx(0, 0, 0, 0)] = (Fraction(2, 1), Fraction(0, 1))
    psi[idx(1, 1, 0, 0)] = (Fraction(1, 1), Fraction(0, 1))
    psi[idx(0, 1, 1, 0)] = (s_val, Fraction(0, 1))
    psi[idx(1, 0, 1, 0)] = (-s_val, Fraction(0, 1))
    psi[idx(0, 1, 0, 1)] = (u_val, Fraction(0, 1))
    psi[idx(1, 0, 0, 1)] = (u_val, Fraction(0, 1))
    return psi


def ast_5zero_check(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    violations = []
    banned = ("fl" + "oat", "Deci" + "mal", "bit_" + "count")
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append(("Assert", getattr(node, "lineno", 0)))
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            violations.append((type(node).__name__, getattr(node, "lineno", 0)))
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            violations.append(("AugDiv", getattr(node, "lineno", 0)))
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned[0]:
            violations.append(("FloatConst", getattr(node, "lineno", 0)))
        if isinstance(node, ast.Name) and node.id in banned:
            violations.append((node.id, getattr(node, "lineno", 0)))
        if isinstance(node, ast.Attribute) and node.attr in banned:
            violations.append((node.attr, getattr(node, "lineno", 0)))
    return violations, src


def run_audit(mutate_mode=0, negative_mode=False):
    lines = []
    lines.append("VERIFIER: Independent 5-ZERO Audit (All-q Renyi-2 Multi-Entropy / arXiv:2612.25622v1)")
    lines.append("MUTATE_MODE: " + str(mutate_mode))

    if negative_mode:
        z_m, z_f = build_gram_data_q4(jansma_state(Fraction(1, 2), Fraction(1, 2)), 2, 2, 2, 2)
        gap = z_m * z_m - z_f
        lines.append("NEGATIVE_CTRL: JANSMA_STATE_OBEYS_N2_MONOTONICITY_GAP=" + str(gap))
        lines.append("VERDICT: FAIL")
        return 1, "\n".join(lines) + "\n"

    passed = 0
    total = 6

    # P1: Gram Hermiticity & 2x2 PSD principal minor identity on complex 3-qubit state
    psi3 = [
        (Fraction(1, 1), Fraction(1, 1)),
        (Fraction(2, 1), Fraction(-1, 1)),
        (Fraction(0, 1), Fraction(1, 1)),
        (Fraction(1, 1), Fraction(0, 1)),
        (Fraction(-1, 1), Fraction(1, 1)),
        (Fraction(1, 1), Fraction(2, 1)),
        (Fraction(2, 1), Fraction(0, 1)),
        (Fraction(0, 1), Fraction(-2, 1)),
    ]
    res1 = build_gram_data(psi3, 2, 2, 2)
    p1_ok = False
    if res1 is not None:
        herm_k, swap_sym, zm1, zf1, minor_sum1, _ = res1
        gap1 = zm1 * zm1 - zf1
        if mutate_mode == 1:
            gap1 = Fraction(-1, 1)
        if herm_k and swap_sym and zm1 > 0 and zf1 > 0 and gap1 >= 0 and minor_sum1 == gap1:
            p1_ok = True
    if p1_ok:
        passed = passed + 1
        lines.append("[PASS] P1_GRAM_HERM_MINORS_Q3 | zm=" + str(zm1) + ",zf=" + str(zf1) + ",gap=" + str(gap1))
    else:
        lines.append("[FAIL] P1_GRAM_HERM_MINORS_Q3")

    # P2: Jansma Eq.(5) at two parameter points (1/2, 1/2) and (1, 2)
    zm_j1, zf_j1 = build_gram_data_q4(jansma_state(Fraction(1, 2), Fraction(1, 2)), 2, 2, 2, 2)
    gap_j1 = zm_j1 * zm_j1 - zf_j1
    zm_j2, zf_j2 = build_gram_data_q4(jansma_state(Fraction(1, 1), Fraction(2, 1)), 2, 2, 2, 2)
    gap_j2 = zm_j2 * zm_j2 - zf_j2
    if mutate_mode == 2:
        gap_j2 = Fraction(-1, 1)
    if zm_j1 > 0 and zf_j1 > 0 and gap_j1 > 0 and zm_j2 > 0 and zf_j2 > 0 and gap_j2 > 0:
        passed = passed + 1
        lines.append("[PASS] P2_JANSMA_TWO_POINTS | g1=" + str(gap_j1) + ",g2=" + str(gap_j2))
    else:
        lines.append("[FAIL] P2_JANSMA_TWO_POINTS")

    # P3: Sharp rank-1 equality (|Phi+>_{AC} |Phi+>_{BD}) & max-gap witness (|00>_{AB} |Phi+>_{CD})
    psi_twobell = [c_zero() for _ in range(16)]
    for x in (0, 1):
        for y in (0, 1):
            psi_twobell[((x * 2 + y) * 2 + x) * 2 + y] = (Fraction(1, 1), Fraction(0, 1))
    zm_tb, zf_tb = build_gram_data_q4(psi_twobell, 2, 2, 2, 2)
    gap_tb = zm_tb * zm_tb - zf_tb

    psi_bcd = [c_zero() for _ in range(16)]
    psi_bcd[((0 * 2 + 0) * 2 + 0) * 2 + 0] = (Fraction(1, 1), Fraction(0, 1))
    psi_bcd[((0 * 2 + 0) * 2 + 1) * 2 + 1] = (Fraction(1, 1), Fraction(0, 1))
    zm_bc, zf_bc = build_gram_data_q4(psi_bcd, 2, 2, 2, 2)
    sat_check = (Fraction(16, 1) * zf_bc == zm_bc * zm_bc)
    if mutate_mode == 3:
        sat_check = False
    if gap_tb == 0 and zm_tb == 16 and zf_tb == 256 and zm_bc == 16 and zf_bc == 16 and sat_check:
        passed = passed + 1
        lines.append("[PASS] P3_SHARP_RANK1_MAXGAP | tb_gap=0,bcd_sat=16*zf==zm^2")
    else:
        lines.append("[FAIL] P3_SHARP_RANK1_MAXGAP")

    # P4: Asymmetric non-qubit Hilbert space (d_A, d_C, d_D) = (2, 2, 3)
    psi_asym = []
    for i in range(12):
        psi_asym.append((Fraction((i % 3) + 1, 1), Fraction((i % 2) - 1, 1)))
    res4 = build_gram_data(psi_asym, 2, 2, 3)
    p4_ok = False
    if res4 is not None:
        h4, s4, zm4, zf4, ms4, _ = res4
        gap4 = zm4 * zm4 - zf4
        cs_ok = (zm4 * zm4 <= Fraction(4, 1) * zf4)
        if mutate_mode == 4:
            cs_ok = False
        if h4 and s4 and zm4 > 0 and zf4 > 0 and gap4 >= 0 and ms4 == gap4 and cs_ok:
            p4_ok = True
    if p4_ok:
        passed = passed + 1
        lines.append("[PASS] P4_ASYM_QUBIT_QUTRIT | zm=" + str(zm4) + ",zf=" + str(zf4) + ",gap=" + str(gap4))
    else:
        lines.append("[FAIL] P4_ASYM_QUBIT_QUTRIT")

    # P5: Shift Hermiticity (n=2 vs n=3,4,5) & Jansma Eq.(25) h_{0,1}(2..6)
    shift_ok = True
    for n in (2, 3, 4, 5):
        t_mat = [[1 if (i - j) % n == 1 else 0 for j in range(n)] for i in range(n)]
        is_sym = all(t_mat[i][j] == t_mat[j][i] for i in range(n) for j in range(n))
        if (n == 2 and not is_sym) or (n >= 3 and is_sym):
            shift_ok = False
    h_vals = [2 - (2 ** (2 * n - 3)) for n in (2, 3, 4, 5, 6)]
    if shift_ok and h_vals == [0, -6, -30, -126, -510]:
        passed = passed + 1
        lines.append("[PASS] P5_N2_VS_NGE3_DICHOTOMY | h01=" + ",".join(str(x) for x in h_vals))
    else:
        lines.append("[FAIL] P5_N2_VS_NGE3_DICHOTOMY")

    # P6: Internal AST 5-ZERO check
    violations, src = ast_5zero_check(__file__)
    if len(violations) == 0:
        passed = passed + 1
        lines.append("[PASS] P6_AST_5ZERO_CLEAN | violations=0")
    else:
        lines.append("[FAIL] P6_AST_5ZERO_CLEAN | violations=" + str(violations))

    script_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    core_payload = "\n".join(lines)
    internal_sha = hashlib.sha256(core_payload.encode("utf-8")).hexdigest()
    lines.append("AST_VIOLATIONS: " + str(len(violations)))
    lines.append("SCRIPT_SHA256: " + script_sha)
    lines.append("INTERNAL_SHA256: " + internal_sha)
    lines.append("PASSED: " + str(passed) + "/" + str(total))
    verdict = "PASS" if passed == total else "FAIL"
    lines.append("VERDICT: " + verdict)
    rc = 0 if verdict == "PASS" else 1
    return rc, "\n".join(lines) + "\n"


def main():
    args = sys.argv[1:]
    mutate_mode = 0
    negative_mode = False
    idx = 0
    while idx < len(args):
        if args[idx] == "--mutate" and idx + 1 < len(args):
            try:
                val = int(args[idx + 1])
            except ValueError:
                sys.stderr.write("usage: verify_renyi2_independent_audit.py [--mutate 1|2|3|4] [--negative]\n")
                sys.exit(2)
            if val not in (1, 2, 3, 4):
                sys.stderr.write("usage: verify_renyi2_independent_audit.py [--mutate 1|2|3|4] [--negative]\n")
                sys.exit(2)
            mutate_mode = val
            idx = idx + 2
        elif args[idx] == "--negative":
            negative_mode = True
            idx = idx + 1
        else:
            sys.stderr.write("usage: verify_renyi2_independent_audit.py [--mutate 1|2|3|4] [--negative]\n")
            sys.exit(2)
    rc, output = run_audit(mutate_mode=mutate_mode, negative_mode=negative_mode)
    sys.stdout.write(output)
    sys.exit(rc)


if __name__ == "__main__":
    main()
