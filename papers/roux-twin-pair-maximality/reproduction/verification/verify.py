#!/usr/bin/env python3
"""
Pure-Integer AST Verifier for:
  Roux Twin-Pair Decomposition and Exact Column-Maximality for
  Twenty-Nine- and Thirty-Row Strength-Three Covering Arrays.

Run with:
  python3 -I -B verification/verify.py
  python3 -I -B -O verification/verify.py
"""
import ast
import pathlib
from itertools import combinations

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parent.parent
WDIR = ROOT.joinpath("witnesses")


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def ast_7zero_audit(src_path):
    tree = ast.parse(pathlib.Path(src_path).read_text(encoding="utf-8"))
    counts = {
        "float_lit": 0,
        "float_call": 0,
        "assert": 0,
        "div": 0,
        "floordiv": 0,
        "eval_exec": 0,
        "ctypes": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_lit"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                counts["div"] += 1
            elif isinstance(node.op, ast.FloorDiv):
                counts["floordiv"] += 1
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, ast.Div):
                counts["div"] += 1
            elif isinstance(node.op, ast.FloorDiv):
                counts["floordiv"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_call"] += 1
            elif node.func.id in ("eval", "exec"):
                counts["eval_exec"] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "ctypes":
                    counts["ctypes"] += 1
        elif isinstance(node, ast.ImportFrom) and node.module == "ctypes":
            counts["ctypes"] += 1
    return counts


def load_ca(path):
    lines = [
        line.strip()
        for line in pathlib.Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    if " " in lines[0]:
        mat = [[int(x) for x in line.split()] for line in lines]
    else:
        mat = [[int(ch) for ch in line] for line in lines]
    require(bool(mat) and all(len(r) == len(mat[0]) for r in mat), "Malformed matrix")
    require(all(x in (0, 1) for r in mat for x in r), "Non-binary entry")
    return mat


def is_ca3(mat):
    n_rows = len(mat)
    n_cols = len(mat[0])
    masks = [0] * n_cols
    for c in range(n_cols):
        m = 0
        for r in range(n_rows):
            if mat[r][c]:
                m |= 1 << r
        masks[c] = m
    all_r = (1 << n_rows) - 1
    for i, j, k in combinations(range(n_cols), 3):
        mi, mj, mk = masks[i], masks[j], masks[k]
        for a in (mi, all_r ^ mi):
            for b in (mj, all_r ^ mj):
                ab = a & b
                if (ab & mk) == 0 or (ab & (all_r ^ mk)) == 0:
                    return False
    return True


def is_ca2(mat):
    n_rows = len(mat)
    n_cols = len(mat[0])
    for i, j in combinations(range(n_cols), 2):
        seen = 0
        for r in range(n_rows):
            seen |= 1 << ((mat[r][i] << 1) | mat[r][j])
        if seen != 15:
            return False
    return True


def count_m2_extensions(m2):
    valid_y2 = []
    for mask in range(1 << 8):
        y2 = [(mask >> r) & 1 for r in range(8)]
        ok = True
        for c in range(32):
            seen = 0
            for r in range(8):
                seen |= 1 << ((m2[r][c] << 1) | y2[r])
            if seen != 15:
                ok = False
                break
        if ok:
            valid_y2.append(y2)
    return valid_y2


def count_29row_y1_solutions(m29, y2):
    col_mask = [0] * 64
    for c in range(64):
        m = 0
        for r in range(21):
            if m29[r][c]:
                m |= 1 << r
        col_mask[c] = m
    all21 = (1 << 21) - 1
    req_0 = set()
    req_1 = set()
    for i, j in combinations(range(64), 2):
        for p in range(4):
            b0 = (p >> 1) & 1
            b1 = p & 1
            has0 = False
            has1 = False
            for r in range(8):
                if m29[21 + r][i] == b0 and m29[21 + r][j] == b1:
                    if y2[r] == 0:
                        has0 = True
                    else:
                        has1 = True
            if not (has0 and has1):
                mi = col_mask[i] if b0 else (all21 ^ col_mask[i])
                mj = col_mask[j] if b1 else (all21 ^ col_mask[j])
                rm = mi & mj
                if not has0:
                    req_0.add(rm)
                if not has1:
                    req_1.add(rm)
    r0_list = sorted(req_0, key=lambda x: bin(x).count("1"))
    r1_list = sorted(req_1, key=lambda x: bin(x).count("1"))
    sols = []

    def solve(pos, ones_mask, zeros_mask):
        for rm in r0_list:
            if (rm & ~ones_mask) == 0:
                return
        for rm in r1_list:
            if (rm & ~zeros_mask) == 0:
                return
        if pos == 21:
            sols.append(ones_mask)
            return
        bit = 1 << pos
        solve(pos + 1, ones_mask | bit, zeros_mask)
        solve(pos + 1, ones_mask, zeros_mask | bit)

    solve(0, 0, 0)
    return len(sols)


def count_22row_sym_extensions(m22_base):
    col_mask = [0] * 32
    for c in range(32):
        m = 0
        for r in range(22):
            if m22_base[r][c]:
                m |= 1 << r
        col_mask[c] = m
    all22 = (1 << 22) - 1
    req = set()
    for i, j in combinations(range(32), 2):
        for b0 in (0, 1):
            mi = col_mask[i] if b0 else (all22 ^ col_mask[i])
            for b1 in (0, 1):
                mj = col_mask[j] if b1 else (all22 ^ col_mask[j])
                req.add(mi & mj)
    r_list = sorted(req, key=lambda x: bin(x).count("1"))
    sols = []

    def solve(pos, ones_mask, zeros_mask):
        for rm in r_list:
            if (rm & ~ones_mask) == 0 or (rm & ~zeros_mask) == 0:
                return
        if pos == 22:
            sols.append(ones_mask)
            return
        bit = 1 << pos
        solve(pos + 1, ones_mask | bit, zeros_mask)
        solve(pos + 1, ones_mask, zeros_mask | bit)

    # Fix row 0 = 0 to count complementary pairs
    solve(1, 0, 1)
    return sols


def main():
    audit = ast_7zero_audit(HERE)
    require(all(v == 0 for v in audit.values()), f"AST hygiene violation: {audit}")

    m21 = load_ca(WDIR.joinpath("CA_21_3_32_2.txt"))
    m29 = load_ca(WDIR.joinpath("CA_29_3_64_2.txt"))
    m65 = load_ca(WDIR.joinpath("CA_30_3_65_2.txt"))
    m66 = load_ca(WDIR.joinpath("CA_30_3_66_2.txt"))

    # Theorem 1: Roux twin-pair decomposition of C_{29,64}
    require(is_ca3(m21), "m21 is not CA(21;3,32,2)")
    require(is_ca3(m29), "m29 is not CA(29;3,64,2)")
    for r in range(21):
        for c in range(32):
            require(m29[r][c] == m21[r][c], "Top-left block != m21")
            require(m29[r][c + 32] == m21[r][c], "Top-right block != m21")
    m2 = [[m29[r][c] for c in range(32)] for r in range(21, 29)]
    require(is_ca2(m2), "m2 is not CA(8;2,32,2)")
    for c in range(32):
        require(sum(m2[r][c] for r in range(8)) == 4, "m2 column weight != 4")
    for r in range(8):
        for c in range(32):
            require(m29[21 + r][c + 32] == 1 - m2[r][c], "Bottom-right != complement(m2)")

    # Verify A_65 and A_66 twin-pair compensation
    require(is_ca3(m65), "m65 is not CA(30;3,65,2)")
    require(is_ca3(m66), "m66 is not CA(30;3,66,2)")
    broken_65 = sum(1 for j in range(32) if m65[29][j] != m65[29][j + 32])
    broken_66 = [j for j in range(32) if m66[29][j] != m66[29][j + 32]]
    require(broken_65 == 15, "A_65 broken twin count != 15")
    require(
        all(m65[r][c] == m29[r][c] for r in range(29) for c in range(64))
        and all(m66[r][c] == m29[r][c] for r in range(29) for c in range(64)),
        "A_65/A_66 do not contain C_{29,64}",
    )
    fail_65 = [
        c + 1
        for c in range(32)
        if len({(m2[r][c], m65[21 + r][64]) for r in range(8)}) < 4
    ]
    require(fail_65 == [11, 12, 14, 17, 31], "A_65 M2 failure columns mismatch")
    require(
        [m66[r][64] for r in range(21, 29)] == [1, 1, 1, 1, 0, 0, 0, 0],
        "A_66 column 65 bottom slice mismatch",
    )
    require(broken_66 == [6], "A_66 broken twin list != [6]")
    require(sum(m65[r][64] for r in range(21, 29)) == 5, "A_65 bottom weight != 5")
    require(all(m66[r][64] == 1 - m66[r][65] for r in range(21, 29)), "A_66 cols 65,66 not complement on M2")
    require(all(m66[r][64] == m66[r][65] for r in range(21)), "A_66 cols 65,66 not equal on M21")

    # Theorem 2: Exact 29-row column-maximality of C_{29,64}
    valid_y2 = count_m2_extensions(m2)
    require(len(valid_y2) == 6, "Expected 6 valid y2 extensions of M2")
    # Check 3 complementary pairs
    y2_reps = [v for v in valid_y2 if v[0] == 1]
    require(len(y2_reps) == 3, "Expected 3 complementary pairs for y2")
    n29_sols = 0
    for y2 in y2_reps:
        n29_sols += count_29row_y1_solutions(m29, y2)
    require(n29_sols == 0, "Found unexpected 29-row extension")

    # Theorem 3: Roux-symmetric completion & sharp k=66 barrier
    m66_sym = [list(r) for r in m66]
    m66_sym[29][6] = m66[29][38]
    require(is_ca3(m66_sym), "Symmetrized A_66 is not CA(30;3,66,2)")
    left_rows = list(range(21)) + [29]
    m22_left = [[m66_sym[r][c] for c in list(range(32)) + [64]] for r in left_rows]
    m22_right = [[m66_sym[r][c] for c in list(range(32, 64)) + [65]] for r in left_rows]
    require(m22_left == m22_right, "Symmetrized halves not identical")
    require(is_ca3(m22_left) and is_ca3(m22_right), "Symmetrized halves not CA(22;3,33,2)")
    m2_prime = [[m66_sym[r][c] for c in list(range(32)) + [64]] for r in range(21, 29)]
    require(is_ca2(m2_prime), "M2' is not CA(8;2,33,2)")

    m22_base = [[m66_sym[r][c] for c in range(32)] for r in left_rows]
    sym_ext_sols = count_22row_sym_extensions(m22_base)
    require(len(sym_ext_sols) == 1, f"Expected 1 complementary pair, got {len(sym_ext_sols)}")

    # Negative controls
    # NC1: Flipping x_39 <- x_7 = 1 (1-based) breaks right-half CA(22;3,33,2)
    m22_right_bad = [[m66[r][c] for c in list(range(32, 64)) + [65]] for r in left_rows]
    m22_right_bad[21][6] = m66[29][6]
    require(not is_ca3(m22_right_bad), "NC1 failed: right half should fail when x_39 <- x_7")

    # NC2: Dropping row 30 from A_66 breaks CA(30;3,66,2) -> CA(29;3,66,2) is False
    require(not is_ca3(m66[:29]), "NC2 failed: 29 rows of A_66 should not be CA3")

    print(
        "ROUX_TWIN_PASS "
        "m2_exts=6 pairs=3 n29_ext_sols=0 "
        "broken_65=15 broken_66=1 "
        "sym_66_ca3=True n22_sym_ext_pairs=1 neg_ctrl=2 "
        "ast=0/0/0/0/0/0/0"
    )


if __name__ == "__main__":
    main()
