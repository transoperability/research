"""Pure-integer verifier for first-strip-one descending pancake stacks:
Sub-burnt collapse of first-strip-one descending stacks with a single long strip
and the two-long-strip threshold in unburnt pancake sorting:
  1. Verifies Theorem 1 (T_{b,r} inverts sigma(1,2,...,2,b;c) in 2r-2 flips)
     and Theorem 2 (Lambda_{r,b,m,n} sorts in <= 2m-1 flips) constructively
     across m = 2..10, r = 2..m, b = 2..6, n in {c_m, c_m+1} (450 instances).
  2. Exhaustive BFS across S_2..S_9 (409,112 permutations):
     - Confirms all first-strip-1 stacks with <= 1 post-first strip >= 3
       have d <= 2m-1 < 2m.
     - Confirms all 13 first-strip-1 stacks with >= 2 post-first strips >= 3
       in S_7..S_9 attain d = 2m, with minimal witness sigma(1,3,3;7).
     - Confirms all stacks with l_1 >= 2 and max_{r>=2} l_r >= 3 in S_4..S_9
       attain d = 2m.
  3. Three negative controls and AST 7-Zero check (0/0/0/0/0/0/0).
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


def make_sigma(lengths, n):
    res = []
    c_prev = 0
    for l in lengths:
        c = c_prev + l
        for v in range(c, c_prev, -1):
            res.append(v)
        c_prev = c
    require(c_prev <= n, "sum of strip lengths exceeds n")
    for v in range(c_prev + 1, n + 1):
        res.append(v)
    return tuple(res)


def seq_T(b, r):
    c = b + 2 * r - 3
    seq = [c]
    for k in range(b + 1, c - 1, 2):
        seq.append(k)
    seq.append(c - 1)
    for k in range(c - 2, b, -2):
        seq.append(k)
    return seq


def seq_S(a, m):
    b = a + 2 * (m - 1)
    seq = []
    for k in range(a + 1, b, 2):
        seq.append(k)
    seq.append(b)
    for k in range(b - 1, a, -2):
        seq.append(k)
    return seq


def full_collapse_seq(r, b, m):
    seq = seq_T(b, r)
    c = b + 2 * r - 3
    if r == m:
        seq.append(c)
    else:
        seq.extend(seq_S(c, m - r + 1))
    return seq


def all_distances(n):
    id_p = tuple(range(1, n + 1))
    dist = {id_p: 0}
    queue = deque([id_p])
    while queue:
        u = queue.popleft()
        du = dist[u]
        for k in range(2, n + 1):
            v = apply_flip(u, k)
            if v not in dist:
                dist[v] = du + 1
                queue.append(v)
    return dist


def gen_compositions(n, first_min):
    out = []

    def rec(prefix, cur_sum):
        m = len(prefix)
        if m >= 2:
            out.append(prefix)
        start = first_min if m == 0 else 2
        for nxt in range(start, n - cur_sum + 1):
            rec(prefix + (nxt,), cur_sum + nxt)

    rec((), 0)
    return out


def ast_audit(path):
    tree = ast.parse(Path(path).read_text(encoding="utf-8"))
    counts = {
        "float_lit": 0,
        "float_call": 0,
        "assert_stmt": 0,
        "div_op": 0,
        "floordiv_op": 0,
        "mod_op": 0,
        "eval_exec": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_lit"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "round"):
                counts["float_call"] += 1
            elif node.func.id in ("eval", "exec", "compile", "__import__"):
                counts["eval_exec"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert_stmt"] += 1
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, ast.Div):
                counts["div_op"] += 1
            elif isinstance(node.op, ast.FloorDiv):
                counts["floordiv_op"] += 1
            elif isinstance(node.op, ast.Mod):
                counts["mod_op"] += 1
    return counts


def main():
    counts = ast_audit(__file__)
    total_ast = sum(counts.values())
    require(total_ast == 0, "AST 7-Zero audit failed")
    print(
        "AST_7ZERO="
        + str(counts["float_lit"])
        + "/"
        + str(counts["float_call"])
        + "/"
        + str(counts["assert_stmt"])
        + "/"
        + str(counts["div_op"])
        + "/"
        + str(counts["floordiv_op"])
        + "/"
        + str(counts["mod_op"])
        + "/"
        + str(counts["eval_exec"])
    )

    # 1. Constructive verification of Theorem 1 & Theorem 2
    t1_count = 0
    t2_count = 0
    for m in range(2, 11):
        for r in range(2, m + 1):
            for b in range(2, 7):
                c = b + 2 * r - 3
                seq1 = seq_T(b, r)
                require(len(seq1) == 2 * r - 2, "T_{b,r} length mismatch")
                lengths = [1] + [2] * (r - 2) + [b] + [2] * (m - r)
                c_m = b + 2 * m - 3
                for n in (c_m, c_m + 1):
                    p = make_sigma(lengths, n)
                    require(gap_count(p) == m, "gap count mismatch")
                    # Check Theorem 1 on prefix of length c
                    cur = p
                    for k in seq1:
                        cur = apply_flip(cur, k)
                    expected_prefix = tuple(range(c, 0, -1))
                    require(cur[:c] == expected_prefix, "Theorem 1 inversion failed")
                    t1_count += 1

                    # Check Theorem 2 full sort
                    seq_full = full_collapse_seq(r, b, m)
                    require(len(seq_full) == 2 * m - 1, "full sequence length mismatch")
                    cur2 = p
                    for k in seq_full:
                        cur2 = apply_flip(cur2, k)
                    require(cur2 == tuple(range(1, n + 1)), "Theorem 2 sort failed")
                    t2_count += 1

    print("THEOREM1_INVERSIONS_VERIFIED=" + str(t1_count))
    print("THEOREM2_COLLAPSES_VERIFIED=" + str(t2_count))

    # 2. Exhaustive BFS across S_2..S_9
    total_perms = 0
    l1_one_le1_long = 0
    l1_one_ge2_long = 0
    l1_ge2_ge1_long = 0

    for n in range(2, 10):
        dist = all_distances(n)
        total_perms += len(dist)
        comps = gen_compositions(n, 1)
        for lengths in comps:
            m = len(lengths)
            p = make_sigma(lengths, n)
            d = dist[p]
            long_post = sum(1 for x in lengths[1:] if x >= 3)
            if lengths[0] == 1:
                if long_post <= 1:
                    require(d <= 2 * m - 1, "l1=1 single-long-strip failed to collapse")
                    l1_one_le1_long += 1
                else:
                    require(d == 2 * m, "l1=1 two-long-strip did not attain 2m")
                    l1_one_ge2_long += 1
            else:
                if long_post >= 1:
                    require(d == 2 * m, "l1>=2 with long post strip did not attain 2m")
                    l1_ge2_ge1_long += 1

    print("EXHAUSTIVE_S2_S9_PERMS=" + str(total_perms))
    print("EXHAUSTIVE_L1_ONE_LE1_LONG=" + str(l1_one_le1_long))
    print("EXHAUSTIVE_L1_ONE_GE2_LONG=" + str(l1_one_ge2_long))
    print("EXHAUSTIVE_L1_GE2_GE1_LONG=" + str(l1_ge2_ge1_long))

    # 3. Negative controls
    dist7 = all_distances(7)
    d_133_7 = dist7[make_sigma((1, 3, 3), 7)]
    require(d_133_7 == 6, "NC1: sigma(1,3,3;7) must have d=6")

    p_1223 = make_sigma((1, 2, 2, 3), 8)
    trunc = seq_T(3, 4)[:-1]
    cur = p_1223
    for k in trunc:
        cur = apply_flip(cur, k)
    require(cur != tuple(range(8, 0, -1)), "NC2: truncated T_{3,4} must fail")

    dist9 = all_distances(9)
    d_1233_9 = dist9[make_sigma((1, 2, 3, 3), 9)]
    require(d_1233_9 == 8, "NC3: sigma(1,2,3,3;9) must have d=8")

    print("NEGATIVE_CONTROLS_PASSED=3")
    print("ALL_CHECKS_PASSED=True")


if __name__ == "__main__":
    main()
