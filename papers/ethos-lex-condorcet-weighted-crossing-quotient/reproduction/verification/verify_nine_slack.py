"""Standalone integer-only verifier for the nine-alternative clique-slack lower bound.

Checks:
1. Exact integer slack polynomial identity and values of phi(w) = (w-4)(w-5)//2.
2. Exact integer ceil(log2(N)) threshold (N >= 257 => 10 + 3*ceil(log2(N)) >= 37,
   in particular for N >= 493).
3. Full clique, block-loss, crossing-edge, and deletion-slack decomposition on
   Fishburn's 488-order alternating domain on nine alternatives.
4. Full majority-closure, S_8, S_7, R_2(K), and slack-bound verification on three
   nine-alternative product witnesses establishing sharpness and term activation.
"""

from collections import Counter
from itertools import combinations, product
from pathlib import Path


def fail(message: str) -> None:
    raise SystemExit(f"VERIFY_NINE_SLACK_FAIL: {message}")


def phi(w: int) -> int:
    val = (w - 4) * (w - 5)
    if val % 2 != 0:
        fail(f"odd numerator for phi({w})")
    return val // 2


def ceil_log2(n: int) -> int:
    if n < 1:
        fail(f"ceil_log2 requires n >= 1, got {n}")
    return (n - 1).bit_length()


def check_polynomial_and_log_threshold() -> None:
    for w in range(-5, 21):
        lhs = 20 - (8 * (9 - w) - (9 - w) * (8 - w))
        rhs = (w - 4) * (w - 5)
        if lhs != rhs:
            fail(f"polynomial identity mismatch at w={w}: {lhs} != {rhs}")
        if phi(w) < 0:
            fail(f"negative phi({w}) = {phi(w)}")
    expected = {0: 10, 1: 6, 2: 3, 3: 1, 4: 0, 5: 0, 6: 1, 7: 3, 8: 6, 9: 10}
    for w, exp in expected.items():
        if phi(w) != exp:
            fail(f"phi({w}) = {phi(w)} != {exp}")
    for n in range(1, 601):
        c = ceil_log2(n)
        if (1 << c) < n:
            fail(f"2^{c} < {n}")
        if c > 0 and (1 << (c - 1)) >= n:
            fail(f"2^{c-1} >= {n}")
        bound = 10 + 3 * c
        if n >= 257 and bound < 37:
            fail(f"bound < 37 at n={n}: {bound}")
        if n == 493 and (c != 9 or bound != 37):
            fail(f"unexpected n=493 values: c={c}, bound={bound}")


def restriction_total(orders, n: int, r: int) -> int:
    total = 0
    for removed in combinations(range(n), r):
        rem_set = set(removed)
        restricted = {tuple(x for x in order if x not in rem_set) for order in orders}
        total += len(restricted)
    return total


def check_majority_closed_small(orders, n: int) -> None:
    order_set = set(orders)
    positions = [{x: i for i, x in enumerate(order)} for order in orders]
    for a, b, c in product(range(len(orders)), repeat=3):
        wins = {x: 0 for x in range(n)}
        pa, pb, pc = positions[a], positions[b], positions[c]
        for x, y in combinations(range(n), 2):
            votes = (pa[x] < pa[y]) + (pb[x] < pb[y]) + (pc[x] < pc[y])
            if votes >= 2:
                wins[x] += 1
            else:
                wins[y] += 1
        scores = sorted(wins.values())
        if scores != list(range(n)):
            fail("majority cycle detected in witness")
        maj = tuple(sorted(range(n), key=lambda x: -wins[x]))
        if maj not in order_set:
            fail("majority order missing from witness")


def analyze_nine_domain(orders, check_closure: bool = False):
    n = 9
    N = len(orders)
    if check_closure:
        check_majority_closed_small(orders, n)

    positions = [{x: i for i, x in enumerate(order)} for order in orders]
    pair_funcs = {}
    for x, y in combinations(range(n), 2):
        r0 = positions[0][x] < positions[0][y]
        bits = tuple((p[x] < p[y]) != r0 for p in positions)
        if any(bits):
            pair_funcs.setdefault(bits, []).append((x, y))

    blocks = list(pair_funcs.items())
    b = len(blocks)
    L_sets = [set.intersection(*(set(pair) for pair in pairs)) for _, pairs in blocks]
    b_counts = Counter(len(s) for s in L_sets)
    for k in b_counts:
        if k not in (0, 1, 2):
            fail(f"invalid block loss size {k}")
    b0, b1, b2 = b_counts[0], b_counts[1], b_counts[2]
    if b0 + b1 + b2 != b:
        fail("block count partition mismatch")
    if N > (1 << b):
        fail(f"N={N} exceeds 2^b={1 << b}")

    # Bitmasks per block over the N orders
    bit_ints = []
    for bits, _ in blocks:
        mask = 0
        for idx, bit in enumerate(bits):
            if bit:
                mask |= (1 << idx)
        bit_ints.append(mask)

    full_mask = (1 << N) - 1
    edges = []
    e_counts = Counter()
    for i in range(b):
        for j in range(i + 1, b):
            bi, bj = bit_ints[i], bit_ints[j]
            if (bi & bj) and (bi & ~bj) and (~bi & bj) and ((~bi & ~bj) & full_mask):
                if L_sets[i] & L_sets[j]:
                    fail(f"adjacent blocks {i}, {j} share loss element")
                edges.append((i, j))
                e_counts[len(L_sets[i] | L_sets[j])] += 1

    # Poset B <= C iff (C=1 => B=1)
    leq = [[(bit_ints[c] & ~bit_ints[a]) == 0 for c in range(b)] for a in range(b)]
    edge_set = {(min(i, j), max(i, j)) for i, j in edges}

    cliques_by_size = Counter()
    weight_hist = Counter()
    slack_by_size = Counter()
    total_slack_cliques = 0
    total_r2 = 0
    all_pairs = list(combinations(range(n), 2))

    seen_cliques = set()
    for idx in range(N):
        supp = [i for i in range(b) if (bit_ints[i] >> idx) & 1]
        clique = tuple(i for i in supp if not any(j != i and leq[i][j] for j in supp))
        if clique in seen_cliques:
            fail(f"duplicate clique {clique}")
        seen_cliques.add(clique)
        for u, v in combinations(clique, 2):
            if (min(u, v), max(u, v)) not in edge_set:
                fail(f"non-clique maximal elements {clique}")

        loss_union = set()
        for blk in clique:
            if loss_union & L_sets[blk]:
                fail(f"overlapping loss sets in clique {clique}")
            loss_union |= L_sets[blk]
        w = len(loss_union)
        cliques_by_size[len(clique)] += 1
        weight_hist[w] += 1
        s_val = phi(w)
        slack_by_size[len(clique)] += s_val
        total_slack_cliques += s_val

        # Compute R_2(K): 2-sets outside L(K) covering at least one block of K
        r2_k = 0
        for p, q in all_pairs:
            if p in loss_union or q in loss_union:
                continue
            pair_set = {p, q}
            covered_blocks = 0
            for blk in clique:
                pairs_in_blk = blocks[blk][1]
                if all((u in pair_set or v in pair_set) for u, v in pairs_in_blk):
                    covered_blocks += 1
            if covered_blocks > 1:
                fail(f"pair-cover overlap in clique {clique}")
            if covered_blocks == 1:
                r2_k += 1
        total_r2 += r2_k

    S8 = restriction_total(orders, n, 1)
    S7 = restriction_total(orders, n, 2)
    delta9 = 10 * N - 4 * S8 + S7 + total_r2
    if delta9 != total_slack_cliques:
        fail(f"slack identity mismatch: delta9={delta9} != clique_sum={total_slack_cliques}")

    e0, e1, e2, e3 = e_counts[0], e_counts[1], e_counts[2], e_counts[3]
    e_le3 = e0 + e1 + e2 + e3
    weighted_edge_bound = 10 + 10 * b0 + 6 * b1 + 3 * b2 + 10 * e0 + 6 * e1 + 3 * e2 + e3
    block_edge_bound = 10 + 10 * b0 + 6 * b1 + 3 * b2 + e_le3
    log_bound = 10 + 3 * ceil_log2(N)

    if not (log_bound <= block_edge_bound <= weighted_edge_bound <= delta9):
        fail(
            f"bound chain violated: log={log_bound}, block_edge={block_edge_bound}, "
            f"weighted_edge={weighted_edge_bound}, delta9={delta9}"
        )

    return {
        "N": N,
        "S8": S8,
        "S7": S7,
        "R2": total_r2,
        "b": b,
        "b0": b0,
        "b1": b1,
        "b2": b2,
        "E_H": len(edges),
        "e0": e0,
        "e1": e1,
        "e2": e2,
        "e3": e3,
        "e": e_le3,
        "delta9": delta9,
        "log_bound": log_bound,
        "block_edge_bound": block_edge_bound,
        "weighted_edge_bound": weighted_edge_bound,
        "cliques_by_size": dict(sorted(cliques_by_size.items())),
        "weight_hist": dict(sorted(weight_hist.items())),
        "slack_by_size": dict(sorted(slack_by_size.items())),
    }


def build_fishburn_9():
    orders = [()]
    for newest in range(9):
        rules = [
            (left, middle, 0 if middle % 2 else 2)
            for left, middle in combinations(range(newest), 2)
        ]
        expanded = []
        for order in orders:
            for position in range(newest + 1):
                candidate = order[:position] + (newest,) + order[position:]
                rank = {alternative: i for i, alternative in enumerate(candidate)}
                if all(
                    sorted((left, middle, newest), key=rank.__getitem__)[forbidden] != middle
                    for left, middle, forbidden in rules
                ):
                    expanded.append(candidate)
        orders = expanded
    return orders


def build_product_domain(factor_choices):
    return [tuple(x for part in combo for x in part) for combo in product(*factor_choices)]


def main() -> None:
    check_polynomial_and_log_threshold()

    # 1. Fishburn 488-order alternating domain on 9 alternatives
    f9 = analyze_nine_domain(build_fishburn_9(), check_closure=False)
    if (f9["N"], f9["S8"], f9["S7"], f9["R2"]) != (488, 1960, 3488, 0):
        fail(f"Fishburn 488 totals mismatch: {f9}")
    if (f9["b0"], f9["b1"], f9["b2"], f9["E_H"], f9["e"]) != (0, 0, 36, 206, 0):
        fail(f"Fishburn 488 block/edge counts mismatch: {f9}")
    if f9["cliques_by_size"] != {0: 1, 1: 36, 2: 206, 3: 212, 4: 33}:
        fail(f"Fishburn 488 clique sizes mismatch: {f9['cliques_by_size']}")
    if f9["weight_hist"] != {0: 1, 2: 36, 4: 206, 6: 212, 8: 33}:
        fail(f"Fishburn 488 weight hist mismatch: {f9['weight_hist']}")
    if f9["slack_by_size"] != {0: 10, 1: 108, 2: 0, 3: 212, 4: 198}:
        fail(f"Fishburn 488 slack breakdown mismatch: {f9['slack_by_size']}")
    if (f9["log_bound"], f9["block_edge_bound"], f9["delta9"]) != (37, 118, 528):
        fail(f"Fishburn 488 bounds mismatch: {f9}")

    # 2. Witness A: two disjoint singleton blocks (N=4, simultaneous equality)
    wa = analyze_nine_domain(
        build_product_domain([[(0, 1), (1, 0)], [(2, 3), (3, 2)], [(4, 5, 6, 7, 8)]]),
        check_closure=True,
    )
    if (wa["N"], wa["b0"], wa["b1"], wa["b2"], wa["e"], wa["log_bound"], wa["block_edge_bound"], wa["delta9"]) != (
        4, 0, 0, 2, 0, 16, 16, 16
    ):
        fail(f"Witness A mismatch: {wa}")

    # 3. Witness B: one star block + one disjoint singleton block (N=4, equality with e=1)
    wb = analyze_nine_domain(
        build_product_domain([[(0, 1, 2), (1, 2, 0)], [(3, 4), (4, 3)], [(5, 6, 7, 8)]]),
        check_closure=True,
    )
    if (wb["N"], wb["b0"], wb["b1"], wb["b2"], wb["e3"], wb["e"], wb["block_edge_bound"], wb["delta9"]) != (
        4, 0, 1, 1, 1, 1, 20, 20
    ):
        fail(f"Witness B mismatch: {wb}")

    # 4. Witness C: one zero-loss block + one star + one singleton (N=8, all terms active)
    wc = analyze_nine_domain(
        build_product_domain([[(0, 1, 2), (2, 1, 0)], [(3, 4, 5), (4, 5, 3)], [(6, 7), (7, 6)], [(8,)]]),
        check_closure=True,
    )
    if (
        wc["N"], wc["b0"], wc["b1"], wc["b2"],
        wc["e0"], wc["e1"], wc["e2"], wc["e3"], wc["e"],
        wc["log_bound"], wc["block_edge_bound"], wc["weighted_edge_bound"], wc["delta9"]
    ) != (8, 1, 1, 1, 0, 1, 1, 1, 3, 19, 32, 39, 40):
        fail(f"Witness C mismatch: {wc}")

    print(
        "NINE_SLACK_PASS "
        f"fishburn488(delta9={f9['delta9']},block_edge={f9['block_edge_bound']},log={f9['log_bound']},b2={f9['b2']},e={f9['e']}) "
        f"wA(eq={wa['delta9']}) wB(eq={wb['delta9']},e={wb['e']}) "
        f"wC(delta9={wc['delta9']},w_edge={wc['weighted_edge_bound']},b_edge={wc['block_edge_bound']},R2={wc['R2']}) "
        "n493_min=37"
    )


if __name__ == "__main__":
    main()
