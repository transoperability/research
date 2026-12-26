import ast
import json
from pathlib import Path
import sys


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
        done = True
        rem_pos = 0
        for x in rem:
            if x > 0:
                done = False
                rem_pos += x
        if done:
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
    R = 1
    while not can_burn_forest(arms, R, W):
        R += 1
    return R


def can_burn_spider(arms, R, W0, W):
    offsets = []
    cur = 1
    for l in arms:
        offsets.append(cur)
        cur += l
    full_mask = (1 << cur) - 1
    round_masks = []
    for t in range(1, R + 1):
        r = int_floor_div(R - t, W)
        masks_t = set()
        m = 1
        if R - t >= W0:
            rho0 = 1 + int_floor_div(R - t - W0, W)
            for i, l in enumerate(arms):
                lim = l if l < rho0 else rho0
                for x in range(1, lim + 1):
                    m |= 1 << (offsets[i] + x - 1)
        masks_t.add(m)
        for i, l in enumerate(arms):
            for d in range(1, l + 1):
                m = 0
                lo = 1 if 1 > d - r else d - r
                hi = l if l < d + r else d + r
                for x in range(lo, hi + 1):
                    m |= 1 << (offsets[i] + x - 1)
                if d <= r:
                    m |= 1
                if R - t >= d * W + W0:
                    rho = 1 + int_floor_div(R - t - d * W - W0, W)
                    for j, lj in enumerate(arms):
                        if j == i:
                            continue
                        lim = lj if lj < rho else rho
                        for x in range(1, lim + 1):
                            m |= 1 << (offsets[j] + x - 1)
                masks_t.add(m)
        mlist = list(masks_t)
        pruned = []
        for a in mlist:
            dominated = False
            for b in mlist:
                if a != b and (a & b) == a:
                    dominated = True
                    break
            if not dominated:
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


def b_spider(arms, W0, W):
    R = 1
    while not can_burn_spider(arms, R, W0, W):
        R += 1
    return R


def main():
    ast_tuple = audit_ast(__file__)
    if ast_tuple != (0, 0, 0, 0, 0, 0, 0):
        raise RuntimeError(f"AST audit failed: {ast_tuple}")

    mono_checks = 0
    dichotomy_checks = 0
    witness_checks = 0
    neg_controls = 0

    # 1. Exhaustive dichotomy & monotonicity checks on 3-arm spiders (l_1 <= 6, W in {1,2})
    for a1 in range(1, 7):
        for a2 in range(1, a1 + 1):
            for a3 in range(1, a2 + 1):
                arms = (a1, a2, a3)
                for W in (1, 2):
                    Rp = b_forest(arms, W)
                    c_Rp = cap_W(Rp, W)
                    expected_heavy = Rp + 1 if sum(arms) == c_Rp else Rp
                    prev_b = 0
                    for W0 in range(1, Rp + 3):
                        b_val = b_spider(arms, W0, W)
                        if b_val < prev_b:
                            raise RuntimeError(f"Monotonicity violated: {arms}, W={W}, W0={W0}")
                        prev_b = b_val
                        mono_checks += 1
                        if W0 >= Rp:
                            if b_val != expected_heavy:
                                raise RuntimeError(
                                    f"Dichotomy failed: {arms}, W={W}, W0={W0}, got={b_val}, exp={expected_heavy}"
                                )
                            dichotomy_checks += 1

    # 2. Specific witness and phase-transition checks
    witness_cases = [
        ((3, 1, 1), 2, 3, [3, 3, 4, 4, 4], 3),
        ((5, 3, 1), 1, 3, [3, 4, 4, 4, 4], 2),
        ((4, 3, 1), 2, 4, [4, 4, 4, 5, 5], 4),
        ((3, 3, 2), 2, 4, [4, 5, 5, 5, 5], 2),
        ((5, 4, 4), 2, 5, [5, 5, 6, 6, 6], 3),
        ((4, 4, 4), 1, 4, [4, 4, 4, 4, 4], None),
    ]
    witness_records = []
    for arms, W, exp_Rp, exp_seq, exp_W0_star in witness_cases:
        Rp = b_forest(arms, W)
        if Rp != exp_Rp:
            raise RuntimeError(f"Witness forest mismatch {arms}: {Rp} != {exp_Rp}")
        seq = [b_spider(arms, W0, W) for W0 in range(1, 6)]
        if seq != exp_seq:
            raise RuntimeError(f"Witness seq mismatch {arms}: {seq} != {exp_seq}")
        witness_checks += 1
        witness_records.append({
            "arms": list(arms),
            "W": W,
            "b_forest": Rp,
            "cap_W_Rp": cap_W(Rp, W),
            "zero_slack": sum(arms) == cap_W(Rp, W),
            "b_spider_W0_1_to_5": seq,
            "W0_star": exp_W0_star,
        })

    # 3. Negative controls
    # Zero-slack (4,3,1), W=2, W0=4 cannot burn in R'=4 rounds
    if can_burn_spider((4, 3, 1), 4, 4, 2):
        raise RuntimeError("Negative control 1 failed")
    neg_controls += 1
    # Zero-slack (5,3,1), W=1, W0=3 cannot burn in R'=3 rounds
    if can_burn_spider((5, 3, 1), 3, 3, 1):
        raise RuntimeError("Negative control 2 failed")
    neg_controls += 1

    witness_path = Path(__file__).resolve().parent.parent.joinpath("witnesses", "witnesses.json")
    expected = {
        "ast_audit": list(ast_tuple),
        "mono_checks": mono_checks,
        "dichotomy_checks": dichotomy_checks,
        "witness_checks": witness_checks,
        "neg_controls": neg_controls,
        "total_checks": mono_checks + dichotomy_checks + witness_checks + neg_controls + 1,
        "witnesses": witness_records,
    }
    if witness_path.exists():
        committed = json.loads(witness_path.read_text(encoding="utf-8"))
        if committed != expected:
            raise SystemExit("VERIFICATION FAILED: witnesses.json mismatch")

    print(
        f"VERIFIED: ast={ast_tuple} mono={mono_checks} dichotomy={dichotomy_checks} "
        f"witness={witness_checks} neg={neg_controls} "
        f"total={mono_checks + dichotomy_checks + witness_checks + neg_controls + 1}"
    )


if __name__ == "__main__":
    main()
