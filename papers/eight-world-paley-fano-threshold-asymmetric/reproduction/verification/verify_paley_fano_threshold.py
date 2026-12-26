#!/usr/bin/env python3
"""Exact-integer verifier for the eight-world Paley-Fano threshold of
Delta^{>,2} p -> Delta^> p in asymmetric-kernel non-contingency logic.

Pure Python 3 standard library, exact integer arithmetic only, zero asserts.
"""

import ast
from itertools import permutations
import pathlib


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(msg)


def ast_audit_self() -> dict:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    counts = {
        "float_lit": 0,
        "float_call": 0,
        "assert": 0,
        "div": 0,
        "floordiv": 0,
        "eval_exec": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_lit"] += 1
        elif isinstance(node, ast.Assert):
            counts["assert"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts["div"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            counts["floordiv"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_call"] += 1
            elif node.func.id in ("eval", "exec"):
                counts["eval_exec"] += 1
    require(all(v == 0 for v in counts.values()), f"AST audit failed: {counts}")
    return counts


def popcount(x: int) -> int:
    return x.bit_count()


def eval_axioms(n: int, out_masks: list) -> dict:
    full = (1 << n) - 1
    res = {"d1": True, "d2": True, "d2_to_d1": True, "d1_to_d2": True}
    for val in range(1 << n):
        d1 = 0
        for u in range(n):
            m = out_masks[u]
            if (m & val) == 0 or (m & val) == m:
                d1 |= 1 << u
        d2 = 0
        for u in range(n):
            m = out_masks[u]
            if (m & d1) == 0 or (m & d1) == m:
                d2 |= 1 << u
        if d1 != full:
            res["d1"] = False
        if d2 != full:
            res["d2"] = False
        if (d2 & (full ^ d1)) != 0:
            res["d2_to_d1"] = False
        if (d1 & (full ^ d2)) != 0:
            res["d1_to_d2"] = False
    return res


def check_d2_to_d1(n: int, out_masks: list) -> tuple:
    forks = [w for w in range(n) if popcount(out_masks[w]) >= 2]
    if not forks:
        return True, False
    for val in range(1 << (n - 1)):
        d1 = 0
        for u in range(n):
            m = out_masks[u]
            if (m & val) == 0 or (m & val) == m:
                d1 |= 1 << u
        for w in forks:
            if (d1 >> w) & 1:
                continue
            m = out_masks[w]
            if (m & d1) == 0 or (m & d1) == m:
                return False, False
    return True, True


def build_qr7() -> list:
    out = [0] * 7
    for i in range(7):
        for d in (1, 2, 4):
            out[i] |= 1 << ((i + d) % 7)
    return out


def is_isomorphic(n: int, a: list, b: list) -> bool:
    for p in permutations(range(n)):
        ok = True
        for i in range(n):
            mapped = 0
            mi = a[i]
            for j in range(n):
                if (mi >> j) & 1:
                    mapped |= 1 << p[j]
            if mapped != b[p[i]]:
                ok = False
                break
        if ok:
            return True
    return False


def main() -> None:
    audit = ast_audit_self()

    # 1. Handshaking bound 6k <= k(k-1) <=> k >= 7 and probabilistic inequality (1+d) <= 2^(d-1) for d >= 3
    for k in range(1, 7):
        require(6 * k > k * (k - 1), f"handshaking unexpected at k={k}")
    require(6 * 7 == 7 * 6, "handshaking equality failed at k=7")
    for d in range(3, 21):
        require(1 + d <= (1 << (d - 1)), f"probabilistic bound failed at d={d}")
        require(1 + d > 1, f"empty-coloring bound failed at d={d}")

    # 2. Paley tournament QR_7: |Aut(QR_7)| = 21, Fano counterexample V = {1, 3} at w = 0
    qr7 = build_qr7()
    for i in range(7):
        require(((qr7[i] >> i) & 1) == 0, "QR_7 not irreflexive")
        require(popcount(qr7[i]) == 3, "QR_7 not 3-regular")
        for j in range(7):
            if i != j:
                e_ij = (qr7[i] >> j) & 1
                e_ji = (qr7[j] >> i) & 1
                require(e_ij + e_ji == 1, "QR_7 not a tournament")

    aut_qr7 = 0
    for p in permutations(range(7)):
        ok = True
        for i in range(7):
            mapped = 0
            mi = qr7[i]
            for j in range(7):
                if (mi >> j) & 1:
                    mapped |= 1 << p[j]
            if mapped != qr7[p[i]]:
                ok = False
                break
        if ok:
            aut_qr7 += 1
    require(aut_qr7 == 21, f"unexpected |Aut(QR_7)|={aut_qr7}")

    # Explicit Fano counterexample V = {1, 3} on QR_7
    v_fano = (1 << 1) | (1 << 3)
    for u in (0, 1, 2, 4):
        mu = qr7[u]
        inter = mu & v_fano
        require(inter != 0 and inter != mu, f"Fano witness did not split A({u})")

    # 3. Exhaustive n=7 locally-C3 3-regular tournament enumeration (2^12 = 4096 completions)
    pairs = [(u, v) for u in (1, 2, 3) for v in (4, 5, 6)] + [(4, 5), (5, 6), (4, 6)]
    c3_count = 0
    iso_count = 0
    sep_n7 = 0
    for bits in range(1 << len(pairs)):
        m = [0] * 7
        m[0] = (1 << 1) | (1 << 2) | (1 << 3)
        m[4] |= 1
        m[5] |= 1
        m[6] |= 1
        m[1] |= 1 << 2
        m[2] |= 1 << 3
        m[3] |= 1 << 1
        for k, (u, v) in enumerate(pairs):
            if (bits >> k) & 1:
                m[u] |= 1 << v
            else:
                m[v] |= 1 << u
        if any(popcount(x) != 3 for x in m):
            continue
        locally_c3 = True
        for w in range(7):
            nbrs = [u for u in range(7) if (m[w] >> u) & 1]
            for x in nbrs:
                if not any((m[u] >> x) & 1 for u in nbrs):
                    locally_c3 = False
                    break
            if not locally_c3:
                break
        if locally_c3:
            c3_count += 1
            if is_isomorphic(7, m, qr7):
                iso_count += 1
            _, is_sep = check_d2_to_d1(7, m)
            if is_sep:
                sep_n7 += 1
    require(c3_count == 6 and iso_count == 6 and sep_n7 == 0,
            f"n=7 locally-C3 check failed: c3={c3_count} iso={iso_count} sep={sep_n7}")

    # 4. Exhaustive n=8 |F|=7 attachment check (128 deg0 + 448 deg1 = 576 configs)
    seps_n8 = []
    for mask in range(1 << 7):
        m = list(qr7) + [0]
        for i in range(7):
            if (mask >> i) & 1:
                m[i] |= 1 << 7
        _, is_sep = check_d2_to_d1(8, m)
        if is_sep:
            seps_n8.append(("deg0", mask))
    for target in range(7):
        others = [i for i in range(7) if i != target]
        for mask in range(1 << 6):
            m = list(qr7) + [1 << target]
            for idx, i in enumerate(others):
                if (mask >> idx) & 1:
                    m[i] |= 1 << 7
            _, is_sep = check_d2_to_d1(8, m)
            if is_sep:
                seps_n8.append(("deg1", target, mask))
    require(seps_n8 == [("deg0", 127)], f"n=8 uniqueness failed: {seps_n8}")

    # 5. Full 4-axiom profile and exact fiber counts for QR_7_hat
    qr7_hat = [qr7[i] | (1 << 7) for i in range(7)] + [0]
    prof = eval_axioms(8, qr7_hat)
    require(prof == {"d1": False, "d2": False, "d2_to_d1": True, "d1_to_d2": False},
            f"QR_7_hat 4-axiom profile mismatch: {prof}")

    fact8 = 1
    for i in range(2, 9):
        fact8 *= i
    labeled_ori = 1920
    require(labeled_ori * aut_qr7 == fact8, "labeled oriented graph count mismatch")
    arc_count = sum(popcount(x) for x in qr7_hat)
    require(arc_count == 28, f"unexpected arc_count={arc_count}")
    fiber_size = 1 << (36 - arc_count)
    require(fiber_size == 256, f"unexpected fiber_size={fiber_size}")
    labeled_frames = labeled_ori * fiber_size
    require(labeled_frames == 491520, f"unexpected labeled_frames={labeled_frames}")

    # 6. Negative controls on QR_7_hat: deleting any sink arc (7) or reversing any QR_7 arc (21) breaks axiom
    nc1_broken = 0
    for i in range(7):
        m = list(qr7_hat)
        m[i] ^= 1 << 7
        _, is_sep = check_d2_to_d1(8, m)
        require(not is_sep, f"NC1 failed: deleting ({i},7) still separates")
        nc1_broken += 1

    nc2_broken = 0
    for i in range(7):
        for j in range(7):
            if (qr7[i] >> j) & 1:
                m = list(qr7_hat)
                m[i] ^= 1 << j
                m[j] |= 1 << i
                _, is_sep = check_d2_to_d1(8, m)
                require(not is_sep, f"NC2 failed: reversing ({i},{j}) still separates")
                nc2_broken += 1
    require(nc1_broken == 7 and nc2_broken == 21, "NC counts mismatch")

    # 7. Positive controls at n=9 and n=10 (adding isolated vertices to QR_7_hat)
    qr7_hat_9 = qr7_hat + [0]
    ok9, sep9 = check_d2_to_d1(9, qr7_hat_9)
    require(ok9 and sep9, "n=9 realization failed")
    qr7_hat_10 = qr7_hat + [0, 0]
    ok10, sep10 = check_d2_to_d1(10, qr7_hat_10)
    require(ok10 and sep10, "n=10 realization failed")

    print(
        "PALEY_FANO_THRESHOLD_PASS "
        f"ast_exact_int={audit} "
        f"aut_qr7={aut_qr7} n7_c3={c3_count}/6_iso_qr7 n7_sep={sep_n7} "
        f"n8_attach_checked=576 n8_unique_sep=1(QR7_hat) "
        f"labeled_ori={labeled_ori} fiber={fiber_size} labeled_frames={labeled_frames} "
        f"nc1_sink_del={nc1_broken}/7 nc2_arc_rev={nc2_broken}/21 n9_10_realized=OK"
    )


if __name__ == "__main__":
    main()
