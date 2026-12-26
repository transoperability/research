"""Verify the reported counterexamples directly from the bundled orbit table."""
import csv
from itertools import combinations
from math import lcm, prod
from pathlib import Path
import re


def target(bits):
    matrix = [[0] * 4 for _ in range(4)]
    upper = [(i, j) for i in range(4) for j in range(i, 4)]
    if len(bits) != len(upper) or set(bits) - {'0', '1'}:
        raise ValueError(f'Invalid symmetric-matrix bit string: {bits}')
    for (i, j), bit in zip(upper, bits):
        matrix[i][j] = matrix[j][i] = int(bit)
    return matrix


def count_core(matrix, size, edges, weights):
    lower_edges = [[a for a, b in edges if b == i] for i in range(size)]

    def extend(colors):
        i = len(colors)
        if i == size:
            return 1
        return sum(weights[c] * extend((*colors, c)) for c in range(4)
                   if weights[c] and all(matrix[colors[j]][c] for j in lower_edges[i]))
    return extend(())


small_graphs = {
    "P3": (3, [(0, 1), (1, 2)]),
    "K1,3": (4, [(0, i) for i in range(1, 4)]),
    "paw": (4, [(0, 1), (0, 2), (1, 2), (0, 3)]),
    "P4": (4, [(0, 1), (1, 2), (2, 3)]),
    "C5": (5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]),
    "K1,4": (5, [(0, i) for i in range(1, 5)]),
}


def verify_witness(matrix, witness):
    label, expected = witness.split("; hom=")
    if label in small_graphs:
        size, edges = small_graphs[label]
        degrees = [sum(i in edge for edge in edges) for i in range(size)]
        h = count_core(matrix, size, edges, [1] * 4)
    else:
        match = re.fullmatch(r"clique-(\d+) with (\d+) leaves per vertex", label)
        if match is None:
            raise ValueError(witness)
        core, leaves = map(int, match.groups())
        degrees = [core - 1 + leaves] * core + [1] * (core * leaves)
        # Each leaf has only its core neighbor; sum it before enumerating the core.
        weights = [sum(row) ** leaves for row in matrix]
        h = count_core(matrix, core, list(combinations(range(core), 2)), weights)
    if h != int(expected):
        raise ValueError(f"Homomorphism count mismatch for {witness}: {h}")
    exponent = lcm(*(d + 1 for d in degrees))
    clique_values = {
        k: count_core(matrix, k, list(combinations(range(k), 2)), [1] * 4)
        for k in {d + 1 for d in degrees}
    }
    right = prod(clique_values[d + 1] ** (exponent // (d + 1)) for d in degrees)
    if not h ** exponent < right:
        raise ValueError(f"No strict counterexample for {witness}")
    return h, exponent


def main():
    path = Path(__file__).with_name("orbits.csv")
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    negative = [row for row in rows if row["classification"] == "not clique-minimizing"]
    count = sum(int(row["multiplicity"]) for row in negative)
    if len(rows) != 90 or len(negative) != 56 or count != 705:
        raise ValueError("Unexpected orbit totals")
    for row in negative:
        h, exponent = verify_witness(target(row["canonical_bits"]), row["witness"])
        print(row["canonical_bits"], row["multiplicity"], row["witness"], f"LCM={exponent}")
    print("WITNESS_TABLE_PASS orbits=56 labelled_models=705")


if __name__ == "__main__":
    main()
