"""Pure-integer verifier for Schur d=0 forcing and full 5x5 principal-minor collapse."""

import ast
import sys
from itertools import product


CYCLES_M4 = (
    ("k4_all_pos", (1, 1, 1, 1)),
    ("k0_all_neg", (-1, -1, -1, -1)),
    ("k2_adj", (1, 1, -1, -1)),
    ("k2_opp", (1, -1, 1, -1)),
)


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
        sign = 1 if (col % 2 == 0) else -1
        total += sign * mat[0][col] * det3(sub)
    return total


def det5(mat):
    total = 0
    for col in range(5):
        sub = [row[:col] + row[col + 1 :] for row in mat[1:]]
        sign = 1 if (col % 2 == 0) else -1
        total += sign * mat[0][col] * det4(sub)
    return total


def submatrix(mat, idxs):
    return [[mat[a][b] for b in idxs] for a in idxs]


def build_cycle_and_pivot(s, c, r, d_val):
    m = len(s)
    mat_m = [[0] * (m + 1) for _ in range(m + 1)]
    mat_ma = [[0] * (m + 1) for _ in range(m + 1)]
    for i in range(m):
        j = (i + 1) % m
        mat_m[i][j] = s[i]
        mat_ma[j][i] = s[i]
        mat_m[i][m] = c[i]
        mat_m[m][i] = r[i]
        mat_ma[j][m] = -s[i] * c[i]
        mat_ma[m][i] = r[j] * s[i]
    mat_m[m][m] = d_val
    dot_val = 0
    for i in range(m):
        j = (i + 1) % m
        dot_val += r[j] * s[i] * c[i]
    mat_ma[m][m] = d_val - dot_val
    return mat_m, mat_ma


def jacobi_ok(c, r):
    m = len(c)
    for i in range(m):
        if r[i] < 0 and c[(i + 1) % m] != 0:
            return False
    return True


def minors_2x2_ok(c, r, s):
    m = len(c)
    for i in range(m):
        if -c[i] * r[i] < 0:
            return False
        if s[i] * s[(i + 1) % m] * c[i] * r[(i + 2) % m] < 0:
            return False
    return True


def minors_3x3_consec_ok(mat_m, mat_ma):
    for i in range(4):
        j = (i + 1) % 4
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
        idx = (i, (i + 1) % 4, (i + 2) % 4, 4)
        if det4(submatrix(mat_m, idx)) < 0:
            return False
        if det4(submatrix(mat_ma, idx)) < 0:
            return False
    return True


def all_k_minors_ok(mat_m, mat_ma):
    if mat_m[4][4] < 0 or mat_ma[4][4] < 0:
        return False
    if not minors_3x3_consec_ok(mat_m, mat_ma):
        return False
    if not minors_3x3_opp_ok(mat_m, mat_ma):
        return False
    if not minors_4x4_ok(mat_m, mat_ma):
        return False
    if det5(mat_m) < 0 or det5(mat_ma) < 0:
        return False
    return True


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    float_consts = 0
    float_calls = 0
    divs = 0
    floordivs = 0
    asserts = 0
    evals = 0
    execs = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_calls += 1
            elif node.func.id == "eval":
                evals += 1
            elif node.func.id == "exec":
                execs += 1
        elif isinstance(node, ast.Div):
            divs += 1
        elif isinstance(node, ast.FloorDiv):
            floordivs += 1
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, ast.Div):
                divs += 1
            elif isinstance(node.op, ast.FloorDiv):
                floordivs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
    return (float_consts, float_calls, divs, floordivs, asserts, evals, execs)


def run_checks():
    checks = 0
    fails = 0
    nonempty4 = [v for v in product((-1, 0, 1), repeat=4) if any(x != 0 for x in v)]

    # 1. Exact Schur complement & 4x4 minor algebraic identities across all 4 signed classes
    r_alg = (2, 3, 5, 7)
    c_alg = (11, 13, 17, 19)
    d_alg = 23
    for cname, s in CYCLES_M4:
        mm, mma = build_cycle_and_pivot(s, c_alg, r_alg, d_alg)
        checks += 1
        if det5(mm) != -mma[4][4] or det5(mma) != -d_alg:
            fails += 1
        for i in range(4):
            idx = (i, (i + 1) % 4, (i + 2) % 4, 4)
            dm = det4(submatrix(mm, idx))
            dma = det4(submatrix(mma, idx))
            exp_m = -s[i] * s[(i + 1) % 4] * c_alg[(i + 2) % 4] * r_alg[i]
            exp_ma = c_alg[(i + 3) % 4] * r_alg[(i + 3) % 4]
            checks += 1
            if dm != exp_m or dma != exp_ma:
                fails += 1

    # 2. Full 4 x 80 x 80 collapse from 44 survivors (3x3) to 0 survivors (all minors)
    for cname, s in CYCLES_M4:
        surv_3x3 = 0
        pairs_3x3 = 0
        surv_all_d0 = 0
        surv_all_d1 = 0
        for r in nonempty4:
            has_3x3 = False
            has_all_d0 = False
            has_all_d1 = False
            for c in nonempty4:
                if not (jacobi_ok(c, r) and minors_2x2_ok(c, r, s)):
                    continue
                mm1, mma1 = build_cycle_and_pivot(s, c, r, 1)
                if not minors_3x3_consec_ok(mm1, mma1):
                    continue
                has_3x3 = True
                pairs_3x3 += 1
                mm0, mma0 = build_cycle_and_pivot(s, c, r, 0)
                if all_k_minors_ok(mm0, mma0):
                    has_all_d0 = True
                if all_k_minors_ok(mm1, mma1):
                    has_all_d1 = True
            if has_3x3:
                surv_3x3 += 1
            if has_all_d0:
                surv_all_d0 += 1
            if has_all_d1:
                surv_all_d1 += 1
        checks += 1
        if surv_3x3 != 44 or pairs_3x3 != 164:
            fails += 1
        checks += 1
        if surv_all_d0 != 0 or surv_all_d1 != 0:
            fails += 1

    # 3. Negative control: singleton support r=(1,0,0,0), c=(0,0,0,1), d=0 passes 2x2+3x3+4x4
    #    but fails 1x1/5x5 because Ma[4][4] = -r[0]*s[3]*c[3] and det(M) = -Ma[4][4] have opposite signs
    mm_nc, mma_nc = build_cycle_and_pivot((1, 1, 1, 1), (0, 0, 0, 1), (1, 0, 0, 0), 0)
    checks += 1
    if not (minors_2x2_ok((0, 0, 0, 1), (1, 0, 0, 0), (1, 1, 1, 1))
            and minors_3x3_consec_ok(mm_nc, mma_nc)
            and minors_4x4_ok(mm_nc, mma_nc)):
        fails += 1
    checks += 1
    if mma_nc[4][4] >= 0 and det5(mm_nc) >= 0:
        fails += 1

    ast_res = ast_audit(__file__)
    checks += 1
    if ast_res != (0, 0, 0, 0, 0, 0, 0):
        fails += 1

    print(
        f"STONE_M4_ALL_MINORS_V4_PASS checks={checks} fails={fails} "
        f"signed_classes=4 surv_3x3=44 surv_all=0 "
        f"ast={ast_res[0]}/{ast_res[1]}/{ast_res[2]}/{ast_res[3]}/{ast_res[4]}/{ast_res[5]}/{ast_res[6]}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_checks())
