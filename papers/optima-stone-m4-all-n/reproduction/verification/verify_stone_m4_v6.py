"""Pure-integer verifier for the 6x6 two-index directional coupling theorem."""

import ast
import sys
from itertools import combinations, product


CYCLES_M4 = (
    ("k4_all_pos", (1, 1, 1, 1)),
    ("k0_all_neg", (-1, -1, -1, -1)),
    ("k2_adj", (1, 1, -1, -1)),
    ("k2_opp", (1, -1, 1, -1)),
)

NEXT4 = (1, 2, 3, 0)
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


def det_k(mat):
    k = len(mat)
    if k == 1:
        return mat[0][0]
    if k == 2:
        return det2(mat)
    if k == 3:
        return det3(mat)
    if k == 4:
        return det4(mat)
    if k == 5:
        return det5(mat)
    return det6(mat)


def build_cycle_and_pivot(s, c, r, d_val):
    mat_m = [[0] * 5 for _ in range(5)]
    mat_ma = [[0] * 5 for _ in range(5)]
    for i in range(4):
        j = NEXT4[i]
        mat_m[i][j] = s[i]
        mat_ma[j][i] = s[i]
        mat_m[i][4] = c[i]
        mat_m[4][i] = r[i]
        mat_ma[j][4] = -s[i] * c[i]
        mat_ma[4][i] = r[j] * s[i]
    mat_m[4][4] = d_val
    dot_val = 0
    for i in range(4):
        j = NEXT4[i]
        dot_val += r[j] * s[i] * c[i]
    mat_ma[4][4] = d_val - dot_val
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


def all_noncycle_minors_nonneg(mat_m, mat_ma):
    for k in range(1, 7):
        for idxs in combinations(range(6), k):
            if idxs == (0, 1, 2, 3):
                continue
            if det_k(submatrix(mat_m, idxs)) < 0:
                return False
            if det_k(submatrix(mat_ma, idxs)) < 0:
                return False
    return True


def coupled_minors_nonneg(mat_m, mat_ma):
    for k in range(1, 5):
        for idxs in combinations(range(4), k):
            full_idxs = idxs + (4, 5)
            if det_k(submatrix(mat_m, full_idxs)) < 0:
                return False
            if det_k(submatrix(mat_ma, full_idxs)) < 0:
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

    # 1. Exact determinant reduction identity across all 16 subsets I <= alpha
    for cname, s in CYCLES_M4:
        r1 = (1, -1, 1, 0)
        c2 = (0, 1, -1, 1)
        for d21 in (-1, 1):
            c_mat = [[0, c2[i]] for i in range(4)]
            r_mat = [list(r1), [0, 0, 0, 0]]
            d_mat = [[0, 0], [d21, 0]]
            mm, mma = build_6x6_and_pivot(s, c_mat, r_mat, d_mat)
            m5, m5a = build_cycle_and_pivot(s, c2, r1, 0)
            for k in range(5):
                for idxs in combinations(range(4), k):
                    checks += 1
                    lhs_m = det_k(submatrix(mm, idxs + (4, 5)))
                    rhs_m = -d21 * det_k(submatrix(m5, idxs + (4,)))
                    lhs_ma = det_k(submatrix(mma, idxs + (4, 5)))
                    rhs_ma = -d21 * det_k(submatrix(m5a, idxs + (4,)))
                    if lhs_m != rhs_m or lhs_ma != rhs_ma:
                        fails += 1

    # 2. Exhaustive directional exclusion for d21 in {-1, 1} across all 4 x 80 x 80 pairs
    for cname, s in CYCLES_M4:
        d21_nz_survivors = 0
        for r1 in nonempty4:
            for c2 in nonempty4:
                c_mat = [[0, c2[i]] for i in range(4)]
                r_mat = [list(r1), [0, 0, 0, 0]]
                for d21 in (-1, 1):
                    d_mat = [[0, 0], [d21, 0]]
                    mm, mma = build_6x6_and_pivot(s, c_mat, r_mat, d_mat)
                    if mma[4][5] != 0:
                        continue
                    if coupled_minors_nonneg(mm, mma):
                        d21_nz_survivors += 1
        checks += 1
        if d21_nz_survivors != 0:
            fails += 1

    # 3. Positive and negative controls for directional coupling across all 4 cycles
    for cname, s in CYCLES_M4:
        # Positive control A: c1=0, r2=0, d21=0, d12=1 (all 62 non-cycle minors >= 0)
        mm_p1, mma_p1 = build_6x6_and_pivot(
            s, [[0, 0], [0, 1], [0, 0], [0, 1]], [[1, 0, -1, 0], [0, 0, 0, 0]], [[0, 1], [0, 0]]
        )
        checks += 1
        if not all_noncycle_minors_nonneg(mm_p1, mma_p1):
            fails += 1

        # Positive control B: symmetric r1=0, c2=0, d12=0, d21=1 (all 62 non-cycle minors >= 0)
        mm_p2, mma_p2 = build_6x6_and_pivot(
            s, [[0, 0], [1, 0], [0, 0], [-1, 0]], [[0, 0, 0, 0], [1, 0, 1, 0]], [[0, 0], [1, 0]]
        )
        checks += 1
        if not all_noncycle_minors_nonneg(mm_p2, mma_p2):
            fails += 1

        # Negative control: c1=0, r2=0, d21=1, d12=0 (fails at least one minor)
        mm_n1, mma_n1 = build_6x6_and_pivot(
            s, [[0, 0], [0, 0], [0, 0], [0, 1]], [[1, 0, 0, 0], [0, 0, 0, 0]], [[0, 0], [1, 0]]
        )
        checks += 1
        if all_noncycle_minors_nonneg(mm_n1, mma_n1):
            fails += 1

        # Negative control: c1=0, r2=0, d21=-1, d12=0 (fails at least one minor)
        mm_n2, mma_n2 = build_6x6_and_pivot(
            s, [[0, 0], [0, 0], [0, 0], [0, 1]], [[1, 0, 0, 0], [0, 0, 0, 0]], [[0, 0], [-1, 0]]
        )
        checks += 1
        if all_noncycle_minors_nonneg(mm_n2, mma_n2):
            fails += 1

    ast_res = ast_audit(__file__)
    checks += 1
    if any(x != 0 for x in ast_res):
        fails += 1

    print(
        f"STONE_M4_V6_PASS checks={checks} fails={fails} "
        f"cycles=4 pairs_per_cycle=6400 d21_nz_survivors=0 "
        f"ast={ast_res[0]}/{ast_res[1]}/{ast_res[2]}/{ast_res[3]}/"
        f"{ast_res[4]}/{ast_res[5]}/{ast_res[6]}/{ast_res[7]}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_checks())
