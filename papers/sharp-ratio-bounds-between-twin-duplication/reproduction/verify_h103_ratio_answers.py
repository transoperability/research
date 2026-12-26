from fractions import Fraction
from itertools import combinations, product
from math import comb
import sys


def require(ok, label):
    if not ok:
        raise SystemExit(f"FAIL: {label}")


def w(d, budget):
    return comb(budget + d - 1, d - 1) - d


def g(d, budget):
    return Fraction(w(d, budget), d - 1)


def defects(adj, sizes, budget):
    twin = sum((sizes[u] - 1) * w(sum(sizes[v] for v in neighbors), budget)
               for u, neighbors in enumerate(adj))
    block = sum((len(neighbors) - 1) * w(sizes[u], budget)
                for u, neighbors in enumerate(adj))
    return twin, block


def connected_c4_free_graphs(n):
    edges = list(combinations(range(n), 2))
    for flags in product((False, True), repeat=len(edges)):
        adj = [set() for _ in range(n)]
        for add, (u, v) in zip(flags, edges):
            if add:
                adj[u].add(v)
                adj[v].add(u)
        if any(len(adj[u] & adj[v]) > 1 for u, v in edges):
            continue
        reached = {0}
        while (extended := reached | set().union(*(adj[u] for u in reached))) != reached:
            reached = extended
        if len(reached) == n:
            yield adj


def main():
    triangle = [{1, 2}, {0, 2}, {0, 1}]
    if "--negative" in sys.argv:
        twin, block = defects(triangle, (3, 2, 1), 2)
        require(twin < block, "paper introduction's converse fails on triangle (3,2,1)")
        return
    require(defects(triangle, (3, 2, 1), 2) == (12, 4), "introduction counterexample")
    graph_cases = 0
    for n in (3, 4, 5):
        for adj in connected_c4_free_graphs(n):
            for sizes in product(range(1, 4), repeat=n):
                order = sum(sizes)
                ratio_cap = max(Fraction(sizes[u], len(v)) for u, v in enumerate(adj)
                                if len(v) >= 2)
                for a in (2, 3, 4):
                    twin, block = defects(adj, sizes, a)
                    if not block:
                        continue
                    ratio = Fraction(twin, block)
                    bound = g(2, a) / g(order - 2, a)
                    require(ratio >= bound, "fixed order bound")
                    require((ratio == bound) == (n == 3 and max(sizes) == order - 2
                            and len(adj[sizes.index(max(sizes))]) == 2),
                            "fixed order equality classification")
                    if ratio_cap > 1:
                        benchmark = ratio_cap ** (1 - a)
                        require(ratio >= benchmark and (a == 2 or ratio > benchmark),
                                "multiplicity/degree cap")
                    graph_cases += 1
    star_cases = 0
    for k in range(3, 18):
        for s in range(2, k):
            for a in range(2, 12):
                require(g(s, a) * g(k, a + 1) > g(s, a + 1) * g(k, a),
                        "strict budget monotonicity")
                star_cases += 1
    print(f"graph_cases={graph_cases} strict_budget_steps={star_cases}")


if __name__ == "__main__":
    main()
