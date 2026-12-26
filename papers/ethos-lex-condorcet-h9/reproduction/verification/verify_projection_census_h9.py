#!/usr/bin/env python3
"""
Standalone standard-library exact-integer verifier for:
  1. Projection-vs-inherited subset census of R_9 (492 orders) and R_460 (460 orders)
     across all 465 subsets of sizes k = 3..8.
  2. Complete cross-tabulation of all 15,720 eligible five-alternative peak-pit rule
     assignments (out of 6,998,400 extensions) by full domain size and minimum
     projected four-element subset size, plus zero-gap verification on all 6,840
     (4,8)-abundant assignments.
  3. Explicit six-alternative pure projection-drop witness showing |D_R([5])| = 20
     while |pi_{[5]}(D_R([6]))| = 2 <= 15.

Uses exact integer arithmetic only (no floating-point operations, no assert statements,
no true division, no dynamic evaluation), so output is identical under -O.
"""

import ast
import hashlib
import itertools
import sys
from collections import Counter
from typing import Dict, List, Sequence, Tuple

R9_WORD = (
    "0552550000004040404500550000"
    "5525520204425041110440404245"
    "0255302225321333235134420442"
)
R460_WORD = (
    "5052550554550000444500550000"
    "0525040204425041110440204445"
    "0451304425321333235134420442"
)
R6_DROP_WORD = "11144451404451241143"


def ast_self_audit(path: str) -> Tuple[bool, str]:
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "collections", "hashlib", "itertools", "sys", "typing"}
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


def make_triples(n: int) -> List[Tuple[int, int, int]]:
    return [
        (a, b, c)
        for a in range(n)
        for b in range(a + 1, n)
        for c in range(b + 1, n)
    ]


def parse_word(n: int, word: str) -> List[int]:
    triples = make_triples(n)
    if len(word) != len(triples):
        raise ValueError(f"Expected {len(triples)} digits for n={n}, got {len(word)}")
    rules: List[int] = []
    for ch in word:
        if ch not in "012345":
            raise ValueError(f"Non-peak-pit rule character: {ch!r}")
        rules.append(int(ch))
    return rules


def enumerate_domain(n: int, rules: Sequence[int]) -> List[Tuple[int, ...]]:
    triples = make_triples(n)
    if len(rules) != len(triples):
        raise ValueError("Rule length mismatch")
    n1_pairs: List[List[int]] = [[] for _ in range(n)]
    n3_pairs: List[List[int]] = [[] for _ in range(n)]
    for (a, b, c), r in zip(triples, rules):
        if r not in (0, 1, 2, 3, 4, 5):
            raise ValueError(f"Invalid rule digit {r}")
        who = r % 3
        x = a if who == 0 else (b if who == 1 else c)
        uv = (
            (0 if who == 0 else (1 << a))
            | (0 if who == 1 else (1 << b))
            | (0 if who == 2 else (1 << c))
        )
        if r < 3:
            n1_pairs[x].append(uv)
        else:
            n3_pairs[x].append(uv)

    full = (1 << n) - 1
    orders: List[Tuple[int, ...]] = []
    prefix: List[int] = []

    def dfs(mask: int) -> None:
        if mask == full:
            orders.append(tuple(prefix))
            return
        for x in range(n):
            if mask & (1 << x):
                continue
            ok = True
            for uv in n1_pairs[x]:
                if (mask & uv) == 0:
                    ok = False
                    break
            if not ok:
                continue
            for uv in n3_pairs[x]:
                if (mask & uv) == uv:
                    ok = False
                    break
            if ok:
                prefix.append(x)
                dfs(mask | (1 << x))
                prefix.pop()

    dfs(0)
    return orders


def dp_count_subset(n: int, rules: Sequence[int], subset: Sequence[int]) -> int:
    elems = list(subset)
    k = len(elems)
    tri_map: Dict[Tuple[int, int, int], int] = {
        t: rules[idx] for idx, t in enumerate(make_triples(n))
    }
    n1_pairs: List[List[int]] = [[] for _ in range(k)]
    n3_pairs: List[List[int]] = [[] for _ in range(k)]
    for i in range(k):
        for j in range(i + 1, k):
            for l in range(j + 1, k):
                r = tri_map[(elems[i], elems[j], elems[l])]
                if r not in (0, 1, 2, 3, 4, 5):
                    raise ValueError(f"Invalid rule digit {r}")
                who = r % 3
                lx = i if who == 0 else (j if who == 1 else l)
                uv = (
                    (0 if who == 0 else (1 << i))
                    | (0 if who == 1 else (1 << j))
                    | (0 if who == 2 else (1 << l))
                )
                if r < 3:
                    n1_pairs[lx].append(uv)
                else:
                    n3_pairs[lx].append(uv)

    full = (1 << k) - 1
    dp = [0] * (1 << k)
    dp[0] = 1
    for mask in range(full):
        cur = dp[mask]
        if cur == 0:
            continue
        for x in range(k):
            if mask & (1 << x):
                continue
            ok = True
            for uv in n1_pairs[x]:
                if (mask & uv) == 0:
                    ok = False
                    break
            if not ok:
                continue
            for uv in n3_pairs[x]:
                if (mask & uv) == uv:
                    ok = False
                    break
            if ok:
                dp[mask | (1 << x)] += cur
    return dp[full]


def check_nine_alt_projections(
    label: str, word: str, expected_size: int
) -> Tuple[bool, Dict[int, int], Dict[int, List[Tuple[int, int]]], int]:
    rules = parse_word(9, word)
    orders = enumerate_domain(9, rules)
    dp_full = dp_count_subset(9, rules, list(range(9)))
    if len(orders) != expected_size or dp_full != expected_size:
        return False, {}, {}, -1

    gap_counts: Dict[int, int] = {}
    proj_dists: Dict[int, List[Tuple[int, int]]] = {}
    thin5_rule_level = 0
    for k in range(3, 9):
        gaps = 0
        p_counter: Counter = Counter()
        for s in itertools.combinations(range(9), k):
            s_set = set(s)
            proj_sz = len({tuple(x for x in p if x in s_set) for p in orders})
            inh_sz = dp_count_subset(9, rules, s)
            if proj_sz > inh_sz:
                return False, {}, {}, -1
            if proj_sz < inh_sz:
                gaps += 1
            p_counter[proj_sz] += 1
            if k == 5 and proj_sz <= 15 and inh_sz <= 15:
                thin5_rule_level += 1
        gap_counts[k] = gaps
        proj_dists[k] = sorted(p_counter.items())
    return True, gap_counts, proj_dists, thin5_rule_level


def satisfies_perm(order: Tuple[int, ...], triple: Tuple[int, int, int], digit: int) -> bool:
    ranks = (order.index(triple[0]), order.index(triple[1]), order.index(triple[2]))
    target = ranks[digit % 3]
    if digit < 3:
        return target != min(ranks)
    return target != max(ranks)


def run_five_alt_census() -> Tuple[bool, Dict[Tuple[int, int], int], int, int, int, int]:
    # Precompute 4-alternative masks and inherited counts
    triples4 = make_triples(4)
    perms4 = list(itertools.permutations(range(4)))
    perm4_idx = {p: i for i, p in enumerate(perms4)}
    table4 = [
        [
            sum(1 << i for i, p in enumerate(perms4) if satisfies_perm(p, t, d))
            for d in range(6)
        ]
        for t in triples4
    ]
    c4: Dict[Tuple[int, int, int, int], int] = {}
    roots: List[Tuple[int, int, int, int]] = []
    for w in itertools.product(range(6), repeat=4):
        m = table4[0][w[0]] & table4[1][w[1]] & table4[2][w[2]] & table4[3][w[3]]
        sz = m.bit_count()
        c4[w] = sz
        if sz >= 8:
            roots.append(w)
    if len(c4) != 1296 or len(roots) != 150:
        return False, {}, 0, 0, 0, 0

    # Precompute 5-alternative masks and projection maps onto the 5 four-subsets
    triples5 = make_triples(5)
    perms5 = list(itertools.permutations(range(5)))
    table5 = [
        [
            sum(1 << i for i, p in enumerate(perms5) if satisfies_perm(p, t, d))
            for d in range(6)
        ]
        for t in triples5
    ]
    subsets4 = list(itertools.combinations(range(5), 4))
    sub_triple_idx = [
        tuple(triples5.index(t) for t in itertools.combinations(s, 3))
        for s in subsets4
    ]
    # Map each 5-permutation index to its projected 4-permutation bit for each 4-subset
    proj_bit_maps: List[List[int]] = []
    for s in subsets4:
        relabel = {val: idx for idx, val in enumerate(s)}
        s_set = set(s)
        p_bits: List[int] = []
        for p in perms5:
            proj = tuple(relabel[x] for x in p if x in s_set)
            p_bits.append(1 << perm4_idx[proj])
        proj_bit_maps.append(p_bits)

    base = sub_triple_idx[0]
    added = [i for i in range(10) if i not in base]

    extensions = 0
    eligible = 0
    exceptions_le15 = 0
    abundant_zero_gap = 0
    crosstab: Dict[Tuple[int, int], int] = {}

    for root in roots:
        w = [0] * 10
        for i, d in zip(base, root):
            w[i] = d
        root_mask = (
            table5[base[0]][root[0]]
            & table5[base[1]][root[1]]
            & table5[base[2]][root[2]]
            & table5[base[3]][root[3]]
        )
        for tail in itertools.product(range(6), repeat=6):
            extensions += 1
            for i, d in zip(added, tail):
                w[i] = d
            inh4 = [
                c4[(w[ix[0]], w[ix[1]], w[ix[2]], w[ix[3]])]
                for ix in sub_triple_idx[1:]
            ]
            if min(inh4) < 8:
                continue
            eligible += 1
            full_mask = (
                root_mask
                & table5[added[0]][tail[0]]
                & table5[added[1]][tail[1]]
                & table5[added[2]][tail[2]]
                & table5[added[3]][tail[3]]
                & table5[added[4]][tail[4]]
                & table5[added[5]][tail[5]]
            )
            sz5 = full_mask.bit_count()
            if sz5 <= 15:
                exceptions_le15 += 1

            # Compute exact projected 4-subset sizes
            all_inh4 = [c4[root]] + inh4
            proj_sizes: List[int] = []
            for j in range(5):
                pm = 0
                bm = proj_bit_maps[j]
                tmp = full_mask
                while tmp:
                    lsb = tmp & -tmp
                    idx = lsb.bit_length() - 1
                    pm |= bm[idx]
                    tmp ^= lsb
                proj_sizes.append(pm.bit_count())
            min_p4 = min(proj_sizes)
            key = (sz5, min_p4)
            crosstab[key] = crosstab.get(key, 0) + 1
            if min_p4 >= 8 and proj_sizes == all_inh4:
                abundant_zero_gap += 1

    return True, crosstab, extensions, eligible, exceptions_le15, abundant_zero_gap


def check_six_alt_drop_witness() -> Tuple[bool, str, int, int, int, int]:
    digest = hashlib.sha256(R6_DROP_WORD.encode("ascii")).hexdigest()
    rules = parse_word(6, R6_DROP_WORD)
    orders = enumerate_domain(6, rules)
    dp_full = dp_count_subset(6, rules, list(range(6)))
    if len(orders) != dp_full:
        return False, digest, -1, -1, -1, -1
    s5 = (0, 1, 2, 3, 4)
    s5_set = set(s5)
    inh5 = dp_count_subset(6, rules, s5)
    proj5 = len({tuple(x for x in p if x in s5_set) for p in orders})
    min_inh4_in_s5 = min(
        dp_count_subset(6, rules, t) for t in itertools.combinations(s5, 4)
    )
    ok = (len(orders) == 2) and (inh5 == 20) and (proj5 == 2) and (min_inh4_in_s5 == 8)
    return ok, digest, len(orders), inh5, proj5, min_inh4_in_s5


def main() -> int:
    ok_ast, msg_ast = ast_self_audit(__file__)
    if not ok_ast:
        print(f"FAIL AST_AUDIT: {msg_ast}")
        return 1
    print(f"PASS AST_AUDIT: {msg_ast}")

    # 1. R_9 zero projection gaps across all 465 subsets
    ok9, gaps9, dists9, _ = check_nine_alt_projections("R_9", R9_WORD, 492)
    expected_gaps9 = {3: 0, 4: 0, 5: 0, 6: 0, 7: 0, 8: 0}
    expected_d5_9 = [(16, 8), (17, 3), (18, 56), (19, 46), (20, 13)]
    if not ok9 or gaps9 != expected_gaps9 or dists9[5] != expected_d5_9:
        print(f"FAIL R9_PROJECTIONS: gaps={gaps9}, d5={dists9.get(5)}")
        return 1
    print("PASS R9_ZERO_GAPS: 0 projection gaps across all 465 subsets (k=3..8)")
    print(f"PASS R9_K5_DIST: {dists9[5]}")

    # 2. R_460 exact projection gap profile
    ok460, gaps460, dists460, thin5_460 = check_nine_alt_projections("R_460", R460_WORD, 460)
    expected_gaps460 = {3: 7, 4: 15, 5: 14, 6: 6, 7: 1, 8: 0}
    if not ok460 or gaps460 != expected_gaps460 or thin5_460 != 4:
        print(f"FAIL R460_PROJECTIONS: gaps={gaps460}, thin5_rule_level={thin5_460}")
        return 1
    print(f"PASS R460_GAPS: {gaps460} (total 43 gaps; all 4 thin quintuples are rule-level)")

    # 3. Exhaustive 5-alternative cross-tabulation
    ok_c5, ct, exts, elig, exc15, abund_zg = run_five_alt_census()
    expected_ct = {
        (16, 6): 3600,
        (16, 7): 1440,
        (16, 8): 3840,
        (17, 7): 1200,
        (17, 8): 1440,
        (18, 7): 2640,
        (18, 8): 480,
        (19, 8): 960,
        (20, 8): 120,
    }
    if (
        not ok_c5
        or exts != 6998400
        or elig != 15720
        or exc15 != 0
        or ct != expected_ct
        or abund_zg != 6840
    ):
        print(f"FAIL K5_CENSUS: exts={exts} elig={elig} exc15={exc15} abund_zg={abund_zg} ct={ct}")
        return 1
    print("PASS K5_CENSUS: 6998400 extensions -> 15720 eligible (0 with size<=15)")
    print("PASS K5_ABUNDANCE_SPLIT: 6840 (4,8)-abundant (all 6840 zero-gap) vs 8880 projection-drop (<8)")
    print("PASS K5_THRESHOLD_19: 1080 assignments at size>=19 (0 exceptions); 2640 exceptions at size=18")

    # 4. Six-alternative pure projection-drop witness
    ok6, dig6, sz6, inh5, proj5, min4_s5 = check_six_alt_drop_witness()
    if not ok6:
        print(f"FAIL R6_DROP_WITNESS: sz6={sz6} inh5={inh5} proj5={proj5} min4_s5={min4_s5}")
        return 1
    print(f"PASS R6_DROP_WITNESS: size={sz6}, |D_R([5])|={inh5}, |pi_[5](D)|={proj5}, min4_inh={min4_s5}, sha256={dig6}")

    # A proper subset of the 20-order alternating domain can be (4,8)-abundant with 10 orders
    ten = ["12345", "12354", "13245", "13542", "31524", "35142", "35421", "53124", "53412", "54321"]
    alt = set(enumerate_domain(5, parse_word(5, "1114414411")))
    sub = [tuple(int(ch) - 1 for ch in w) for w in ten]
    mins = min(len({tuple(x for x in p if x != y) for p in sub}) for y in range(5))
    if len(alt) != 20 or len(set(sub)) != 10 or not set(sub) <= alt or mins != 8:
        print(f"FAIL TEN_ORDER_SUBSET: {len(alt)} {len(set(sub))} {mins}")
        return 1
    print("PASS TEN_ORDER_SUBSET: 10 of 20 alternating orders, min four-label projection 8")

    # 5. Control input-rejection and perturbation checks
    try:
        parse_word(6, "6" + R6_DROP_WORD[1:])
        print("FAIL CONTROL_INVALID_DIGIT: accepted digit 6")
        return 1
    except ValueError:
        print("PASS CONTROL_INVALID_DIGIT: rejected non-peak-pit digit 6")

    tamp_r9 = "1" + R9_WORD[1:]
    tamp_sz = dp_count_subset(9, parse_word(9, tamp_r9), list(range(9)))
    if tamp_sz >= 492:
        print(f"FAIL CONTROL_PERTURB_R9: got {tamp_sz}")
        return 1
    print(f"PASS CONTROL_PERTURB_R9: first-digit flip lowered count 492 -> {tamp_sz}")

    print("ALL PROJECTION AND FIVE-ALTERNATIVE CENSUS CHECKS PASS (0 FAIL)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
