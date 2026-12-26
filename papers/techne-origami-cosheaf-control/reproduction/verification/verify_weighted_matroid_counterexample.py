"""Pure-integer verification of the weighted multi-row facet counterexample."""


def row_rank_2d(rows):
    """Exact rank over Q for integer vectors in Z^2 without division."""
    vecs = []
    for x, y in rows:
        if x != 0 or y != 0:
            vecs.append((x, y))
    if not vecs:
        return 0
    x0, y0 = vecs[0]
    for x1, y1 in vecs[1:]:
        if x0 * y1 - y0 * x1 != 0:
            return 2
    return 1


def main():
    facets = [
        ("f1", 2, [(1, 0)]),
        ("f2", 4, [(0, 1)]),
        ("f3", 5, [(1, 0), (0, 1)]),
    ]
    target_rank = row_rank_2d([r for _, _, rows in facets for r in rows])

    # 1. Pure cost-order greedy: sort by cost c_f ascending, adopt if rank increases
    ordered_by_cost = sorted(facets, key=lambda item: item[1])
    chosen_cost = []
    cur_rows = []
    cur_rk = 0
    total_cost_greedy = 0
    for name, cost, rows in ordered_by_cost:
        new_rk = row_rank_2d(cur_rows + rows)
        if new_rk > cur_rk:
            chosen_cost.append(name)
            cur_rows = cur_rows + rows
            cur_rk = new_rk
            total_cost_greedy += cost

    # 2. Cost-per-marginal-rank greedy using cross-multiplication (c_a * dr_b < c_b * dr_a)
    remaining = list(facets)
    chosen_ratio = []
    cur_rows_r = []
    cur_rk_r = 0
    total_cost_ratio = 0
    while cur_rk_r < target_rank and remaining:
        best = None
        best_dr = 0
        for item in remaining:
            _, cost, rows = item
            dr = row_rank_2d(cur_rows_r + rows) - cur_rk_r
            if dr <= 0:
                continue
            if best is None or cost * best_dr < best[1] * dr:
                best = item
                best_dr = dr
        if best is None:
            break
        chosen_ratio.append(best[0])
        cur_rows_r = cur_rows_r + best[2]
        cur_rk_r += best_dr
        total_cost_ratio += best[1]
        remaining.remove(best)

    # 3. Exhaustive search over all 2^3 subsets for minimum spanning cost
    best_opt_names = None
    best_opt_cost = None
    n = len(facets)
    for mask in range(1, 1 << n):
        sub = [facets[i] for i in range(n) if (mask >> i) & 1]
        rk = row_rank_2d([r for _, _, rows in sub for r in rows])
        if rk == target_rank:
            c_sum = sum(item[1] for item in sub)
            if best_opt_cost is None or c_sum < best_opt_cost:
                best_opt_cost = c_sum
                best_opt_names = [item[0] for item in sub]

    ok = (
        target_rank == 2
        and chosen_cost == ["f1", "f2"]
        and total_cost_greedy == 6
        and chosen_ratio == ["f1", "f2"]
        and total_cost_ratio == 6
        and best_opt_names == ["f3"]
        and best_opt_cost == 5
    )
    status = "PASS" if ok else "FAIL"
    print(
        f"WEIGHTED_COUNTEREXAMPLE_{status} "
        f"greedy_cost={total_cost_greedy}({','.join(chosen_cost)}) "
        f"ratio_greedy_cost={total_cost_ratio}({','.join(chosen_ratio)}) "
        f"opt_cost={best_opt_cost}({','.join(best_opt_names)})"
    )


if __name__ == "__main__":
    main()
