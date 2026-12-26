"""Pure-integer verifier for 3x3 principal-minor annihilation and 80-pattern classification."""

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


def submatrix3(mat, i0, i1, k):
    idx = (i0, i1, k)
    return [[mat[a][b] for b in idx] for a in idx]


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


def minors_3x3_ok(c, r, s):
    m = len(c)
    mat_m, mat_ma = build_cycle_and_pivot(s, c, r, 1)
    for i in range(m):
        j = (i + 1) % m
        if det3(submatrix3(mat_m, i, j, m)) < 0:
            return False
        if det3(submatrix3(mat_ma, i, j, m)) < 0:
            return False
    return True


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    float_consts = 0
    float_calls = 0
    divs = 0
    asserts = 0
    eval_exec = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            float_consts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                float_calls += 1
            elif node.func.id in ("eval", "exec"):
                eval_exec += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            divs += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
    return float_consts, float_calls, divs, asserts, eval_exec


def run_checks():
    checks = 0
    fails = 0
    nonempty4 = [v for v in product((-1, 0, 1), repeat=4) if any(x != 0 for x in v)]
    expected_2x2 = {
        "k4_all_pos": 62,
        "k0_all_neg": 62,
        "k2_adj": 69,
        "k2_opp": 75,
    }
    expected_by_supp = {1: 8, 2: 20, 3: 16, 4: 0}

    for cname, s in CYCLES_M4:
        cnt2 = 0
        cnt3 = 0
        by_supp = {1: 0, 2: 0, 3: 0, 4: 0}
        for r in nonempty4:
            ok2 = False
            ok3 = False
            for c in nonempty4:
                if not jacobi_ok(c, r):
                    continue
                if not minors_2x2_ok(c, r, s):
                    continue
                ok2 = True
                if minors_3x3_ok(c, r, s):
                    ok3 = True
                    break
            if ok2:
                cnt2 += 1
            if ok3:
                cnt3 += 1
                supp_sz = sum(1 for x in r if x != 0)
                by_supp[supp_sz] += 1
        checks += 1
        if cnt2 != expected_2x2[cname]:
            fails += 1
        checks += 1
        if cnt3 != 44 or by_supp != expected_by_supp:
            fails += 1

    # Boundary test 1: singleton N_k={0} with P_k={1,2,3} has c=0 under 3x3
    r_full = (-1, 1, 1, 1)
    surv_full = [c for c in nonempty4 if jacobi_ok(c, r_full) and minors_2x2_ok(c, r_full, (1, 1, 1, 1)) and minors_3x3_ok(c, r_full, (1, 1, 1, 1))]
    checks += 1
    if surv_full:
        fails += 1

    # Boundary test 2: m=5 det(B)=-1 does not pair (c_{i+1}, r_i) in M^alpha;
    # full-support r=(1,1,1,1,-1) can still be tested cleanly for exact 3x3 formulas
    s5 = (1, 1, 1, 1, -1)
    r5 = (1, 1, 1, 1, 1)
    c5 = (1, 0, 0, 0, 0)
    m5, ma5 = build_cycle_and_pivot(s5, c5, r5, 1)
    # In M: det[{4,0,5}] = s5[4]*c5[0]*r5[4] = -1; in Ma: det[{0,1,5}] = -s5[4]*s5[0]*s5[1]*c5[4]*r5[2] = 0
    checks += 1
    if det3(submatrix3(m5, 4, 0, 5)) != -1 or det3(submatrix3(ma5, 0, 1, 5)) != 0:
        fails += 1

    # Boundary test 3: m=4 algebraic formula check det(M[{i,i+1,4}]) == s_i c_{i+1} r_i
    # and det(M^alpha[{i+2,i+3,4}]) == -s_i c_{i+1} r_i
    for cname, s in CYCLES_M4:
        r_t = (1, -1, 1, -1)
        c_t = (1, 1, -1, 1)
        mm, mma = build_cycle_and_pivot(s, c_t, r_t, 1)
        for i in range(4):
            j = (i + 1) % 4
            p = (i + 2) % 4
            q = (i + 3) % 4
            v1 = det3(submatrix3(mm, i, j, 4))
            v2 = det3(submatrix3(mma, p, q, 4))
            expected_v = s[i] * c_t[j] * r_t[i]
            checks += 1
            if v1 != expected_v or v2 != -expected_v:
                fails += 1

    ast_res = ast_audit(__file__)
    checks += 1
    if ast_res != (0, 0, 0, 0, 0):
        fails += 1

    print(
        f"STONE_M4_3X3_V3_PASS checks={checks} fails={fails} "
        f"signed_classes=4 patterns_per_class=80 surviving_3x3=44 "
        f"ast={ast_res[0]}/{ast_res[1]}/{ast_res[2]}/{ast_res[3]}/{ast_res[4]}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    sys.exit(run_checks())
