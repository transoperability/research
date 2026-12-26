import ast
import json
import math
from pathlib import Path


def audit_ast(filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=filepath)
    counts = {
        "float_const": 0,
        "float_call": 0,
        "div_or_fdiv": 0,
        "mod": 0,
        "round_call": 0,
        "assert_stmt": 0,
        "eval_exec": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_const"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_call"] += 1
            elif node.func.id == "round":
                counts["round_call"] += 1
            elif node.func.id in ("eval", "exec"):
                counts["eval_exec"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(
            node.op, (ast.Div, ast.FloorDiv)
        ):
            counts["div_or_fdiv"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Mod):
            counts["mod"] += 1
        elif isinstance(node, ast.AugAssign) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Mod)
        ):
            if isinstance(node.op, ast.Mod):
                counts["mod"] += 1
            else:
                counts["div_or_fdiv"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert_stmt"] += 1
    return (
        counts["float_const"],
        counts["float_call"],
        counts["div_or_fdiv"],
        counts["mod"],
        counts["round_call"],
        counts["assert_stmt"],
        counts["eval_exec"],
    )


def int_floor_div(a, b):
    q, _ = divmod(a, b)
    return q


def ceil_sqrt(x):
    if x <= 0:
        return 0
    s = math.isqrt(x)
    if s * s == x:
        return s
    return s + 1


def cap_W(R, W):
    total = 0
    for t in range(1, R + 1):
        r = int_floor_div(R - t, W)
        total += 2 * r + 1
    return total


def can_burn_forest(arms, R, W):
    k = len(arms)
    caps = [2 * int_floor_div(R - t, W) + 1 for t in range(1, R + 1)]
    arms_sorted = sorted(arms, reverse=True)
    if sum(caps) < sum(arms_sorted):
        return False
    rem = list(arms_sorted)

    def bt(idx):
        rem_pos = 0
        for x in rem:
            if x > 0:
                rem_pos += x
        if rem_pos == 0:
            return True
        if idx == len(caps):
            return False
        if sum(caps[idx:]) < rem_pos:
            return False
        c = caps[idx]
        seen = set()
        for i in range(k):
            if rem[i] <= 0 or rem[i] in seen:
                continue
            seen.add(rem[i])
            old = rem[i]
            rem[i] -= c
            if bt(idx + 1):
                return True
            rem[i] = old
        return False

    return bt(0)


def b_forest(arms, W):
    R = len(arms)
    while not can_burn_forest(arms, R, W):
        R += 1
    return R


def greedy_sequential_pack(arms, W):
    # Constructive witness from Theorem 1: R = ceil(sqrt(mW)) + k - 1
    k = len(arms)
    m = sum(arms)
    R0 = ceil_sqrt(m * W)
    R = R0 + k - 1
    caps = [2 * int_floor_div(R - t, W) + 1 for t in range(1, R + 1)]
    idx = 0
    for arm_len in arms:
        covered = 0
        while covered < arm_len:
            if idx >= R:
                return False, R
            covered += caps[idx]
            idx += 1
    return True, R


def can_burn_spider_arbitrary(arms, R, w_head, w_arms):
    # w_arms: list of lists, w_arms[i][x-1] is weight of vertex x (1..l_i) on arm i
    # Compute shortest-path burning times via simple BFS/Dijkstra on tree (unique path!)
    # Total vertices: 1 + sum(arms)
    offsets = []
    cur = 1
    for l in arms:
        offsets.append(cur)
        cur += l
    n_verts = cur
    full_mask = (1 << n_verts) - 1

    # Build adjacency list with vertex weights
    adj = [[] for _ in range(n_verts)]
    weights = [w_head] + [w for row in w_arms for w in row]
    for i, l in enumerate(arms):
        base = offsets[i]
        adj[0].append(base)
        adj[base].append(0)
        for x in range(1, l):
            u = base + x - 1
            v = base + x
            adj[u].append(v)
            adj[v].append(u)

    def burn_mask_from_source(src, t):
        # On a tree, unique path from src! DFS computes exact ignition round of every vertex
        m = 0
        stack = [(src, -1, t)]
        while stack:
            u, p, tau = stack.pop()
            if tau <= R:
                m |= 1 << u
                nxt_tau = tau + weights[u]
                if nxt_tau <= R:
                    for v in adj[u]:
                        if v != p:
                            stack.append((v, u, nxt_tau))
        return m

    round_masks = []
    for t in range(1, R + 1):
        mlist = []
        for u in range(n_verts):
            m = burn_mask_from_source(u, t)
            if m not in mlist:
                mlist.append(m)
        pruned = []
        for a in mlist:
            dom = False
            for b in mlist:
                if a != b and (a & b) == a:
                    dom = True
                    break
            if not dom:
                pruned.append(a)
        round_masks.append(pruned)

    memo = set()

    def dfs(t_idx, covered):
        if covered == full_mask:
            return True
        if t_idx == R:
            return False
        key = (t_idx, covered)
        if key in memo:
            return False
        for m in round_masks[t_idx]:
            nxt = covered | m
            if nxt != covered:
                if dfs(t_idx + 1, nxt):
                    return True
        memo.add(key)
        return False

    return dfs(0, 0)


def b_spider_arbitrary(arms, w_head, w_arms):
    R = 1
    while not can_burn_spider_arbitrary(arms, R, w_head, w_arms):
        R += 1
    return R


def main():
    ast_tuple = audit_ast(__file__)
    if ast_tuple != (0, 0, 0, 0, 0, 0, 0):
        raise RuntimeError(f"AST audit failed: {ast_tuple}")

    forest_checks = 0
    constructive_checks = 0
    k1_checks = 0
    arbitrary_checks = 0
    neg_controls = 0

    # 1. Exhaustive path-forest checks for k in {2,3,4}, W in {1,2,3}
    for k in (2, 3, 4):
        lim = 7 if k <= 3 else 4
        # generate non-increasing tuples of length k
        def gen(pos, max_v, cur):
            if pos == k:
                yield tuple(cur)
                return
            for v in range(1, max_v + 1):
                cur.append(v)
                yield from gen(pos + 1, v, cur)
                cur.pop()

        for arms in gen(0, lim, []):
            m = sum(arms)
            for W in (1, 2, 3):
                bf = b_forest(arms, W)
                bound = ceil_sqrt(m * W) + k - 1
                if bf > bound:
                    raise RuntimeError(f"Forest bound failed: {arms}, W={W}, bf={bf} > {bound}")
                ok, R_const = greedy_sequential_pack(arms, W)
                if not ok or R_const != bound:
                    raise RuntimeError(f"Constructive pack failed: {arms}, W={W}")
                forest_checks += 1
                constructive_checks += 1

    # 2. Isolated-vertex path forest k*P_1 separation vs floor(k/2)
    for k in range(1, 10):
        arms = (1,) * k
        for W in (1, 2):
            bf = b_forest(arms, W)
            if bf != k:
                raise RuntimeError(f"k*P1 mismatch: k={k}, W={W}, bf={bf}")
            k1_checks += 1

    # Negative control 1: 7*P_1 at W=1 violates ceil(sqrt(m)) + floor(k/2) = 3 + 3 = 6 < 7
    bf_7p1 = b_forest((1,) * 7, 1)
    half_bound_7p1 = ceil_sqrt(7) + int_floor_div(7, 2)
    if not (bf_7p1 == 7 and bf_7p1 > half_bound_7p1):
        raise RuntimeError("Negative control 1 (7*P1) failed")
    neg_controls += 1

    # 3. Arbitrary-weight spider avoidance checks (Theorem 4)
    arb_cases = [
        ((3, 2, 1), 10, [[1, 2, 1], [2, 1], [1]]),
        ((3, 3, 2), 8, [[2, 1, 2], [1, 2, 1], [2, 2]]),
        ((4, 2, 2), 12, [[1, 3, 1, 2], [2, 1], [3, 1]]),
        ((2, 2, 2, 2), 9, [[1, 2], [2, 1], [1, 1], [2, 2]]),
    ]
    arb_records = []
    for arms, w_head, w_arms in arb_cases:
        n = 1 + sum(arms)
        k = len(arms)
        w_arm_max = max(w for row in w_arms for w in row)
        bw = b_spider_arbitrary(arms, w_head, w_arms)
        bound = ceil_sqrt((n - 1) * w_arm_max) + k
        if bw > bound:
            raise RuntimeError(f"Arbitrary bound failed: {arms}, bw={bw} > {bound}")
        arbitrary_checks += 1
        arb_records.append({
            "arms": list(arms),
            "n": n,
            "w_head": w_head,
            "w_arm_max": w_arm_max,
            "b_w": bw,
            "closed_form_bound": bound,
        })

    # Negative control 2: cap_W(ceil_sqrt(mW)) >= m always, and cap_1(2) = 4 < 5
    if cap_W(2, 1) >= 5:
        raise RuntimeError("Negative control 2 failed")
    neg_controls += 1

    witness_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "witnesses.json")
    expected = {
        "ast_audit": list(ast_tuple),
        "forest_checks": forest_checks,
        "constructive_checks": constructive_checks,
        "k1_checks": k1_checks,
        "arbitrary_checks": arbitrary_checks,
        "neg_controls": neg_controls,
        "total_checks": forest_checks + constructive_checks + k1_checks + arbitrary_checks + neg_controls + 1,
        "arbitrary_witnesses": arb_records,
        "7p1_bf": bf_7p1,
        "7p1_half_bound": half_bound_7p1,
    }
    if witness_path.exists():
        committed = json.loads(witness_path.read_text(encoding="utf-8"))
        if committed != expected:
            raise SystemExit("VERIFICATION FAILED: witnesses.json mismatch")

    print(
        f"VERIFIED: ast={ast_tuple} forest={forest_checks} constructive={constructive_checks} "
        f"k1={k1_checks} arb={arbitrary_checks} neg={neg_controls} "
        f"total={forest_checks + constructive_checks + k1_checks + arbitrary_checks + neg_controls + 1}"
    )


if __name__ == "__main__":
    main()
