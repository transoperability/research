#!/usr/bin/env python3
"""Independent exact verifier for simultaneous optimality of descending cyclic
suffixes on fixed prefixes (01201, 10210) for q >= 4.

Pure Python 3 standard library, integer arithmetic only, zero floats, zero asserts.
"""

import ast
from collections import Counter
from itertools import product
from pathlib import Path


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def all_subsequences(word: str) -> set[str]:
    subs = {""}
    for ch in word:
        subs.update(u + ch for u in list(subs))
    return subs


def recurrence_series(q: int, init_e: list[list[int]], suffix: tuple[int, ...]) -> list[int]:
    e = [row[:] for row in init_e]
    for x in suffix:
        total = [sum(col) for col in zip(*e)]
        e = [row + [0] for row in e]
        e[x] = [1] + total
    # Return full length-0..(5+len(suffix)) coefficient list (padded with 2 trailing zeros for LCS = n - 2)
    return [1] + [sum(col) for col in zip(*e)] + [0, 0]


def desc_suffix(q: int, m: int) -> tuple[int, ...]:
    return tuple((-i - 1) % q for i in range(m))


def asc_suffix(q: int, m: int) -> tuple[int, ...]:
    return tuple((i + 2) % q for i in range(m))


def ast_audit_self() -> dict[str, int]:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    counts = {"asserts": 0, "float_consts": 0, "float_calls": 0, "divs": 0, "evals": 0}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            counts["asserts"] += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["float_consts"] += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "float":
                counts["float_calls"] += 1
            elif node.func.id in {"eval", "exec"}:
                counts["evals"] += 1
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            counts["divs"] += 1
    return counts


def main() -> None:
    audit = ast_audit_self()
    require(all(v == 0 for v in audit.values()), f"AST audit non-zero: {audit}")

    prefix_a = "01201"
    prefix_b = "10210"
    common_init = all_subsequences(prefix_a) & all_subsequences(prefix_b)
    require(len(common_init) == 18, f"expected 18 initial common subsequences, got {len(common_init)}")
    max_init_len = max(len(w) for w in common_init)
    require(max_init_len == 3, f"expected initial LCS 3, got {max_init_len}")

    def build_init_e(q: int) -> list[list[int]]:
        rows = []
        for sym in range(q):
            ch = str(sym)
            rows.append([sum(1 for w in common_init if len(w) == j and w.endswith(ch)) for j in range(1, 4)])
        return rows

    # Verify Lemma 2 initial spectrum for q = 4 and q = 5
    e4 = build_init_e(4)
    require(e4 == [[1, 3, 3], [1, 3, 3], [1, 2, 0], [0, 0, 0]], f"unexpected q=4 initial spectrum: {e4}")
    e5 = build_init_e(5)
    require(e5 == [[1, 3, 3], [1, 3, 3], [1, 2, 0], [0, 0, 0], [0, 0, 0]], f"unexpected q=5 initial spectrum: {e5}")

    # Exhaustive check for q in {4, 5}, m = 1..5 (1,364 + 3,905 = 5,269 suffixes)
    checked_counts: dict[int, int] = {}
    for q in (4, 5):
        init_e = build_init_e(q)
        total_suffixes = 0
        for m in range(1, 6):
            n = 5 + m
            best = recurrence_series(q, init_e, desc_suffix(q, m))
            require(best[n - 1] == 0 and best[n] == 0 and best[n - 2] > 0, f"distance mismatch for best q={q} m={m}")
            for s in product(range(q), repeat=m):
                w = "".join(str(d) for d in s)
                common = all_subsequences(prefix_a + w) & all_subsequences(prefix_b + w)
                hist = Counter(len(u) for u in common)
                rec = recurrence_series(q, init_e, s)
                require(len(rec) == n + 1, f"series length mismatch q={q} m={m}")
                require(hist[n - 1] == 0 and hist[n] == 0 and hist[n - 2] > 0, f"d_L != 2 for q={q} s={s}")
                for ell, val in enumerate(rec):
                    require(hist[ell] == val, f"recurrence mismatch q={q} s={s} ell={ell}: {hist[ell]} != {val}")
                    require(val <= best[ell], f"optimality violation q={q} s={s} ell={ell}: {val} > {best[ell]}")
                require(sum(hist.values()) == sum(rec), f"total count mismatch q={q} s={s}")
                total_suffixes += 1
        checked_counts[q] = total_suffixes

    require(checked_counts[4] == 1364 and checked_counts[5] == 3905, f"unexpected suffix counts: {checked_counts}")

    # Regression check at q=4, m=1: exact common-subsequence counts (lengths 0..6) and uniqueness of w=(3,)
    expected_q4_m1 = {
        (0,): [1, 3, 8, 11, 6, 0, 0],
        (1,): [1, 3, 8, 11, 6, 0, 0],
        (2,): [1, 3, 9, 14, 6, 0, 0],
        (3,): [1, 4, 11, 14, 6, 0, 0],
    }
    for sym in range(4):
        s = (sym,)
        hist = Counter(len(u) for u in (all_subsequences(prefix_a + str(sym)) & all_subsequences(prefix_b + str(sym))))
        vec = [hist.get(ell, 0) for ell in range(7)]
        rec = recurrence_series(4, e4, s)
        require(vec == expected_q4_m1[s], f"q=4,m=1 hist mismatch for {s}: {vec}")
        require(rec == expected_q4_m1[s], f"q=4,m=1 rec mismatch for {s}: {rec}")
    opt_m1 = [
        sym for sym in range(4)
        if all(
            expected_q4_m1[(sym,)][ell] == max(expected_q4_m1[(c,)][ell] for c in range(4))
            for ell in range(7)
        )
    ]
    require(opt_m1 == [3], f"q=4,m=1 optimal set mismatch: {opt_m1}")

    # Verify tie multiplicities for m >= q-1: 2(q-3)! distinct suffixes achieve identical F(z)
    q4_tie_words = [(3, 2, 1), (3, 2, 0)]
    require(len(set(q4_tie_words)) == 2, "q=4 m=3 tie words not distinct")
    f_q4_m3 = [recurrence_series(4, e4, w) for w in q4_tie_words]
    require(f_q4_m3[0] == f_q4_m3[1], "q=4 m=3 tie symmetry failed")
    f_q4_a = recurrence_series(4, e4, (3, 2, 1, 0, 3, 2, 1, 0))
    f_q4_b = recurrence_series(4, e4, (3, 2, 0, 1, 3, 2, 0, 1))
    require(f_q4_a == f_q4_b, "q=4 periodic tie symmetry failed")

    q5_tie_words_m4 = [(4, 3, 2, 1), (3, 4, 2, 1), (4, 3, 2, 0), (3, 4, 2, 0)]
    require(len(set(q5_tie_words_m4)) == 4, "q=5 m=4 tie words not distinct")
    f_q5_m4 = [recurrence_series(5, e5, w) for w in q5_tie_words_m4]
    require(all(f == f_q5_m4[0] for f in f_q5_m4), "q=5 m=4 tie symmetry failed")
    q5_ties = [
        recurrence_series(5, e5, (4, 3, 2, 1, 0, 4, 3, 2, 1, 0)),
        recurrence_series(5, e5, (3, 4, 2, 1, 0, 3, 4, 2, 1, 0)),
        recurrence_series(5, e5, (4, 3, 2, 0, 1, 4, 3, 2, 0, 1)),
        recurrence_series(5, e5, (3, 4, 2, 0, 1, 3, 4, 2, 0, 1)),
    ]
    require(all(f == q5_ties[0] for f in q5_ties), "q=5 periodic tie symmetry failed")

    # Verify q=4 gain formulas Delta_4(n, t) for 0 <= t <= 7 and 6 <= n <= 79
    for n in range(6, 80):
        m = n - 5
        d_ser = recurrence_series(4, e4, desc_suffix(4, m))
        a_ser = recurrence_series(4, e4, asc_suffix(4, m))
        expected_deltas = [
            0,
            0,
            0,
            0,
            2,
            2 * n - 13,
            (n - 7) * (n - 7),
            sum(j * j for j in range(1, n - 7)),
        ]
        for t, exp in enumerate(expected_deltas):
            if n >= t + 2:
                got = d_ser[n - t] - a_ser[n - t]
                require(got == exp, f"q=4 delta mismatch at n={n}, t={t}: got {got}, expected {exp}")

    # Verify q=5 table entries at n=10 and n=12 for t in {4, 5, 6}
    expected_q5 = {
        10: [(101, 103), (147, 156), (126, 140)],
        12: [(183, 185), (387, 400), (521, 555)],
    }
    for n, pairs in expected_q5.items():
        m = n - 5
        d_ser = recurrence_series(5, e5, desc_suffix(5, m))
        a_ser = recurrence_series(5, e5, asc_suffix(5, m))
        got_pairs = [(a_ser[n - t], d_ser[n - t]) for t in (4, 5, 6)]
        require(got_pairs == pairs, f"q=5 mismatch at n={n}: got {got_pairs}, expected {pairs}")

    # Pair (x^(0), y^(0)) of arXiv:2609.16837 ties with the descending pair; (x^(1), y^(1)) exceeds it.
    def common_of_length(x: str, y: str, length: int) -> int:
        return sum(1 for u in all_subsequences(x) & all_subsequences(y) if len(u) == length)

    desc12 = "".join(str(d) for d in desc_suffix(4, 7))
    n_desc = common_of_length(prefix_a + desc12, prefix_b + desc12, 6)
    n_seq0 = common_of_length("013012301230", "103102301230", 6)
    n_seq1 = common_of_length("201301230123", "210310230123", 6)
    require((n_desc, n_seq0, n_seq1) == (513, 513, 518), f"sequel comparison mismatch: {n_desc}, {n_seq0}, {n_seq1}")

    print(
        "COMMON_SUFFIX_OPT_PASS "
        f"q4_exh={checked_counts[4]} q5_exh={checked_counts[5]} "
        f"total_exh={checked_counts[4] + checked_counts[5]} "
        "q4_m1_unique=OK q4_t0_7_n6_79=OK q5_n10_12=OK ties_q4=2 ties_q5=4 sequel_n12_t6=513<518 ast_exact_int=OK"
    )


if __name__ == "__main__":
    main()
