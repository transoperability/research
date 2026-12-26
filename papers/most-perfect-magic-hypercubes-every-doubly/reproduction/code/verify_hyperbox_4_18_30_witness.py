#!/usr/bin/env python3
"""
Explicit Canonical (4,18,30) Mixed Hyperbox Witness:
Strict Pure-Integer Exact Verifier for the Explicit Canonical (4, 18, 30)
Most-Perfect Magic Hyperbox Witness (N = 2,160, entries 1..2160).

Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Target: Most-Perfect Magic Hypercubes and Mixed Hyperboxes (Manjul Bhargava arXiv:2609.26762v2 Sec. 6.3)

Pure-Integer Hygiene:
  - Zero float literals, zero float() calls, zero / or // operators
  - Zero assert, try, eval, exec, int.bit_count
  - Self-AST audit verified (total = 0)
  - Identical stdout under -I -B and -I -B -O
  - Negative control mode (--negative) catches all 4/4 injected corruptions (RC=1)
"""

import ast
import sys

K0 = 4
K1 = 18
K2 = 30
N_TOTAL = K0 * K1 * K2  # 2160
ANTIPODAL_SUM = N_TOTAL + 1  # 2161
FACE_2X2_SUM = 2 * ANTIPODAL_SUM  # 4322
CUBE_2X2X2_SUM = 4 * ANTIPODAL_SUM  # 8644
LINE0_SUM = 2 * ANTIPODAL_SUM  # 4322
LINE1_SUM = 9 * ANTIPODAL_SUM  # 19449
LINE2_SUM = 15 * ANTIPODAL_SUM  # 32415
PANDIAG_LEN = 180
PANDIAG_SUM = 90 * ANTIPODAL_SUM  # 194490

# Canonical KR Chain #1 for (4, 18, 30):
# [(3,1), (3,2), (2,0), (5,2), (3,1), (2,0), (2,2), (2,1)]
KR_CHAIN = (
    (3, 1),
    (3, 2),
    (2, 0),
    (5, 2),
    (3, 1),
    (2, 0),
    (2, 2),
    (2, 1),
)

# Explicit anti-periodic coordinate half-tables
G0_HALF = (261, 279)
G1_HALF = (898, -900, 902, -1078, -1080, -1082, -1258, 1260, -1262)
G2_HALF = (
    462, -468, 474, -498, 504,
    510, 534, -540, -546, -570,
    -576, 582, -606, 612, -618,
)

G0_FULL = G0_HALF + tuple(-v for v in G0_HALF)
G1_FULL = G1_HALF + tuple(-v for v in G1_HALF)
G2_FULL = G2_HALF + tuple(-v for v in G2_HALF)


def fail(msg):
    sys.stderr.write("VERIFICATION_FAILURE: " + msg + "\n")
    sys.exit(1)


def require(cond, msg):
    if not cond:
        fail(msg)


def self_ast_audit(filepath):
    with open(filepath, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=filepath)
    counts = {
        "float_const": 0,
        "float_name": 0,
        "truediv": 0,
        "floordiv": 0,
        "assert_stmt": 0,
        "try_stmt": 0,
        "eval_exec": 0,
        "bit_count": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            counts["float_const"] += 1
        elif isinstance(node, ast.Name) and node.id == "float":
            counts["float_name"] += 1
        elif isinstance(node, ast.Div):
            counts["truediv"] += 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert_stmt"] += 1
        elif isinstance(node, ast.Try):
            counts["try_stmt"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                counts["eval_exec"] += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count"] += 1
    total = sum(counts.values())
    return total, counts


def build_kr_sets():
    sets = [[0], [0], [0]]
    scale = 1
    for d, axis in KR_CHAIN:
        step_vals = [scale * (2 * m - (d - 1)) for m in range(d)]
        new_axis = []
        for a in sets[axis]:
            for b in step_vals:
                new_axis.append(a + b)
        sets[axis] = sorted(new_axis)
        scale *= d
    require(scale == N_TOTAL, "KR chain product mismatch")
    return tuple(tuple(s) for s in sets)


def count_zero_signed_sums(pos_list):
    n = len(pos_list)
    dp = {0: 1}
    for v in pos_list:
        nxt = {}
        for s, cnt in dp.items():
            nxt[s + v] = nxt.get(s + v, 0) + cnt
            nxt[s - v] = nxt.get(s - v, 0) + cnt
        dp = nxt
    return dp.get(0, 0)


def build_box(g0, g1, g2, use_alt_sign=True):
    box = []
    for i in range(K0):
        plane = []
        for j in range(K1):
            row = []
            for k in range(K2):
                s = g0[i] + g1[j] + g2[k]
                if use_alt_sign and ((i + j + k) % 2 == 1):
                    s = -s
                num = ANTIPODAL_SUM + s
                q, rem = divmod(num, 2)
                if rem != 0:
                    return None
                row.append(q)
            plane.append(row)
        box.append(plane)
    return box


def verify_all_axioms(box):
    if box is None:
        return False, "non_integer_entry"

    # Axiom 1: Bijection onto {1, ..., 2160}
    seen = [0] * (N_TOTAL + 1)
    total_sum = 0
    for i in range(K0):
        for j in range(K1):
            for k in range(K2):
                val = box[i][j][k]
                if val < 1 or val > N_TOTAL:
                    return False, "range_error"
                seen[val] += 1
                total_sum += val
    for v in range(1, N_TOTAL + 1):
        if seen[v] != 1:
            return False, "bijection_error"
    if total_sum != 2333880:
        return False, "total_sum_error"

    # Axiom 2a: Compactness on all 6,480 toroidal 2x2 faces
    face_count = 0
    for i in range(K0):
        i1 = (i + 1) % K0
        for j in range(K1):
            j1 = (j + 1) % K1
            for k in range(K2):
                k1 = (k + 1) % K2
                f_ij = box[i][j][k] + box[i1][j][k] + box[i][j1][k] + box[i1][j1][k]
                if f_ij != FACE_2X2_SUM:
                    return False, "compact_ij_error"
                f_ik = box[i][j][k] + box[i1][j][k] + box[i][j][k1] + box[i1][j][k1]
                if f_ik != FACE_2X2_SUM:
                    return False, "compact_ik_error"
                f_jk = box[i][j][k] + box[i][j1][k] + box[i][j][k1] + box[i][j1][k1]
                if f_jk != FACE_2X2_SUM:
                    return False, "compact_jk_error"
                face_count += 3

    # Axiom 2b: All 2,160 toroidal 2x2x2 sub-cubes
    cube_count = 0
    for i in range(K0):
        i1 = (i + 1) % K0
        for j in range(K1):
            j1 = (j + 1) % K1
            for k in range(K2):
                k1 = (k + 1) % K2
                csum = (
                    box[i][j][k] + box[i1][j][k] + box[i][j1][k] + box[i1][j1][k]
                    + box[i][j][k1] + box[i1][j][k1] + box[i][j1][k1] + box[i1][j1][k1]
                )
                if csum != CUBE_2X2X2_SUM:
                    return False, "subcube_2x2x2_error"
                cube_count += 1

    # Axiom 3: Completeness on all 2,160 antipodal pairs
    anti_count = 0
    for i in range(K0):
        ia = (i + 2) % K0
        for j in range(K1):
            ja = (j + 9) % K1
            for k in range(K2):
                ka = (k + 15) % K2
                if box[i][j][k] + box[ia][ja][ka] != ANTIPODAL_SUM:
                    return False, "completeness_error"
                anti_count += 1

    # Axiom 4: Orthogonal-line magicness (540 + 120 + 72 = 732 lines)
    line_count = 0
    for j in range(K1):
        for k in range(K2):
            if sum(box[i][j][k] for i in range(K0)) != LINE0_SUM:
                return False, "line0_error"
            line_count += 1
    for i in range(K0):
        for k in range(K2):
            if sum(box[i][j][k] for j in range(K1)) != LINE1_SUM:
                return False, "line1_error"
            line_count += 1
    for i in range(K0):
        for j in range(K1):
            if sum(box[i][j][k] for k in range(K2)) != LINE2_SUM:
                return False, "line2_error"
            line_count += 1

    # Axiom 5: Great pandiagonality (48 distinct cosets of length 180)
    dirs = ((1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1))
    pandiag_count = 0
    for d0, d1, d2 in dirs:
        visited = set()
        for i0 in range(K0):
            for j0 in range(K1):
                for k0 in range(K2):
                    if (i0, j0, k0) in visited:
                        continue
                    psum = 0
                    ci, cj, ck = i0, j0, k0
                    for _ in range(PANDIAG_LEN):
                        visited.add((ci, cj, ck))
                        psum += box[ci][cj][ck]
                        ci = (ci + d0) % K0
                        cj = (cj + d1) % K1
                        ck = (ck + d2) % K2
                    if (ci, cj, ck) != (i0, j0, k0):
                        return False, "pandiag_cycle_error"
                    if psum != PANDIAG_SUM:
                        return False, "pandiag_sum_error"
                    pandiag_count += 1

    return True, (N_TOTAL, face_count, cube_count, anti_count, line_count, pandiag_count)


def tensor_fnv1a_64(box):
    h = 14695981039346656037
    prime = 1099511628211
    mask = (1 << 64) - 1
    for i in range(K0):
        for j in range(K1):
            for k in range(K2):
                v = box[i][j][k]
                h = ((h ^ (v & 255)) * prime) & mask
                h = ((h ^ ((v >> 8) & 255)) * prime) & mask
    return h


def run_negative_controls():
    caught = 0

    # NEG-1: Swap two adjacent cells
    b1 = build_box(G0_FULL, G1_FULL, G2_FULL, use_alt_sign=True)
    b1[0][0][0], b1[0][0][1] = b1[0][0][1], b1[0][0][0]
    ok1, r1 = verify_all_axioms(b1)
    if not ok1:
        caught += 1
        print("CONTROL_1: CAUGHT (%s)" % r1)

    # NEG-2: Flip sign of g1[0] and g1[9] (breaks axis-1 line sum)
    g1_bad = list(G1_FULL)
    g1_bad[0] = -g1_bad[0]
    g1_bad[9] = -g1_bad[9]
    b2 = build_box(G0_FULL, tuple(g1_bad), G2_FULL, use_alt_sign=True)
    ok2, r2 = verify_all_axioms(b2)
    if not ok2:
        caught += 1
        print("CONTROL_2: CAUGHT (%s)" % r2)

    # NEG-3: Perturb one cell value by +1 (breaks bijection)
    b3 = build_box(G0_FULL, G1_FULL, G2_FULL, use_alt_sign=True)
    b3[0][0][0] += 1
    ok3, r3 = verify_all_axioms(b3)
    if not ok3:
        caught += 1
        print("CONTROL_3: CAUGHT (%s)" % r3)

    # NEG-4: Omit alternating (-1)^(i+j+k) sign (breaks compactness)
    b4 = build_box(G0_FULL, G1_FULL, G2_FULL, use_alt_sign=False)
    ok4, r4 = verify_all_axioms(b4)
    if not ok4:
        caught += 1
        print("CONTROL_4: CAUGHT (%s)" % r4)

    print("NEGATIVE_CONTROLS_SUMMARY: %d/4 CAUGHT" % caught)
    sys.exit(1 if caught == 4 else 0)


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        run_negative_controls()

    ast_total, ast_counts = self_ast_audit(__file__)
    require(ast_total == 0, "Self-AST audit failed: %s" % (ast_counts,))
    print("SELF_AST_AUDIT: total=%d PASS" % ast_total)

    # 1. Verify KR-chain direct sum matches G0_FULL, G1_FULL, G2_FULL
    kr0, kr1, kr2 = build_kr_sets()
    require(tuple(sorted(G0_FULL)) == kr0, "G0_FULL does not match KR set 0")
    require(tuple(sorted(G1_FULL)) == kr1, "G1_FULL does not match KR set 1")
    require(tuple(sorted(G2_FULL)) == kr2, "G2_FULL does not match KR set 2")

    # Verify direct sum G0 + G1 + G2 == P_2160
    p_vals = sorted([a + b + c for a in G0_FULL for b in G1_FULL for c in G2_FULL])
    expected_p = [2 * m - (N_TOTAL - 1) for m in range(N_TOTAL)]
    require(p_vals == expected_p, "G0 + G1 + G2 != P_2160")

    # Verify anti-periodicity, parity, alternating sums, and Z(P_r) = 2
    require(all(G0_FULL[i] + G0_FULL[i + 2] == 0 for i in range(2)), "G0 antiperiodicity failed")
    require(all(G1_FULL[j] + G1_FULL[j + 9] == 0 for j in range(9)), "G1 antiperiodicity failed")
    require(all(G2_FULL[k] + G2_FULL[k + 15] == 0 for k in range(15)), "G2 antiperiodicity failed")
    require(all(v % 2 == 1 for v in G0_FULL), "G0 parity failed")
    require(all(v % 2 == 0 for v in G1_FULL), "G1 parity failed")
    require(all(v % 2 == 0 for v in G2_FULL), "G2 parity failed")

    alt0 = sum((1 if i % 2 == 0 else -1) * G0_FULL[i] for i in range(K0))
    alt1 = sum((1 if j % 2 == 0 else -1) * G1_FULL[j] for j in range(K1))
    alt2 = sum((1 if k % 2 == 0 else -1) * G2_FULL[k] for k in range(K2))
    require(alt0 == 0 and alt1 == 0 and alt2 == 0, "Alternating sum nonzero")

    p1_pos = sorted([v for v in kr1 if v > 0])
    p2_pos = sorted([v for v in kr2 if v > 0])
    z1 = count_zero_signed_sums(p1_pos)
    z2 = count_zero_signed_sums(p2_pos)
    require(z1 == 2 and z2 == 2, "Expected Z(P1)=2, Z(P2)=2")
    print("KR_DIRECT_SUM_AND_Z: G0+G1+G2=P_2160 alt=(0,0,0) Z=(%d,%d) PASS" % (z1, z2))

    # 2. Construct explicit 4x18x30 witness and verify all 5+1 axioms
    box = build_box(G0_FULL, G1_FULL, G2_FULL, use_alt_sign=True)
    ok, stats = verify_all_axioms(box)
    require(ok, "Axiom check failed: %s" % (stats,))
    require(stats == (2160, 6480, 2160, 2160, 732, 48), "Stats mismatch: %s" % (stats,))

    digest = tensor_fnv1a_64(box)
    print(
        "WITNESS_4_18_30_ALL_AXIOMS: N=%d faces_2x2=%d cubes_2x2x2=%d antipodal=%d lines=%d pandiags_L180=%d PASS"
        % stats
    )
    print(
        "SPOT_CHECKS: A[0,0,0]=%d A[2,9,15]=%d sum=%d A[3,17,29]=%d TENSOR_FNV1A_64=%016x"
        % (
            box[0][0][0],
            box[2][9][15],
            box[0][0][0] + box[2][9][15],
            box[3][17][29],
            digest,
        )
    )
    print("ALL_CHECKS_PASSED: (4,18,30) WITNESS PURE-INTEGER VERIFIED")


if __name__ == "__main__":
    main()
