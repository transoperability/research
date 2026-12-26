"""Generate Agarsky (arXiv:2612.39454v1) Figure 1 graph G1 and uniform arm-shortened graphs G(k).

Usage:
    python3 gen_agarsky_graph.py <k>
where k is an integer >= 0 (k=0 gives G1 on 342 vertices; k=20 gives 282; k=21 gives 279).
Prints: "n m" on line 1, followed by m lines "u v".
"""
import sys

NAMES = "ABCDEFGIJKLMNOPQRS"
EDGES = (
    "AB AJ AP BK BO CD CL CP DN DR EI EL EO FI FJ FQ GI GM GQ JK LN MN OS PS QS RS"
).split()
# Exact PDF Figure 1 weights from Agarsky arXiv:2612.39454v1 (AJ=16, BK=16)
W_FIG1 = [
    3, 16, 1, 16, 1, 4, 15, 1, 16, 1, 1, 1, 9, 17, 1, 1, 2, 1, 17, 1, 3, 1, 8, 27, 3, 9
]
ARMS_BASE = [47, 68, 59]  # attached to K, M, R
ARM_VERTICES = "KMR"


def build_edges(k):
    if k < 0:
        raise ValueError("k must be >= 0")
    arms = [x - k for x in ARMS_BASE]
    if any(x < 0 for x in arms):
        raise ValueError("k too large: negative arm length")
    n = len(NAMES)
    edge_list = []
    for e, we in zip(EDGES, W_FIG1):
        u, v = NAMES.index(e[0]), NAMES.index(e[1])
        prev = u
        for _ in range(we - 1):
            edge_list.append((prev, n))
            prev = n
            n += 1
        edge_list.append((prev, v))
    for ch, ax in zip(ARM_VERTICES, arms):
        prev = NAMES.index(ch)
        for _ in range(ax):
            edge_list.append((prev, n))
            prev = n
            n += 1
    return n, edge_list


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    n, edges = build_edges(k)
    print(n, len(edges))
    for u, v in edges:
        print(u, v)
