"""Reconstruct the two strict-cover DIMACS clause multisets."""
from itertools import combinations
import os


def expected_formula(order, size):
    # x_i uses variable i+1, and s(i,j) counts the first i membership bits.
    def s(i, j):
        return order + 1 + i * (size + 2) + j

    clauses = [(1,)]
    clauses.extend((s(i, 0),) for i in range(order + 1))
    clauses.extend((-s(0, j),) for j in range(1, size + 2))
    for i in range(1, order + 1):
        for j in range(1, size + 2):
            p, q, y = s(i - 1, j), s(i - 1, j - 1), s(i, j)
            clauses.extend([(-p, y), (-i, -q, y), (p, i, -y), (p, q, -y)])
    clauses.extend([(s(order, size),), (-s(order, size + 1),)])

    pairs = [[] for _ in range(order)]
    for a, b in combinations(range(order), 2):
        pairs[(a + b) % order].append((a + 1, b + 1))
    var = s(order, size + 1)
    for residue_pairs in pairs:
        selectors = []
        for a, b in residue_pairs:
            var += 1
            selectors.append(var)
            clauses.extend([(-var, a), (-var, b)])
        clauses.append(tuple(selectors))
    return var, clauses


def verify(order, size, root):
    path = os.path.join(root, "certificates", f"sc_{order}_{size}.cnf")
    with open(path, "r", encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    header, lines = lines[0], lines[1:]
    var, clauses = expected_formula(order, size)
    if header.split() != ["p", "cnf", str(var), str(len(clauses))]:
        raise RuntimeError(f"DIMACS header mismatch in {os.path.basename(path)}")
    actual = []
    for line in lines:
        lits = tuple(map(int, line.split()))
        if not lits or lits[-1] != 0 or any(lit == 0 for lit in lits[:-1]):
            raise RuntimeError(f"Invalid clause in {os.path.basename(path)}")
        actual.append(lits[:-1])
    normalize = lambda rows: sorted(tuple(sorted(row)) for row in rows)
    if normalize(actual) != normalize(clauses):
        raise RuntimeError(f"Reconstructed clause multiset differs in {os.path.basename(path)}")
    print(f"STRICT_COVER_CNF_MATCH order={order} size={size} vars={var} clauses={len(clauses)}")


if __name__ == "__main__":
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    for order, size in ((19, 7), (23, 8)):
        verify(order, size, root)
