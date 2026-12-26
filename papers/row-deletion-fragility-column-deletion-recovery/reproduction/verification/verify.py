"""Pure-integer verifier for Roux row-deletion fragility and column-deletion recovery."""

import ast
import json
import sys
from itertools import combinations
from pathlib import Path


def load_ca(path):
    """Load a binary covering array from text (space-separated or compact)."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if " " in lines[0]:
        return [[int(c) for c in row.split()] for row in lines]
    return [[int(c) for c in row] for row in lines]


def col_masks(A):
    """Return (N, k, M0, M1) bitmasks for columns of binary array A."""
    N = len(A)
    k = len(A[0])
    M1 = [0] * k
    for c in range(k):
        m = 0
        for r in range(N):
            if A[r][c]:
                m |= (1 << r)
        M1[c] = m
    full = (1 << N) - 1
    M0 = [full ^ m for m in M1]
    return N, k, M0, M1


def is_ca2(A, cols=None, skip_row=None):
    """Exact bitmask check for strength-2 binary covering array."""
    N, k, M0, M1 = col_masks(A)
    if cols is None:
        cols = list(range(k))
    row_mask = ((1 << N) - 1) ^ (0 if skip_row is None else (1 << skip_row))
    m0 = [M0[c] & row_mask for c in range(k)]
    m1 = [M1[c] & row_mask for c in range(k)]
    for c1, c2 in combinations(cols, 2):
        for x in (m0[c1], m1[c1]):
            for y in (m0[c2], m1[c2]):
                if not (x & y):
                    return False
    return True


def is_ca3(A, cols=None, skip_row=None):
    """Exact bitmask check for strength-3 binary covering array."""
    N, k, M0, M1 = col_masks(A)
    if cols is None:
        cols = list(range(k))
    row_mask = ((1 << N) - 1) ^ (0 if skip_row is None else (1 << skip_row))
    m0 = [M0[c] & row_mask for c in range(k)]
    m1 = [M1[c] & row_mask for c in range(k)]
    for c1, c2, c3 in combinations(cols, 3):
        a0, a1 = m0[c1], m1[c1]
        b0, b1 = m0[c2], m1[c2]
        d0, d1 = m0[c3], m1[c3]
        for x in (a0, a1):
            for y in (b0, b1):
                xy = x & y
                if not ((xy & d0) and (xy & d1)):
                    return False
    return True


def check_structure_premises(A29, A65, A66):
    """Verify Roux twin-pair block structure, sub-array strengths, and nested extensions."""
    checks = 0
    fails = 0

    # Upper block twin equality: A29[r][j] == A29[r][j+32] for r in 0..20, j in 0..31
    checks += 1
    if not all(A29[r][j] == A29[r][j + 32] for r in range(21) for j in range(32)):
        fails += 1

    # Lower block twin complement: A29[r][j+32] == 1 - A29[r][j] for r in 21..28, j in 0..31
    checks += 1
    if not all(A29[r][j + 32] == 1 - A29[r][j] for r in range(21, 29) for j in range(32)):
        fails += 1

    # A65 and A66 top-left 29x64 coincide identically with A29
    checks += 1
    if [row[:64] for row in A65[:29]] != A29 or [row[:64] for row in A66[:29]] != A29:
        fails += 1

    # M21 is CA(21; 3, 32, 2)
    M21 = [row[:32] for row in A29[:21]]
    checks += 1
    if not is_ca3(M21):
        fails += 1

    # M2 is CA(8; 2, 32, 2)
    M2 = [row[:32] for row in A29[21:]]
    checks += 1
    if not is_ca2(M2):
        fails += 1

    return checks, fails


def critical_triples_by_row(A):
    """Return list of sets row_edges[r] of triples uniquely covered by row r."""
    N, k, M0, M1 = col_masks(A)
    row_edges = [set() for _ in range(N)]
    for c1, c2, c3 in combinations(range(k), 3):
        a0, a1 = M0[c1], M1[c1]
        b0, b1 = M0[c2], M1[c2]
        d0, d1 = M0[c3], M1[c3]
        for x in (a0, a1):
            for y in (b0, b1):
                xy = x & y
                for z in (d0, d1):
                    m = xy & z
                    if m and (m & (m - 1)) == 0:
                        r = m.bit_length() - 1
                        row_edges[r].add((c1, c2, c3))
    return row_edges


def exact_bottom_row_recovery(A29, row_edges):
    """Verify exact bottom-row twin localization and Hall-expansion collapse delta(r)=32."""
    M2 = [row[:32] for row in A29[21:]]
    checks = 0
    fails = 0
    bottom_stats = []

    for r in range(8):
        abs_r = 21 + r
        edges = row_edges[abs_r]
        non_twin = 0
        for c1, c2, c3 in edges:
            if (c2 - c1 != 32) and (c3 - c1 != 32) and (c3 - c2 != 32):
                non_twin += 1
        checks += 1
        if non_twin != 0:
            fails += 1

        sub = [M2[i] for i in range(8) if i != r]
        adj = [0] * 32
        bad_pairs = 0
        for j1, j2 in combinations(range(32), 2):
            pats = set((row[j1], row[j2]) for row in sub)
            if len(pats) < 4:
                adj[j1] |= (1 << j2)
                adj[j2] |= (1 << j1)
                bad_pairs += 1

        best_T = [0]
        def mis_dfs(cand, sz):
            if sz + cand.bit_count() <= best_T[0]:
                return
            if not cand:
                best_T[0] = sz
                return
            v = (cand & -cand).bit_length() - 1
            mis_dfs(cand & ~(1 << v) & ~adj[v], sz + 1)
            mis_dfs(cand & ~(1 << v), sz)
        mis_dfs((1 << 32) - 1, 0)

        best_S = [32]
        def hall_dfs(cand, T_mask, T_sz, blk_mask):
            U_max = 32 - T_sz - (blk_mask & ~T_mask).bit_count()
            if 32 + T_sz + cand.bit_count() <= best_S[0]:
                return
            cur_S = 2 * T_sz + U_max
            if cur_S > best_S[0]:
                best_S[0] = cur_S
            if not cand:
                return
            v = (cand & -cand).bit_length() - 1
            hall_dfs(cand & ~(1 << v) & ~adj[v], T_mask | (1 << v), T_sz + 1, blk_mask | adj[v])
            hall_dfs(cand & ~(1 << v), T_mask, T_sz, blk_mask)
        hall_dfs((1 << 32) - 1, 0, 0, 0)

        # Positive control: left half (columns 0..31) is CA(28; 3, 32, 2)
        checks += 1
        if not is_ca3(A29, cols=list(range(32)), skip_row=abs_r):
            fails += 1

        delta = 64 - best_S[0]
        checks += 1
        if delta != 32:
            fails += 1

        bottom_stats.append({
            "row": abs_r,
            "crit_triples": len(edges),
            "non_twin_triples": non_twin,
            "bad_pairs": bad_pairs,
            "alpha_G": best_T[0],
            "delta": delta,
        })

    return checks, fails, bottom_stats


def top_row_recovery(A29, row_edges):
    """Compute and verify constructive column-deletion recovery for all 21 top rows."""
    checks = 0
    fails = 0
    top_stats = []
    for r in range(21):
        edges = list(row_edges[r])
        rem = edges[:]
        del_cols = []
        while rem:
            cnt = [0] * 64
            for a, b, c in rem:
                cnt[a] += 1
                cnt[b] += 1
                cnt[c] += 1
            best_c = max(range(64), key=lambda x: cnt[x])
            del_cols.append(best_c)
            rem = [e for e in rem if best_c not in e]
        keep_cols = [c for c in range(64) if c not in del_cols]
        checks += 1
        if not is_ca3(A29, cols=keep_cols, skip_row=r):
            fails += 1
        top_stats.append({
            "row": r,
            "crit_triples": len(edges),
            "greedy_delta": len(del_cols),
            "surviving_cols": len(keep_cols),
        })
    return checks, fails, top_stats


def check_a66_row29_lower_bound(A66):
    """Verify two disjoint missing triples after deleting row 29 from A_66."""
    sub = [A66[i] for i in range(29)]
    t1, p1 = (1, 2, 64), (0, 1, 1)
    t2, p2 = (0, 7, 65), (1, 1, 1)
    checks = 3
    fails = 0
    if p1 in {(row[t1[0]], row[t1[1]], row[t1[2]]) for row in sub}:
        fails += 1
    if p2 in {(row[t2[0]], row[t2[1]], row[t2[2]]) for row in sub}:
        fails += 1
    if not set(t1).isdisjoint(set(t2)):
        fails += 1
    return checks, fails


def check_a65_a66_row_deletion(A65, A66):
    """Verify row-30 recovery (deriving delta from checks) and bottom-row twin caps."""
    checks = 0
    fails = 0
    ext_stats = {}

    for label, A in [("A65", A65), ("A66", A66)]:
        k = len(A[0])
        keep_64 = list(range(64))
        ok_64 = is_ca3(A, cols=keep_64, skip_row=29)
        checks += 1
        if not ok_64:
            fails += 1

        # Negative check: keeping column 64 after deleting row 29 fails
        ok_65 = is_ca3(A, cols=list(range(65)), skip_row=29)
        checks += 1
        if ok_65:
            fails += 1

        if label == "A65":
            row29_delta = 1 if (ok_64 and not ok_65) else -1
        else:
            lb_checks, lb_fails = check_a66_row29_lower_bound(A)
            checks += lb_checks
            fails += lb_fails
            row29_delta = 2 if (ok_64 and not ok_65 and lb_fails == 0) else -1

        caps = []
        for r in range(21, 29):
            sub = [A[i] for i in range(30) if i != r]
            adj = [0] * 32
            for j1, j2 in combinations(range(32), 2):
                ok = True
                for a, b, c in ((j1, j1 + 32, j2), (j1, j1 + 32, j2 + 32), (j2, j2 + 32, j1), (j2, j2 + 32, j1 + 32)):
                    if len(set((row[a], row[b], row[c]) for row in sub)) < 8:
                        ok = False
                        break
                if not ok:
                    adj[j1] |= (1 << j2)
                    adj[j2] |= (1 << j1)
            best = [0]
            def mis(cand, sz):
                if sz + cand.bit_count() <= best[0]:
                    return
                if not cand:
                    best[0] = sz
                    return
                v = (cand & -cand).bit_length() - 1
                mis(cand & ~(1 << v) & ~adj[v], sz + 1)
                mis(cand & ~(1 << v), sz)
            mis((1 << 32) - 1, 0)
            checks += 1
            if best[0] > 15:
                fails += 1
            caps.append({"row": r, "max_surviving_twins": best[0]})

        ext_stats[label] = {
            "total_cols": k,
            "row29_delta": row29_delta,
            "bottom_twin_caps": caps,
        }
    return checks, fails, ext_stats


def check_upper_rows_delete_sets(A29, ds_path):
    """Verify 28-column deletion sets for upper rows 0..8 restore CA(28; 3, 36, 2)."""
    data = json.loads(ds_path.read_text(encoding="utf-8"))
    checks = 0
    fails = 0
    for r in range(9):
        del_cols = data[str(r)]
        del_set = set(del_cols)
        valid_set = (
            len(del_cols) == 28
            and len(del_set) == 28
            and all(isinstance(c, int) and 0 <= c < 64 for c in del_cols)
        )
        keep_cols = [c for c in range(64) if c not in del_set]
        checks += 1
        if not (valid_set and is_ca3(A29, cols=keep_cols, skip_row=r)):
            fails += 1
    return checks, fails


def ast_audit(path):
    """Verify pure-integer AST 7-Zero compliance on this script."""
    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source)
    counts = {
        "floats": 0,
        "divs": 0,
        "mods": 0,
        "asserts": 0,
        "eval_exec": 0,
        "round_complex": 0,
        "file_writes": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["floats"] += 1
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            counts["divs"] += 1
        if isinstance(node, ast.Mod):
            counts["mods"] += 1
        if isinstance(node, ast.Assert):
            counts["asserts"] += 1
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("float",):
                    counts["floats"] += 1
                if node.func.id in ("eval", "exec", "compile", "__import__"):
                    counts["eval_exec"] += 1
                if node.func.id in ("round", "complex"):
                    counts["round_complex"] += 1
                if node.func.id == "open":
                    for arg in node.args[1:2]:
                        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                            if any(ch in arg.value for ch in ("w", "a", "x", "+")):
                                counts["file_writes"] += 1
                    for kw in node.keywords:
                        if kw.arg == "mode" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
                            if any(ch in kw.value.value for ch in ("w", "a", "x", "+")):
                                counts["file_writes"] += 1
            elif isinstance(node.func, ast.Attribute):
                if node.func.attr in ("write_text", "write_bytes", "writelines", "write"):
                    counts["file_writes"] += 1
    return counts


def run_suite(root, tamper=False):
    A29 = load_ca(root.joinpath("witnesses", "CA_29_3_64_2.txt"))
    A65 = load_ca(root.joinpath("witnesses", "CA_30_3_65_2.txt"))
    A66 = load_ca(root.joinpath("witnesses", "CA_30_3_66_2.txt"))

    if tamper:
        A29[21][0] ^= 1

    checks = 0
    fails = 0
    for arr in (A29, A65, A66):
        checks += 1
        if not is_ca3(arr):
            fails += 1

    c0, f0 = check_structure_premises(A29, A65, A66)
    row_edges = critical_triples_by_row(A29)
    c1, f1, bot = exact_bottom_row_recovery(A29, row_edges)
    c2, f2, top = top_row_recovery(A29, row_edges)
    c3, f3, ext = check_a65_a66_row_deletion(A65, A66)
    c4, f4 = check_upper_rows_delete_sets(
        A29, root.joinpath("witnesses", "upper_rows_delete_sets.json")
    )
    counts = ast_audit(__file__)
    ast_sum = sum(counts.values())

    total_checks = checks + c0 + c1 + c2 + c3 + c4 + 1
    total_fails = fails + f0 + f1 + f2 + f3 + f4 + (0 if ast_sum == 0 else 1)

    witness_path = root.joinpath("witnesses", "roux_row_deletion_witnesses.json")
    recorded = json.loads(witness_path.read_text(encoding="utf-8"))
    computed = {
        "c29_bottom_rows": bot,
        "c29_top_rows": top,
        "extensions_row_deletion": ext,
        "ast_7_zero": counts,
    }
    matched = (computed == recorded)
    return total_checks, total_fails, matched, counts


def main():
    args = sys.argv[1:]
    if not args:
        tamper = False
    elif args == ["--negative"]:
        tamper = True
    else:
        print(f"USAGE: python3 {Path(__file__).name} [--negative]")
        return 2

    root = Path(__file__).resolve().parents[1]
    total_checks, total_fails, matched, counts = run_suite(root, tamper=tamper)

    if tamper:
        if total_fails > 0 or not matched:
            print(f"NEGATIVE_CHECK_CAUGHT checks={total_checks} fails={total_fails} match={matched}")
            return 1
        print(f"NEGATIVE_CHECK_MISSED checks={total_checks} fails={total_fails}")
        return 0

    if not matched or total_fails != 0:
        print(f"FAIL checks={total_checks} fails={total_fails} match={matched}")
        return 1

    print(
        f"ROUX_ROW_DELETION_PASS checks={total_checks} fails={total_fails} "
        f"ast_zero={tuple(counts.values())}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
