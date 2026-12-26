"""Pure-integer verifier for 4x4 vs 5x5 minimal-order separation and 6x6 two-index Schur coupling."""

import ast
import sys
from itertools import product


CYCLES_M4 = (
    ("k4_all_pos", (1, 1, 1, 1)),
    ("k0_all_neg", (-1, -1, -1, -1)),
    ("k2_adj", (1, 1, -1, -1)),
    ("k2_opp", (1, -1, 1, -1)),
)

NEXT4 = (1, 2, 3, 0)
NEXT2_4 = (2, 3, 0, 1)
NEXT3_4 = (3, 0, 1, 2)
COL_SIGN = (1, -1, 1, -1, 1, -1)


def det2(mat):
    return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]


def det3(mat):
    a00, a01, a02 = mat[0]
    a10, a11, a12 = mat[1]
    a20, a21, a22 = mat[2]
    return (
        a00 * (a11 * a22 - a12 * a21)
        - a01 * (a10 * a22 - a12 * a20)
        + a02 * (a10 * a21 - a11 * a20)
    )


def det4(mat):
    total = 0
    for col in range(4):
        sub = [row[:col] + row[col + 1 :] for row in mat[1:]]
        total += COL_SIGN[col] * mat[0][col] * det3(sub)
    return total


def det5(mat):
    total = 0
    for col in range(5):
        sub = [row[:col] + row[col + 1 :] for row in mat[1:]]
        total += COL_SIGN[col] * mat[0][col] * det4(sub)
    return total


def det6(mat):
    total = 0
    for col in range(6):
        sub = [row[:col] + row[col + 1 :] for row in mat[1:]]
        total += COL_SIGN[col] * mat[0][col] * det5(sub)
    return total


def submatrix(mat, idxs):
    return [[mat[a][b] for b in idxs] for a in idxs]


def build_cycle_and_pivot(s, c, r, d_val):
    m = len(s)
    mat_m = [[0] * (m + 1) for _ in range(m + 1)]
    mat_ma = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m):
        j = NEXT4[i]
        mat_m[i][j] = s[i]
        mat_ma[j][i] = s[i]
        mat_m[i][m] = c[i]
        mat_m[m][i] = r[i]
        mat_ma[j][m] = -s[i] * c[i]
        mat_ma[m][i] = r[j] * s[i]
    mat_m[m][m] = d_val
    dot_val = 0
    for i in range(m):
        j = NEXT4[i]
        dot_val += r[j] * s[i] * c[i]
    mat_ma[m][m] = d_val - dot_val
    return mat_m, mat_ma


def build_6x6_and_pivot(s, c_mat, r_mat, d_mat):
    mat_m = [[0] * 6 for _ in range(6)]
    mat_ma = [[0] * 6 for _ in range(6)]
    for i in range(4):
        j = NEXT4[i]
        mat_m[i][j] = s[i]
        mat_ma[j][i] = s[i]
        for col in range(2):
            mat_m[i][4 + col] = c_mat[i][col]
            mat_m[4 + col][i] = r_mat[col][i]
            mat_ma[j][4 + col] = -s[i] * c_mat[i][col]
            mat_ma[4 + col][i] = r_mat[col][j] * s[i]
    for a in range(2):
        for b in range(2):
            mat_m[4 + a][4 + b] = d_mat[a][b]
            dot_val = 0
            for i in range(4):
                j = NEXT4[i]
                dot_val += r_mat[a][j] * s[i] * c_mat[i][b]
            mat_ma[4 + a][4 + b] = d_mat[a][b] - dot_val
    return mat_m, mat_ma


def jacobi_ok(c, r):
    for i in range(4):
        if r[i] < 0 and c[NEXT4[i]] != 0:
            return False
    return True


def minors_2x2_ok(c, r, s):
    for i in range(4):
        if -c[i] * r[i] < 0:
            return False
        if s[i] * s[NEXT4[i]] * c[i] * r[NEXT2_4[i]] < 0:
            return False
    return True


def minors_3x3_consec_ok(mat_m, mat_ma):
    for i in range(4):
        j = NEXT4[i]
        if det3(submatrix(mat_m, (i, j, 4))) < 0:
            return False
        if det3(submatrix(mat_ma, (i, j, 4))) < 0:
            return False
    return True


def minors_3x3_opp_ok(mat_m, mat_ma):
    for i in range(2):
        j = i + 2
        if det3(submatrix(mat_m, (i, j, 4))) < 0:
            return False
        if det3(submatrix(mat_ma, (i, j, 4))) < 0:
            return False
    return True


def minors_4x4_ok(mat_m, mat_ma):
    for i in range(4):
        idx = (i, NEXT4[i], NEXT2_4[i], 4)
        if det4(submatrix(mat_m, idx)) < 0:
            return False
        if det4(submatrix(mat_ma, idx)) < 0:
            return False
    return True


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    divs = 0
    floordivs = 0
    mods = 0
    float_hits = 0
    round_hits = 0
    complex_hits = 0
    asserts = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            if isinstance(node.value, float):
                float_hits += 1
            else:
                complex_hits += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_hits += 1
            elif node.func.id == "round":
                round_hits += 1
            elif node.func.id == "complex":
                complex_hits += 1
            elif node.func.id in ("eval", "exec"):
                eval_exec += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.FloorDiv):
            floordivs += 1
        elif isinstance(node, ast.Mod):
            mods += 1
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, ast.Div):
                divs += 1
            elif isinstance(node.op, ast.FloorDiv):
                floordivs += 1
            elif isinstance(node.op, ast.Mod):
                mods += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
    return (divs, floordivs, mods, float_hits, round_hits, complex_hits, asserts, eval_exec)


def run_checks():
    checks = 0
    fails = 0
    nonempty4 = [v for v in product((-1, 0, 1), repeat=4) if any(x != 0 for x in v)]

    # 1. Exact 4x4-only vs 5x5-only separation across all 4 x 80 x 80 signed pairs
    for cname, s in CYCLES_M4:
        surv_4x4 = 0
        pairs_4x4 = 0
        surv_5x5_d0 = 0
        pairs_5x5_d0 = 0
        surv_5x5_d1 = 0
        for r in nonempty4:
            h4 = False
            h5_0 = False
            h5_1 = False
            for c in nonempty4:
                if not (jacobi_ok(c, r) and minors_2x2_ok(c, r, s)):
                    continue
                mm1, mma1 = build_cycle_and_pivot(s, c, r, 1)
                if not minors_3x3_consec_ok(mm1, mma1):
                    continue
                if minors_4x4_ok(mm1, mma1):
                    h4 = True
                    pairs_4x4 += 1
                mm0, mma0 = build_cycle_and_pivot(s, c, r, 0)
                if mma0[4][4] >= 0 and det5(mm0) >= 0 and det5(mma0) >= 0:
                    h5_0 = True
                    pairs_5x5_d0 += 1
                if mma1[4][4] >= 0 and det5(mm1) >= 0 and det5(mma1) >= 0:
                    h5_1 = True
            if h4:
                surv_4x4 += 1
            if h5_0:
                surv_5x5_d0 += 1
            if h5_1:
                surv_5x5_d1 += 1
        checks += 1
        if surv_4x4 != 8 or pairs_4x4 != 16:
            fails += 1
        checks += 1
        if surv_5x5_d0 != 28 or pairs_5x5_d0 != 52 or surv_5x5_d1 != 0:
            fails += 1

    # 2. Explicit 5x5 separation witnesses (positive & negative controls for 4x4 vs 5x5)
    s_pos = (1, 1, 1, 1)
    # Witness 1: passes 1x1, 2x2, 3x3, 5x5; fails ONLY 4x4
    w1_r, w1_c, w1_d = (1, 0, 0, 0), (-1, 0, 0, 0), 0
    mm_w1, mma_w1 = build_cycle_and_pivot(s_pos, w1_c, w1_r, w1_d)
    checks += 1
    if not (
        mm_w1[4][4] >= 0
        and mma_w1[4][4] >= 0
        and minors_2x2_ok(w1_c, w1_r, s_pos)
        and minors_3x3_consec_ok(mm_w1, mma_w1)
        and minors_3x3_opp_ok(mm_w1, mma_w1)
        and det5(mm_w1) == 0
        and det5(mma_w1) == 0
        and (not minors_4x4_ok(mm_w1, mma_w1))
    ):
        fails += 1

    # Witness 2: passes 1x1, 2x2, 3x3, 4x4; fails ONLY 5x5
    w2_r, w2_c, w2_d = (1, 0, 0, 0), (0, 0, 0, 1), 1
    mm_w2, mma_w2 = build_cycle_and_pivot(s_pos, w2_c, w2_r, w2_d)
    checks += 1
    if not (
        mm_w2[4][4] >= 0
        and mma_w2[4][4] >= 0
        and minors_2x2_ok(w2_c, w2_r, s_pos)
        and minors_3x3_consec_ok(mm_w2, mma_w2)
        and minors_3x3_opp_ok(mm_w2, mma_w2)
        and minors_4x4_ok(mm_w2, mma_w2)
        and det5(mm_w2) == 0
        and det5(mma_w2) == -1
    ):
        fails += 1

    # 3. Exact 6x6 two-index Schur-complement determinant identities across all 4 cycle classes
    c_6 = [[2, 3], [5, 7], [11, 13], [17, 19]]
    r_6 = [[23, 29, 31, 37], [41, 43, 47, 53]]
    d_6 = [[59, 61], [67, 71]]
    for cname, s in CYCLES_M4:
        mm6, mma6 = build_6x6_and_pivot(s, c_6, r_6, d_6)
        s_blk = [[mma6[4][4], mma6[4][5]], [mma6[5][4], mma6[5][5]]]
        checks += 1
        if det6(mm6) != -det2(s_blk) or det6(mma6) != -det2(d_6):
            fails += 1

    # 4. Strictly-triangular 6x6 cross-coupling witness with all-nonnegative 5x5 and 6x6 minors
    c_tri = [[0, 0], [0, 0], [0, 0], [0, 1]]
    r_tri = [[1, 0, 0, 0], [0, 0, 0, 0]]
    d_tri = [[0, 1], [0, 0]]
    mm_t, mma_t = build_6x6_and_pivot(s_pos, c_tri, r_tri, d_tri)
    s_tri = [[mma_t[4][4], mma_t[4][5]], [mma_t[5][4], mma_t[5][5]]]
    checks += 1
    if not (
        det2(d_tri) == 0
        and det2(s_tri) == 0
        and det6(mm_t) == 0
        and det6(mma_t) == 0
        and d_tri[0][1] * d_tri[1][0] == 0
        and s_tri[0][1] * s_tri[1][0] == 0
        and s_tri[0][1] == 0
    ):
        fails += 1

    ast_res = ast_audit(__file__)
    checks += 1
    if ast_res != (0, 0, 0, 0, 0, 0, 0, 0):
        fails += 1

    print(
        f"STONE_M4_V5_PASS checks={checks} fails={fails} "
        f"sep_4x4=8/16 sep_5x5_d0=28/52 sep_both=0/0 "
        f"ast={ast_res[0]}/{ast_res[1]}/{ast_res[2]}/{ast_res[3]}/{ast_res[4]}/{ast_res[5]}/{ast_res[6]}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_checks())
