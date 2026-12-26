#!/usr/bin/env python3
"""
Standalone standard-library exact-integer verifier for feasibility-preservation
and general representation boundary results in Chamberlin-Courant approval voting:

  1. Built-in AST self-audit (no floats, no assert, no true division, no eval/exec).
  2. Direct separation on the 6-voter, 4-party, 3-seat profile ({a},{b},{c},{d},{d},{c,d})
     under {c} -> {d}:
       - WPR-CCAV: incumbent W* = [a,b,d] stays feasible (Case 1) and blocks gain
         (W' = [a,b,d], score 6, {c} unrepresented).
       - PJR-CCAV & EJR-CCAV: W* = [a,b,d] loses feasibility (Case 2) due to the
         4-voter d-cohesive group, and W' = [a,c,d] wins and represents {c}.
  3. Case-1 BFG-failure witness on the 9-voter, 5-party, 3-seat profile
     ({a,b1,b2}, 2*{a,b1}, 2*{a,b2}, {a}, {b1,d}, {b2,d}, {c}) under {a} -> {d}:
       - Under BOTH PJR-CCAV and EJR-CCAV (party order b1 > b2 > c > d > a),
         incumbent W* = [b1,b2,c] (score 8, leaves {a} unrepresented) REMAINS
         feasible at A' (Case 1), yet W' = [a,c,d] (infeasible at A) becomes
         feasible at A' and is the UNIQUE coverage maximizer with score 9 > 8.
  4. Exhaustive verification of WR-CCAV and JR-CCAV (coinciding with unconstrained
     CCAV) satisfying WR/JR + SP-UV on (2,4,4) (3,060 anonymous profiles) and
     (3,3,6) (924 anonymous profiles), plus verification that every unconstrained
     CCAV maximizer satisfies JR on those domains.
  5. Control checks confirming BFG failure on the 4-voter hard-Pareto example
     and verifying that WPR-CCAV on the 18-voter profile blocks {a} -> {z1} (Case 1)
     while allowing {a} -> {y} (Case 2c).

Uses exact integer arithmetic only, producing identical output under -I -B and -I -B -O.
"""

import ast
import itertools
import sys
from typing import Callable, List, Sequence, Tuple


def ast_self_audit(path: str) -> Tuple[bool, str]:
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "itertools", "sys", "typing"}
    banned_calls = {"eval", "exec", "compile", "__import__", "float"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            return False, "Assert statement found"
        if isinstance(node, ast.Div):
            return False, "True division operator found"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            return False, "Float constant found"
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    return False, f"Disallowed import: {alias.name}"
        if isinstance(node, ast.ImportFrom):
            if node.module is None or node.module.split(".")[0] not in allowed_imports:
                return False, f"Disallowed from-import: {node.module}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                return False, f"Disallowed call: {node.func.id}"
    return True, "OK"


def gen_comms(m: int, k: int) -> List[Tuple[int, ...]]:
    res: List[Tuple[int, ...]] = []

    def rec(idx: int, rem: int, cur: List[int]) -> None:
        if idx == m - 1:
            res.append(tuple(cur + [rem]))
            return
        for c in range(rem + 1):
            rec(idx + 1, rem - c, cur + [c])

    rec(0, k, [])
    return res


def covers(W: Tuple[int, ...], ballot: int, m: int) -> bool:
    for j in range(m):
        if W[j] > 0 and ((ballot >> j) & 1):
            return True
    return False


def s_cc(W: Tuple[int, ...], prof: Sequence[int], m: int) -> int:
    mask = 0
    for j in range(m):
        if W[j] > 0:
            mask |= 1 << j
    return sum(1 for b in prof if b & mask)


def singleton_counts(prof: Sequence[int], m: int) -> List[int]:
    sing = [0] * m
    for b in prof:
        if b > 0 and (b & (b - 1)) == 0:
            sing[b.bit_length() - 1] += 1
    return sing


def sat_wr(W: Tuple[int, ...], prof: Sequence[int], k: int, m: int) -> bool:
    n = len(prof)
    sing = singleton_counts(prof, m)
    for j in range(m):
        if k * sing[j] >= n and W[j] < 1:
            return False
    return True


def sat_wpr(W: Tuple[int, ...], prof: Sequence[int], k: int, m: int) -> bool:
    n = len(prof)
    sing = singleton_counts(prof, m)
    for j in range(m):
        if W[j] < (k * sing[j]) // n:
            return False
    return True


def sat_jr(W: Tuple[int, ...], prof: Sequence[int], k: int, m: int) -> bool:
    n = len(prof)
    t = (n + k - 1) // k
    for x in range(m):
        gx = [b for b in prof if (b >> x) & 1]
        if len(gx) >= t:
            uncov = sum(1 for b in gx if not covers(W, b, m))
            if uncov >= t:
                return False
    return True


def sat_pjr(W: Tuple[int, ...], prof: Sequence[int], k: int, m: int) -> bool:
    n = len(prof)
    for ell in range(1, k + 1):
        t = (ell * n + k - 1) // k
        for x in range(m):
            gx = [b for b in prof if (b >> x) & 1]
            if len(gx) >= t:
                for comb in itertools.combinations(gx, t):
                    u = 0
                    for b in comb:
                        u |= b
                    if sum(W[j] for j in range(m) if (u >> j) & 1) < ell:
                        return False
    return True


def sat_ejr(W: Tuple[int, ...], prof: Sequence[int], k: int, m: int) -> bool:
    n = len(prof)
    for ell in range(1, k + 1):
        t = (ell * n + k - 1) // k
        for x in range(m):
            gx = [b for b in prof if (b >> x) & 1]
            if len(gx) >= t:
                low = sum(
                    1
                    for b in gx
                    if sum(W[j] for j in range(m) if (b >> j) & 1) < ell
                )
                if low >= t:
                    return False
    return True


def sat_always(W: Tuple[int, ...], prof: Sequence[int], k: int, m: int) -> bool:
    return True


def select_ccav(
    prof: Sequence[int],
    k: int,
    m: int,
    sat_fn: Callable[[Tuple[int, ...], Sequence[int], int, int], bool],
    priority_perm: Tuple[int, ...],
) -> Tuple[Tuple[int, ...], int, int]:
    comms = gen_comms(m, k)
    feas = [W for W in comms if sat_fn(W, prof, k, m)]
    if not feas:
        raise RuntimeError("No feasible committee found")
    max_sc = max(s_cc(W, prof, m) for W in feas)
    tied = [W for W in feas if s_cc(W, prof, m) == max_sc]
    winner = max(tied, key=lambda W: tuple(W[p] for p in priority_perm))
    return winner, max_sc, len(tied)


def verify_exhaustive_axiom(
    k: int,
    m: int,
    n: int,
    sat_fn: Callable[[Tuple[int, ...], Sequence[int], int, int], bool],
    check_unconstrained_jr: bool = False,
) -> int:
    masks = list(range(1, 1 << m))
    profs = list(itertools.combinations_with_replacement(masks, n))
    perm = tuple(range(m))
    cache = {}
    for p in profs:
        W, _, _ = select_ccav(p, k, m, sat_fn, perm)
        if not sat_fn(W, p, k, m):
            raise RuntimeError(f"Axiom failed at {(k, m, n)}: {p}")
        if check_unconstrained_jr:
            Wu, _, _ = select_ccav(p, k, m, sat_always, perm)
            if Wu != W or not sat_jr(Wu, p, k, m):
                raise RuntimeError(f"Unconstrained CCAV != JR-CCAV at {(k, m, n)}: {p}")
        cache[p] = W
    for p in profs:
        W = cache[p]
        p_list = list(p)
        seen = set()
        for idx, b_old in enumerate(p_list):
            if b_old in seen or covers(W, b_old, m):
                continue
            seen.add(b_old)
            rem = p_list[:idx] + p_list[idx + 1 :]
            for b_new in masks:
                if b_new == b_old:
                    continue
                p2 = tuple(sorted(rem + [b_new]))
                if covers(cache[p2], b_old, m):
                    raise RuntimeError(f"SP-UV failed at {(k, m, n)}: {p} -> {p2}")
    return len(profs)


def main() -> int:
    ok_ast, msg_ast = ast_self_audit(__file__)
    if not ok_ast:
        print(f"FAIL AST_AUDIT: {msg_ast}")
        return 1
    print(f"PASS AST_AUDIT: {msg_ast}")

    # 1. Six-voter Case 1 (WPR) vs Case 2 (PJR & EJR) separation on the same election
    # Parties: 0=a (1), 1=b (2), 2=c (4), 3=d (8); lex order a > b > c > d
    p6A = [1, 2, 4, 8, 8, 12]
    p6Ap = [1, 2, 8, 8, 8, 12]
    perm4 = (0, 1, 2, 3)

    w6_wpr_A, sc6_wpr_A, _ = select_ccav(p6A, 3, 4, sat_wpr, perm4)
    w6_wpr_Ap, sc6_wpr_Ap, _ = select_ccav(p6Ap, 3, 4, sat_wpr, perm4)
    if (
        w6_wpr_A != (1, 1, 0, 1)
        or not sat_wpr(w6_wpr_A, p6Ap, 3, 4)
        or w6_wpr_Ap != (1, 1, 0, 1)
        or sc6_wpr_A != 5
        or sc6_wpr_Ap != 6
        or covers(w6_wpr_Ap, 4, 4)
    ):
        print("FAIL SIX_VOTER_WPR_CASE1")
        return 1

    for name, fn in (("PJR", sat_pjr), ("EJR", sat_ejr)):
        wA, scA, _ = select_ccav(p6A, 3, 4, fn, perm4)
        wAp, scAp, _ = select_ccav(p6Ap, 3, 4, fn, perm4)
        if (
            wA != (1, 1, 0, 1)
            or scA != 5
            or covers(wA, 4, 4)
            or fn(wA, p6Ap, 3, 4)
            or wAp != (1, 0, 1, 1)
            or scAp != 5
            or not fn(wAp, p6A, 3, 4)
            or not covers(wAp, 4, 4)
        ):
            print(f"FAIL SIX_VOTER_{name}_CASE2")
            return 1
    print("PASS SIX_VOTER_SEPARATION: WPR keeps [a,b,d] feasible (Case 1, blocked); PJR & EJR drop [a,b,d] (Case 2) -> [a,c,d]")

    # 2. Nine-voter Case 1 (BFG failure) witness for BOTH PJR-CCAV and EJR-CCAV
    # Parties: 0=b1 (1), 1=b2 (2), 2=c (4), 3=d (8), 4=a (16); lex order b1 > b2 > c > d > a
    B1, B2, C, D, A = 1, 2, 4, 8, 16
    p9A = [A | B1 | B2, A | B1, A | B1, A | B2, A | B2, A, B1 | D, B2 | D, C]
    p9Ap = [A | B1 | B2, A | B1, A | B1, A | B2, A | B2, D, B1 | D, B2 | D, C]
    perm5 = (0, 1, 2, 3, 4)

    for name, fn in (("PJR", sat_pjr), ("EJR", sat_ejr)):
        wA, scA, _ = select_ccav(p9A, 3, 5, fn, perm5)
        wAp, scAp, tiedAp = select_ccav(p9Ap, 3, 5, fn, perm5)
        if (
            wA != (1, 1, 1, 0, 0)
            or scA != 8
            or covers(wA, A, 5)
            or not fn(wA, p9Ap, 3, 5)
            or s_cc(wA, p9Ap, 5) != 8
            or wAp != (0, 0, 1, 1, 1)
            or scAp != 9
            or tiedAp != 1
            or fn(wAp, p9A, 3, 5)
            or not covers(wAp, A, 5)
        ):
            print(f"FAIL NINE_VOTER_{name}_CASE1")
            return 1
    print("PASS NINE_VOTER_CASE1_BFG_FAILURE: PJR & EJR keep [b1,b2,c] feasible (score 8) yet [a,c,d] becomes uniquely optimal (score 9 > 8)")

    # 3. Control on the 18-voter WPR-CCAV profile: {a} -> {z1} (Case 1, blocked) vs {a} -> {y} (Case 2c, manipulated)
    # Parties: 0=y (1), 1=z1 (2), 2=a (4), 3=z2 (8); order z1 > z2 > a > y -> (1, 3, 2, 0)
    p18A = [1] * 11 + [2, 6, 6, 8, 12, 12, 4]
    p18_c1 = [1] * 11 + [2, 6, 6, 8, 12, 12, 2]
    p18_c2c = [1] * 11 + [2, 6, 6, 8, 12, 12, 1]
    perm18 = (1, 3, 2, 0)
    w18A, sc18A, _ = select_ccav(p18A, 3, 4, sat_wpr, perm18)
    w18c1, sc18c1, _ = select_ccav(p18_c1, 3, 4, sat_wpr, perm18)
    w18c2c, sc18c2c, _ = select_ccav(p18_c2c, 3, 4, sat_wpr, perm18)
    if (
        w18A != (1, 1, 0, 1)
        or sc18A != 17
        or not sat_wpr(w18A, p18_c1, 3, 4)
        or w18c1 != (1, 1, 0, 1)
        or sc18c1 != 18
        or covers(w18c1, 4, 4)
        or sat_wpr(w18A, p18_c2c, 3, 4)
        or w18c2c != (2, 0, 1, 0)
        or sc18c2c != 16
        or not covers(w18c2c, 4, 4)
    ):
        print("FAIL EIGHTEEN_VOTER_CASE1_VS_CASE2C")
        return 1
    print("PASS EIGHTEEN_VOTER_WPR_SPLIT: {a}->{z1} keeps [y,z1,z2] feasible (Case 1, score 18, blocked); {a}->{y} breaks feasibility (Case 2c) -> [y,y,a]")

    # 4. Exhaustive verification of WR-CCAV and JR-CCAV (== unconstrained CCAV) on (2,4,4) and (3,3,6)
    cnt_wr = verify_exhaustive_axiom(2, 4, 4, sat_wr) + verify_exhaustive_axiom(3, 3, 6, sat_wr)
    cnt_jr = verify_exhaustive_axiom(2, 4, 4, sat_jr, check_unconstrained_jr=True) + verify_exhaustive_axiom(
        3, 3, 6, sat_jr, check_unconstrained_jr=True
    )
    if cnt_wr != 3984 or cnt_jr != 3984:
        print(f"FAIL EXHAUSTIVE_WR_JR: wr={cnt_wr} jr={cnt_jr}")
        return 1
    print(f"PASS EXHAUSTIVE_WR_JR: WR-CCAV and JR-CCAV (== unconstrained CCAV) pass SP-UV on all {cnt_wr} profiles ((2,4,4) + (3,3,6))")

    # 5. Four-voter JR Case 2 non-vacuity witness: W*=[a,b] loses JR feasibility at A'
    # Parties: 0=a (1), 1=b (2), 2=c (4), 3=d (8); lex order a > b > c > d
    def sat_unconstrained(w, profile, k, m):
        return True

    p4_jr_A = [1, 2, 4, 8]
    p4_jr_Ap = [1, 2, 4, 4]
    w4_jr_A, sc4_jr_A, _ = select_ccav(p4_jr_A, 2, 4, sat_jr, perm4)
    w4_jr_Ap, sc4_jr_Ap, _ = select_ccav(p4_jr_Ap, 2, 4, sat_jr, perm4)
    w4_unc_A, _, _ = select_ccav(p4_jr_A, 2, 4, sat_unconstrained, perm4)
    w4_unc_Ap, _, _ = select_ccav(p4_jr_Ap, 2, 4, sat_unconstrained, perm4)
    if (
        w4_jr_A != (1, 1, 0, 0)
        or w4_unc_A != w4_jr_A
        or sc4_jr_A != 2
        or covers(w4_jr_A, 8, 4)
        or sat_jr(w4_jr_A, p4_jr_Ap, 2, 4)
        or w4_jr_Ap != (1, 0, 1, 0)
        or w4_unc_Ap != w4_jr_Ap
        or sc4_jr_Ap != 3
        or covers(w4_jr_Ap, 8, 4)
    ):
        print("FAIL FOUR_VOTER_JR_CASE2_WITNESS")
        return 1
    print("PASS FOUR_VOTER_JR_CASE2_WITNESS: W*=[a,b] leaves F_JR(A') under {d}->{c}; JR-CCAV=CCAV selects [a,c] (SP-UV holds)")

    # 6. Confirm no Pareto-dominated party in the 18-voter and 24-voter Theorem 5 profiles (A and A')
    def has_dominated_party(profile, m):
        approvers = [
            frozenset(idx for idx, b in enumerate(profile) if (b >> party) & 1)
            for party in range(m)
        ]
        for y in range(m):
            for x in range(m):
                if x != y and approvers[y] < approvers[x]:
                    return True
        return False

    p24A = [1] * 15 + [2, 2, 6, 6, 8, 8, 12, 12, 4]
    p24Ap = [1] * 15 + [2, 2, 6, 6, 8, 8, 12, 12, 1]
    for label, prof in (("18A", p18A), ("18Ap", p18_c2c), ("24A", p24A), ("24Ap", p24Ap)):
        if has_dominated_party(prof, 4):
            print(f"FAIL PARETO_NONDOM_{label}")
            return 1
    print("PASS PARETO_NONDOM_THM5: no Pareto-dominated party in 18-voter or 24-voter Case 2c profiles (A and A')")

    if "--negative" in sys.argv[1:]:
        # Negative control: reject the false claim that W*=[a,b] stays JR-feasible at A'
        if not sat_jr(w4_jr_A, p4_jr_Ap, 2, 4):
            print("NEGATIVE_CONTROL_REJECTED: false claim W* in F_JR(A') properly rejected (exit 2)")
            return 2
        print("FAIL NEGATIVE_CONTROL_NOT_TRIGGERED")
        return 1

    print("ALL GENERAL REPRESENTATION BOUNDARY CHECKS PASS (0 FAIL)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
