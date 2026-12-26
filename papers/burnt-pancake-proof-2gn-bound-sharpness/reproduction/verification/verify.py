"""Pure-integer verifier (1.0.0):
Global gap-defect bound d(pi) <= 2*g_n(pi) (equivalently eps_n(pi) <= g_n(pi)),
strip-contraction to the burnt-pancake group B_g, unique full-gap 2-step
non-reducible state (-1, -2, ..., -g) and its (g-1, g)^g sorting sequence,
and the infinite sharpness family F_{n,2} for all n >= 5.
"""

import ast
from collections import deque
from pathlib import Path


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def apply_flip(perm, k):
    return perm[:k][::-1] + perm[k:]


def gap_count(perm):
    n = len(perm)
    ext = perm + (n + 1,)
    gaps = 0
    for i in range(n):
        diff = ext[i] - ext[i + 1]
        if diff != 1 and diff != -1:
            gaps += 1
    return gaps


def bfs_distances(n):
    ident = tuple(range(1, n + 1))
    dist = {ident: 0}
    queue = deque([ident])
    while queue:
        u = queue.popleft()
        d = dist[u]
        for k in range(2, n + 1):
            v = apply_flip(u, k)
            if v not in dist:
                dist[v] = d + 1
                queue.append(v)
    return dist


def has_2step_gap_drop(perm):
    n = len(perm)
    gp = gap_count(perm)
    if gp == 0:
        return False
    for k1 in range(2, n + 1):
        p1 = apply_flip(perm, k1)
        if gap_count(p1) < gp:
            return True
        for k2 in range(2, n + 1):
            p2 = apply_flip(p1, k2)
            if gap_count(p2) < gp:
                return True
    return False


def burnt_flip(perm, k):
    return tuple(-x for x in perm[:k][::-1]) + perm[k:]


def burnt_gap_count(perm):
    g = len(perm)
    ext = perm + (g + 1,)
    gaps = 0
    for i in range(g):
        if ext[i + 1] - ext[i] != 1:
            gaps += 1
    return gaps


def burnt_bfs_distances(g):
    ident = tuple(range(1, g + 1))
    dist = {ident: 0}
    queue = deque([ident])
    while queue:
        u = queue.popleft()
        d = dist[u]
        for k in range(1, g + 1):
            v = burnt_flip(u, k)
            if v not in dist:
                dist[v] = d + 1
                queue.append(v)
    return dist


def burnt_has_2step_gap_drop(perm):
    g = len(perm)
    gp = burnt_gap_count(perm)
    if gp == 0:
        return False
    for k1 in range(1, g + 1):
        p1 = burnt_flip(perm, k1)
        if burnt_gap_count(p1) < gp:
            return True
        for k2 in range(1, g + 1):
            p2 = burnt_flip(p1, k2)
            if burnt_gap_count(p2) < gp:
                return True
    return False


def make_f_n2(n):
    members = []
    for b in range(5, n + 1):
        for a in range(2, b - 2):
            p = (
                tuple(range(a, 0, -1))
                + tuple(range(b, a, -1))
                + tuple(range(b + 1, n + 1))
            )
            members.append(p)
    return members


def check_ast_seven_zero(path_str):
    source = Path(path_str).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=path_str)
    counts = [0, 0, 0, 0, 0, 0, 0]
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            counts[0] += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts[1] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)):
            counts[2] += 1
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)):
            counts[2] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec", "compile", "__import__", "float", "round"):
                counts[3] += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("subprocess", "os", "sys", "math", "random"):
                    counts[4] += 1
        elif isinstance(node, ast.ImportFrom):
            if node.module in ("subprocess", "os", "sys", "math", "random"):
                counts[4] += 1
        elif isinstance(node, ast.Try):
            counts[5] += 1
        elif isinstance(node, ast.Global):
            counts[6] += 1
    return tuple(counts)


def run_negative_controls():
    passed = 0

    # NC1: b - a = 2 < 3 in S_5 is reduced in 2 flips
    require(has_2step_gap_drop((2, 1, 4, 3, 5)), "NC1 failed")
    passed += 1

    # NC2: (-1, 3, -2) in B_3 has g_B = 3 and admits 2-step gap drop
    require(burnt_has_2step_gap_drop((-1, 3, -2)), "NC2 failed")
    passed += 1

    # NC3: synthetic float/assert triggers AST 7-zero nonzero counts
    bad_tree = ast.parse("x = 1.5\nassert x > 0\n")
    hits = 0
    for node in ast.walk(bad_tree):
        if isinstance(node, ast.Assert):
            hits += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            hits += 1
    require(hits == 2, "NC3 failed")
    passed += 1

    return passed


def main():
    ast_counts = check_ast_seven_zero(__file__)
    require(ast_counts == (0, 0, 0, 0, 0, 0, 0), "AST 7-zero violation")

    # 1. Exhaustive S_2 .. S_8
    total_perms = 0
    max_eps_by_n = []
    eq_counts_by_n = []
    fail2_counts_by_n = []

    for n in range(2, 9):
        dist = bfs_distances(n)
        total_perms += len(dist)
        max_eps = 0
        eq_cnt = 0
        fail2_cnt = 0
        f_n2_set = set(make_f_n2(n))
        for perm, d in dist.items():
            g = gap_count(perm)
            require(d >= g, "Admissibility violation")
            require(d <= 2 * g, "Global bound d <= 2g violation")
            eps = d - g
            if eps > max_eps:
                max_eps = eps
            if g >= 1 and d == 2 * g:
                eq_cnt += 1
            if g >= 1 and not has_2step_gap_drop(perm):
                fail2_cnt += 1
        for perm in f_n2_set:
            require(gap_count(perm) == 2, "F_{n,2} gap count must be 2")
            require(dist[perm] == 4, "F_{n,2} distance must be 4")
            require(not has_2step_gap_drop(perm), "F_{n,2} must be fail_2step")
        max_eps_by_n.append(max_eps)
        eq_counts_by_n.append(eq_cnt)
        fail2_counts_by_n.append(fail2_cnt)

    require(total_perms == 46232, "Expected 46232 permutations across S_2..S_8")
    require(max_eps_by_n == [0, 1, 1, 2, 2, 3, 3], "Unexpected max_eps")
    require(eq_counts_by_n == [0, 0, 0, 1, 3, 9, 21], "Unexpected d=2g counts")
    require(fail2_counts_by_n == [0, 0, 0, 1, 4, 10, 21], "Unexpected fail2 counts")

    # 2. Exhaustive BF_1 .. BF_5
    total_burnt = 0
    burnt_diam = []
    burnt_full_fail2 = []
    for g in range(1, 6):
        bdist = burnt_bfs_distances(g)
        total_burnt += len(bdist)
        mx = 0
        ff2 = []
        for perm, d in bdist.items():
            gb = burnt_gap_count(perm)
            require(d <= 2 * gb, "Burnt bound d_B <= 2*g_B violation")
            if d > mx:
                mx = d
            if gb == g and not burnt_has_2step_gap_drop(perm):
                ff2.append(perm)
        burnt_diam.append(mx)
        burnt_full_fail2.append(len(ff2))
        if g == 1:
            require(len(ff2) == 0, "BF_1 should have 0 fail2")
        else:
            expected_neg = tuple(-i for i in range(1, g + 1))
            require(ff2 == [expected_neg], "Unique full-gap fail2 in B_g")

    require(total_burnt == 4282, "Expected 4282 signed perms across BF_1..BF_5")
    require(burnt_diam == [1, 4, 6, 8, 10], "Unexpected BF_1..BF_5 diameters")
    require(burnt_full_fail2 == [0, 1, 1, 1, 1], "Unexpected full-gap fail2 counts")

    # 3. Verify (g-1, g)^g alternating sequence for g = 2..15
    for g in range(2, 16):
        cur = tuple(-i for i in range(1, g + 1))
        for _ in range(g):
            cur = burnt_flip(cur, g - 1)
            cur = burnt_flip(cur, g)
        require(cur == tuple(range(1, g + 1)), "Cyclic-shift sort failed")

    # 4. Verify F_{n,2} fail_2step for n = 5..15 (286 witnesses)
    witness_count = 0
    for n in range(5, 16):
        members = make_f_n2(n)
        witness_count += len(members)
        for perm in members:
            require(gap_count(perm) == 2, "Witness gap count != 2")
            require(not has_2step_gap_drop(perm), "Witness failed fail_2step")
    require(witness_count == 286, "Expected 286 witnesses across n=5..15")

    neg_ctrl = run_negative_controls()
    require(neg_ctrl == 3, "Expected 3 negative controls")

    ast_str = (
        str(ast_counts[0]) + "/" + str(ast_counts[1]) + "/" + str(ast_counts[2])
        + "/" + str(ast_counts[3]) + "/" + str(ast_counts[4]) + "/"
        + str(ast_counts[5]) + "/" + str(ast_counts[6])
    )
    print(
        "GLOBAL_GAP_BOUND_PASS"
        + " perms=" + str(total_perms)
        + " burnt=" + str(total_burnt)
        + " max_eps=" + ",".join(str(x) for x in max_eps_by_n)
        + " eq2g=" + ",".join(str(x) for x in eq_counts_by_n)
        + " fail2=" + ",".join(str(x) for x in fail2_counts_by_n)
        + " bdiam=" + ",".join(str(x) for x in burnt_diam)
        + " witnesses=" + str(witness_count)
        + " neg_ctrl=" + str(neg_ctrl)
        + " ast=" + ast_str
    )


if __name__ == "__main__":
    main()
