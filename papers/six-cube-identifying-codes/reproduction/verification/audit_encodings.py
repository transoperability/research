"""Rebuild the certificate inputs from the six-cube and compare their rows."""

from collections import Counter
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "certificates"
VERTICES = range(64)
EDGES = [(u, v) for u, v in combinations(VERTICES, 2) if (u ^ v).bit_count() == 1]
BALLS = [{v for v in VERTICES if (u ^ v).bit_count() <= 1} for u in VERTICES]


def cover_rows():
    return [[word + 1 for word in BALLS[u]] for u in VERTICES]


def local_rows():
    return [[word + 1 for word in BALLS[u] ^ BALLS[v]] for u, v in EDGES]


def locating_rows():
    for u, v in combinations(VERTICES, 2):
        # Use open balls plus the two codeword guards, as in the original CNF.
        difference = (BALLS[u] - {u}) ^ (BALLS[v] - {v})
        yield [u + 1, v + 1] + [word + 1 for word in difference]


def read_cnf(path):
    rows, row = [], []
    for line in path.read_text().splitlines():
        if line[:1] in ("c", "p"):
            continue
        for lit in map(int, line.split()):
            if lit:
                row.append(lit)
            else:
                rows.append(row)
                row = []
    if row:
        raise ValueError(f"Unterminated clause in {path.name}")
    return rows


def counter_rows(budget, n=64):
    """Sequential counter for x_1 + ... + x_n <= budget.

    The auxiliary literal ("s", i, j) means that at least j of x_1..x_i hold.
    States from which budget + 1 can no longer be reached are omitted.
    """
    def state(i, j):
        return 1 <= j <= min(i, budget) and j + (n - i) > budget

    rows = [[-1, ("s", 1, 1)]] if state(1, 1) else []
    for i in range(2, n + 1):
        for j in range(1, budget + 2):
            if j <= budget and state(i, j):
                if state(i - 1, j):
                    rows.append([("-s", i - 1, j), ("s", i, j)])
                if j == 1:
                    rows.append([-i, ("s", i, 1)])
                elif state(i - 1, j - 1):
                    rows.append([("-s", i - 1, j - 1), -i, ("s", i, j)])
            elif j == budget + 1 and state(i - 1, budget):
                rows.append([("-s", i - 1, budget), -i])
    return rows


def name_counter_variables(rows):
    """Read the meaning of each auxiliary variable from the clauses themselves."""
    names = {}
    changed = True
    while changed:
        changed = False
        for row in rows:
            head = [lit for lit in row if lit > 64]
            if len(head) != 1 or head[0] in names:
                continue
            aux = [-lit for lit in row if lit < -64]
            word = [-lit for lit in row if -64 <= lit < 0]
            if not aux and len(word) == 1:
                names[head[0]] = (word[0], 1)
            elif len(aux) == 1 and aux[0] in names:
                i, j = names[aux[0]]
                names[head[0]] = (i + 1, j + len(word))
            else:
                continue
            changed = True
    if len(set(names.values())) != len(names):
        raise ValueError("Two counter variables have the same meaning")

    def rename(lit):
        if abs(lit) <= 64:
            return lit
        return ("s" if lit > 0 else "-s",) + names[abs(lit)]
    return [[rename(lit) for lit in row] for row in rows]


def audit_cnf(file, kind, budget, units):
    body = local_rows() if kind == "LID" else list(locating_rows())
    expected = cover_rows() + body + counter_rows(budget) + [[lit] for lit in units]
    actual = name_counter_variables(read_cnf(ROOT / file))
    if Counter(map(lambda row: tuple(sorted(row, key=str)), expected)) != Counter(
        map(lambda row: tuple(sorted(row, key=str)), actual)
    ):
        raise ValueError(f"Clause mismatch in {file}")
    print(f"{file}: {len(actual)}/{len(expected)} clauses match")


def pb_row(terms, rhs):
    return tuple(sorted(terms)), rhs


def read_pb(path):
    rows = []
    for line in path.read_text().splitlines():
        if not line.strip() or line.startswith("*"):
            continue
        left, right = line.removesuffix(";").split(">=")
        fields = left.split()
        terms = [(int(name[1:]), int(coef)) for coef, name in zip(fields[::2], fields[1::2])]
        rows.append(pb_row(terms, int(right)))
    return Counter(rows)


def audit_pb():
    base = [pb_row([(v, 1) for v in row], 1) for row in cover_rows() + local_rows()]
    base.append(pb_row([(v + 1, -1) for v in VERTICES], -13))
    a = [pb_row([(1, 1)], 1)]
    a += [pb_row([(u + 1, -1), (v + 1, -1)], -1) for u, v in EDGES]
    b = [pb_row([(1, 1)], 1), pb_row([(2, 1)], 1)]
    for axis in range(1, 5):
        coeffs = [((v >> axis) & 1) - ((v >> (axis + 1)) & 1) for v in VERTICES]
        b.append(pb_row([(v + 1, coeffs[v]) for v in VERTICES if coeffs[v]], 0))
    for file, extra in (("q6_lid_k13_branchA_indep.opb", a), ("q6_lid_k13_branchB_edge01.opb", b)):
        if read_pb(ROOT / "pb" / file) != Counter(base + extra):
            raise ValueError(f"Row mismatch in {file}")
        print(f"{file}: 257 base rows and {len(extra)} symmetry rows match")


def main():
    audit_cnf("lid13-anchored.cnf", "LID", 13, [1])
    audit_cnf("lid14-isolated.cnf", "LID", 14, [1] + [-(1 + (1 << i)) for i in range(6)])
    audit_cnf("ld15-anchored.cnf", "LD", 15, [1])
    audit_cnf("ld16-edge.cnf", "LD", 16, [1, 2])
    audit_pb()


if __name__ == "__main__":
    main()
