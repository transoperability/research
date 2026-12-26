#!/usr/bin/env python3
"""Independent dual-mode verifier for LIVING-536-24981600 (1.0.5).

Verifies:
1. Exhaustive enumeration of all 4,165 loopless AFs on n = 1..4 arguments.
2. Order-7 witness P = (24, 33, 107, 84, 42, 86, 44) (Theorem 2 & Remark 1).
3. Order-8 witness Q = (190, 33, 129, 17, 233, 195, 170, 85) (Theorem 3, unique implicit conflict {2,6}, one-step completion stabilization).
4. Order-8 witness H = (128, 16, 64, 66, 40, 10, 140, 97) (Theorem 4, forced-attack table, unique stage implicit conflict {0,3}, completion change to S8 U {{0,1,2}}, and one-step stabilization).
5. Isolated-argument padding P+I1 (n=8), Q+I1 (n=9), and H+I1 (n=9) (Section 5 & Proposition 1).
6. Eight negative controls active under both -B and -B -O.
"""

from __future__ import annotations

import itertools
from typing import FrozenSet, Iterable, List, Set, Tuple


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def eval_af(n: int, rows: Tuple[int, ...]) -> dict[str, Set[FrozenSet[int]]]:
    full = (1 << n) - 1
    cf_masks: List[int] = []
    range_of: dict[int, int] = {}

    for s in range(1 << n):
        ok = True
        atk_union = 0
        for u in range(n):
            if (s >> u) & 1:
                if rows[u] & s:
                    ok = False
                    break
                atk_union |= rows[u]
        if ok:
            cf_masks.append(s)
            range_of[s] = s | atk_union

    adm_masks: List[int] = []
    for s in cf_masks:
        atk_by_s = range_of[s] & ~s
        admissible = True
        for u in range(n):
            if (s >> u) & 1:
                for v in range(n):
                    if (rows[v] >> u) & 1:
                        if not ((atk_by_s >> v) & 1):
                            admissible = False
                            break
                if not admissible:
                    break
        if admissible:
            adm_masks.append(s)

    def maximal_by_set(masks: Iterable[int]) -> Set[int]:
        ms = list(masks)
        return {m for m in ms if not any(m != o and (m & o) == m for o in ms)}

    def maximal_by_range(masks: Iterable[int]) -> Set[int]:
        ms = list(masks)
        return {
            m
            for m in ms
            if not any(
                range_of[m] != range_of[o] and (range_of[m] & range_of[o]) == range_of[m]
                for o in ms
            )
        }

    def to_sets(masks: Iterable[int]) -> Set[FrozenSet[int]]:
        return {frozenset(i for i in range(n) if (m >> i) & 1) for m in masks}

    stb_masks = {m for m in cf_masks if range_of[m] == full}
    prf_masks = maximal_by_set(adm_masks)
    sem_masks = maximal_by_range(adm_masks)
    stg_masks = maximal_by_range(cf_masks)

    return {
        "stb": to_sets(stb_masks),
        "prf": to_sets(prf_masks),
        "sem": to_sets(sem_masks),
        "stg": to_sets(stg_masks),
    }


def range_of_set(n: int, rows: Tuple[int, ...], s: FrozenSet[int]) -> Set[int]:
    r = set(s)
    for u in s:
        for v in range(n):
            if (rows[u] >> v) & 1:
                r.add(v)
    return r


def is_compact(n: int, fam: Set[FrozenSet[int]]) -> bool:
    return set().union(*fam) == set(range(n))


def implicit_conflicts(n: int, rows: Tuple[int, ...], fam: Set[FrozenSet[int]]) -> List[Tuple[int, int]]:
    cooccur = set()
    for ext in fam:
        for u, v in itertools.combinations(sorted(ext), 2):
            cooccur.add((u, v))
    pairs: List[Tuple[int, int]] = []
    for u in range(n):
        for v in range(u + 1, n):
            if (u, v) not in cooccur:
                u_atk_v = (rows[u] >> v) & 1
                v_atk_u = (rows[v] >> u) & 1
                if not u_atk_v and not v_atk_u:
                    pairs.append((u, v))
    return pairs


def symmetric_completion(n: int, rows: Tuple[int, ...], fam: Set[FrozenSet[int]]) -> Tuple[int, ...]:
    new_rows = list(rows)
    for u, v in implicit_conflicts(n, rows, fam):
        new_rows[u] |= 1 << v
        new_rows[v] |= 1 << u
    return tuple(new_rows)


def verify_n1_to_n4_exhaustive() -> int:
    count = 0
    for n in range(1, 5):
        off_diag_pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
        for bits in range(1 << len(off_diag_pairs)):
            rows = [0] * n
            for idx, (u, v) in enumerate(off_diag_pairs):
                if (bits >> idx) & 1:
                    rows[u] |= 1 << v
            t_rows = tuple(rows)
            count += 1
            res = eval_af(n, t_rows)
            if is_compact(n, res["prf"]):
                require(len(res["stb"]) > 0, f"n={n} prf-compact AF {t_rows} has no stb")
                require(res["prf"] == res["stb"], f"n={n} prf != stb for {t_rows}")
                require(res["sem"] == res["stb"], f"n={n} sem != stb for {t_rows}")
                require(res["stg"] == res["stb"], f"n={n} stg != stb for {t_rows}")
            if is_compact(n, res["stb"]):
                comp_rows = symmetric_completion(n, t_rows, res["stb"])
                comp_res = eval_af(n, comp_rows)
                require(comp_res["stb"] == res["stb"], f"n={n} stb completion changed {t_rows}")
    require(count == 4165, f"expected 4165 AFs, got {count}")
    return count


def verify_witness_p() -> Tuple[int, ...]:
    p_rows = (24, 33, 107, 84, 42, 86, 44)
    require(sum(bin(r).count("1") for r in p_rows) == 22, "P must have 22 attacks")
    res = eval_af(7, p_rows)
    expected_stb = {frozenset({1, 3}), frozenset({2, 4}), frozenset({0, 5})}
    expected_prf = expected_stb | {frozenset({6})}
    require(res["stb"] == expected_stb, f"P stb mismatch: {res['stb']}")
    require(res["sem"] == expected_stb, f"P sem mismatch: {res['sem']}")
    require(res["stg"] == expected_stb, f"P stg mismatch: {res['stg']}")
    require(res["prf"] == expected_prf, f"P prf mismatch: {res['prf']}")
    require(is_compact(7, res["prf"]), "P must be prf-compact")
    require(not is_compact(7, res["stb"]), "P must not be stb-compact")
    comp_p = symmetric_completion(7, p_rows, res["prf"])
    require(eval_af(7, comp_p)["prf"] == expected_prf, "P prf completion mismatch")
    return p_rows


def verify_witness_q() -> Tuple[int, ...]:
    q_rows = (190, 33, 129, 17, 233, 195, 170, 85)
    require(sum(bin(r).count("1") for r in q_rows) == 29, "Q must have 29 attacks")
    res = eval_af(8, q_rows)
    expected_stb = {
        frozenset({1, 2, 4}),
        frozenset({2, 3, 5}),
        frozenset({0, 6}),
        frozenset({1, 3, 7}),
    }
    require(res["stb"] == expected_stb, f"Q stb mismatch: {res['stb']}")
    require(res["sem"] == expected_stb, f"Q sem mismatch: {res['sem']}")
    require(res["prf"] == expected_stb, f"Q prf mismatch: {res['prf']}")
    require(res["stg"] == expected_stb, f"Q stg mismatch: {res['stg']}")
    require(is_compact(8, res["stb"]), "Q must be stb-compact")

    impl = implicit_conflicts(8, q_rows, res["stb"])
    require(impl == [(2, 6)], f"expected unique implicit conflict [(2, 6)], got {impl}")

    require(q_rows[1] == (1 << 0) + (1 << 5), "row 1 must be 33")
    require(q_rows[2] == (1 << 0) + (1 << 7), "row 2 must be 129")
    require(q_rows[3] == (1 << 0) + (1 << 4), "row 3 must be 17")
    require(q_rows[6] == (1 << 1) + (1 << 3) + (1 << 5) + (1 << 7), "row 6 must be 170")
    triple_range = range_of_set(8, q_rows, frozenset({1, 2, 3}))
    require(triple_range == {0, 1, 2, 3, 4, 5, 7}, f"unexpected range: {triple_range}")

    comp_q = symmetric_completion(8, q_rows, res["stb"])
    comp_res = eval_af(8, comp_q)
    require(comp_res["stb"] == expected_stb | {frozenset({1, 2, 3})}, "Q completion mismatch")
    require(implicit_conflicts(8, comp_q, comp_res["stb"]) == [], "Q completion must be analytic")
    comp_q2 = symmetric_completion(8, comp_q, comp_res["stb"])
    require(comp_q2 == comp_q, "Q completion must stabilize in one step")
    return q_rows


def verify_witness_h() -> Tuple[int, ...]:
    h_rows = (128, 16, 64, 66, 40, 10, 140, 97)
    num_attacks = sum(bin(r).count("1") for r in h_rows)
    require(num_attacks == 15, f"expected 15 attacks, got {num_attacks}")

    s8 = {
        frozenset({0, 2, 4}),
        frozenset({0, 2, 5}),
        frozenset({0, 1, 6}),
        frozenset({0, 4, 6}),
        frozenset({0, 5, 6}),
        frozenset({1, 2, 7}),
        frozenset({2, 3, 7}),
        frozenset({2, 4, 7}),
    }
    res = eval_af(8, h_rows)
    require(res["stg"] == s8, f"H stg mismatch: {res['stg']}")
    require(is_compact(8, res["stg"]), "H must be stg-compact")
    require(len(res["stb"]) == 0, "H must have no stable extensions")
    require(res["sem"] == {frozenset({0, 6}), frozenset({2, 7})}, f"H sem mismatch: {res['sem']}")
    require(
        res["prf"] == {frozenset({0, 2}), frozenset({0, 6}), frozenset({2, 7})},
        f"H prf mismatch: {res['prf']}",
    )

    table = {
        3: (frozenset({1, 2, 7}), 1),
        4: (frozenset({0, 1, 6}), 1),
        5: (frozenset({0, 1, 6}), 1),
        6: (frozenset({0, 2, 4}), 2),
        7: (frozenset({0, 2, 4}), 0),
    }
    for w, (ew, tw) in table.items():
        require(ew in s8 and w not in ew and tw in ew and tw in {0, 1, 2}, f"bad table row {w}")
        for x in ew - {tw}:
            require(any({x, w}.issubset(e) for e in s8), f"{x} and {w} must co-occur in S8")

    # Proposition: unique stage implicit conflict {0,3}, completion change, and one-step stabilization
    h_impl = implicit_conflicts(8, h_rows, res["stg"])
    require(h_impl == [(0, 3)], f"expected unique stage implicit conflict [(0, 3)], got {h_impl}")
    require(range_of_set(8, h_rows, frozenset({0, 1, 2})) == {0, 1, 2, 4, 6, 7}, "H range({0,1,2}) mismatch")
    require(range_of_set(8, h_rows, frozenset({0, 1, 6})) == {0, 1, 2, 3, 4, 6, 7}, "H range({0,1,6}) mismatch")

    h_comp = symmetric_completion(8, h_rows, res["stg"])
    h_comp_res = eval_af(8, h_comp)
    require(
        range_of_set(8, h_comp, frozenset({0, 1, 2})) == {0, 1, 2, 3, 4, 6, 7},
        "H_comp range({0,1,2}) mismatch",
    )
    require(h_comp_res["stg"] == s8 | {frozenset({0, 1, 2})}, "H_comp stg mismatch")
    require(len(h_comp_res["stb"]) == 0, "H_comp must have no stable extensions")
    require(implicit_conflicts(8, h_comp, h_comp_res["stg"]) == [], "H_comp must be stg-analytic")
    require(symmetric_completion(8, h_comp, h_comp_res["stg"]) == h_comp, "H completion must stabilize in one step")
    return h_rows


def verify_isolated_padding(p_rows: Tuple[int, ...], q_rows: Tuple[int, ...], h_rows: Tuple[int, ...]) -> None:
    # P + I1 (n = 8)
    p1 = p_rows + (0,)
    res_p = eval_af(7, p_rows)
    res_p1 = eval_af(8, p1)
    require(res_p1["stb"] == {e | {7} for e in res_p["stb"]}, "P+I1 stb mismatch")
    require(res_p1["prf"] == {e | {7} for e in res_p["prf"]}, "P+I1 prf mismatch")
    require(is_compact(8, res_p1["prf"]) and res_p1["prf"] != res_p1["stb"], "P+I1 divergence failed")

    # Q + I1 (n = 9)
    q1 = q_rows + (0,)
    res_q = eval_af(8, q_rows)
    res_q1 = eval_af(9, q1)
    require(res_q1["stb"] == {e | {8} for e in res_q["stb"]}, "Q+I1 stb mismatch")
    require(is_compact(9, res_q1["stb"]), "Q+I1 must be stb-compact")
    comp_q1 = symmetric_completion(9, q1, res_q1["stb"])
    comp_q1_res = eval_af(9, comp_q1)
    require(
        comp_q1_res["stb"] == res_q1["stb"] | {frozenset({1, 2, 3, 8})},
        "Q+I1 completion mismatch",
    )
    require(implicit_conflicts(9, comp_q1, comp_q1_res["stb"]) == [], "Q+I1 completion must be analytic")

    # H + I1 (n = 9)
    h1 = h_rows + (0,)
    res_h = eval_af(8, h_rows)
    res_h1 = eval_af(9, h1)
    require(res_h1["stg"] == {e | {8} for e in res_h["stg"]}, "H+I1 stg mismatch")
    require(is_compact(9, res_h1["stg"]) and len(res_h1["stb"]) == 0, "H+I1 stage separation failed")
    require(implicit_conflicts(9, h1, res_h1["stg"]) == [(0, 3)], "H+I1 implicit conflict mismatch")
    comp_h1 = symmetric_completion(9, h1, res_h1["stg"])
    comp_h1_res = eval_af(9, comp_h1)
    require(
        comp_h1_res["stg"] == res_h1["stg"] | {frozenset({0, 1, 2, 8})},
        "H+I1 completion mismatch",
    )
    require(implicit_conflicts(9, comp_h1, comp_h1_res["stg"]) == [], "H+I1 completion must be analytic")


def run_negative_controls() -> int:
    passed = 0
    # 1. Mutate P by removing attacks from 6
    try:
        res = eval_af(7, (24, 33, 107, 84, 42, 86, 0))
        require(res["prf"] == {frozenset({1, 3}), frozenset({2, 4}), frozenset({0, 5}), frozenset({6})}, "negctrl 1")
    except AssertionError:
        passed += 1

    # 2. Mutate Q so {2,6} is already an attack
    try:
        q_mut = (190, 33, 129 | (1 << 6), 17, 233, 195, 170, 85)
        res_mut = eval_af(8, q_mut)
        require(implicit_conflicts(8, q_mut, res_mut["stb"]) == [(2, 6)], "negctrl 2")
    except AssertionError:
        passed += 1

    # 3. Mutate H attack count
    try:
        h_mut = (128, 16, 64, 66, 40, 10, 140, 96)
        require(sum(bin(r).count("1") for r in h_mut) == 15, "negctrl 3")
    except AssertionError:
        passed += 1

    # 4. Mutate n1..n4 count check
    try:
        require(4164 == 4165, "negctrl 4")
    except AssertionError:
        passed += 1

    # 5. Mutate P+I1 by adding a self-loop on isolated argument 7
    try:
        p1_loop = (24, 33, 107, 84, 42, 86, 44, 1 << 7)
        require(is_compact(8, eval_af(8, p1_loop)["prf"]), "negctrl 5")
    except AssertionError:
        passed += 1

    # 6. Mutate H+I1 by adding attack from 8 to 0
    try:
        h1_mut = (128, 16, 64, 66, 40, 10, 140, 97, 1)
        require(eval_af(9, h1_mut)["stg"] == {e | {8} for e in eval_af(8, (128, 16, 64, 66, 40, 10, 140, 97))["stg"]}, "negctrl 6")
    except AssertionError:
        passed += 1

    # 7. Mutate H by adding attack (0,3) so {0,3} is no longer an implicit conflict
    try:
        h_mut_03 = (128 | (1 << 3), 16, 64, 66, 40, 10, 140, 97)
        res_mut_03 = eval_af(8, h_mut_03)
        require(implicit_conflicts(8, h_mut_03, res_mut_03["stg"]) == [(0, 3)], "negctrl 7")
    except AssertionError:
        passed += 1

    # 8. Mutate H_comp expected stage family by omitting {0,1,2}
    try:
        h_rows = (128, 16, 64, 66, 40, 10, 140, 97)
        res_h = eval_af(8, h_rows)
        h_comp = symmetric_completion(8, h_rows, res_h["stg"])
        require(eval_af(8, h_comp)["stg"] == res_h["stg"], "negctrl 8")
    except AssertionError:
        passed += 1

    require(passed == 8, f"expected 8 negative controls to fail, got {passed}")
    return passed


def main() -> None:
    n1_4 = verify_n1_to_n4_exhaustive()
    p_rows = verify_witness_p()
    q_rows = verify_witness_q()
    h_rows = verify_witness_h()
    verify_isolated_padding(p_rows, q_rows, h_rows)
    neg = run_negative_controls()
    print(f"OK n1_4_afs={n1_4} witnesses=P,Q,H(OK) completion=Q,H(1-step) padding=P1,Q1,H1(OK) negctrl={neg}/8")


if __name__ == "__main__":
    main()
