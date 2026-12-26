"""Independent small checks of the bundle. Takes the unpacked bundle path."""
from hashlib import sha256
from itertools import combinations, combinations_with_replacement, product
from pathlib import Path
import re
import sys


bundle = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(bundle))
from encoders import encoding_a, encoding_b


def words(dims):
    return list(product(*(range(d) for d in dims)))


def score(query, secret):
    return sum(a == b for a, b in zip(query, secret))


def all_boards():
    cases = []
    for dims in combinations_with_replacement(range(1, 7), 3):
        size = sum(dims)
        if 5 <= size <= 13 and size % 2 and max(dims) <= size // 2:
            cases.append((size, dims))
    assert len(cases) == 15
    total = 0
    for size, dims in sorted(cases):
        queries = words(dims)
        pairs = list(combinations(queries, 2))
        masks = [sum(1 << i for i, (u, v) in enumerate(pairs)
                     if score(q, u) != score(q, v)) for q in queries]
        full = (1 << len(pairs)) - 1
        # Independent peg renamings send any one question to 000.
        budget = (size - 3) // 2
        count = 0
        for tail in combinations(masks[1:], budget - 1):
            separated = masks[0]
            for mask in tail:
                separated |= mask
            assert separated != full, (dims, tail)
            count += 1
        total += count
        print("ODD", dims, "budget", budget, "anchored sets", count, flush=True)
    print("ODD TOTAL", len(cases), total, flush=True)


def encoded_semantics():
    # Detect the per-pattern conjunctions from their literals. Reference all
    # possible differing-peg patterns independently, without CNF internals.
    dims = (2, 3, 4)
    k = 2
    board = words(dims)
    n_primary = k * sum(dims)
    expected_patterns = {}
    for u, v in combinations(board, 2):
        changed = tuple((p, u[p], v[p]) for p in range(3) if u[p] != v[p])
        expected_patterns[changed] = tuple(score(q, u) != score(q, v) for q in board)
    # Compare multisets: different patterns can have equal separation tables.
    expected = sorted(expected_patterns.values())
    for label, build in (("A", encoding_a.build), ("B", encoding_b.cnf)):
        nv, clauses = build(*dims, k)
        used_limit = n_primary + (sum(dims) if label == "A" else 0)
        clauses_by_aux = {}
        patterns = []
        for row in clauses:
            if row and all(v > used_limit for v in row):
                assert len(row) == k
                patterns.append(row)
            elif row and row[0] < -used_limit:
                clauses_by_aux.setdefault(-row[0], []).append(row[1:])
        # One-peg separation clauses contain both colours in each position.
        var = [[set() for _ in board] for _ in range(k)]
        for t in range(k):
            for j, q in enumerate(board):
                v = t * sum(dims) + 1
                for d, p in zip(dims, q):
                    var[t][j].add(v + p)
                    v += d
        tables = []
        for p, d in enumerate(dims):
            offset = sum(dims[:p]) + 1
            for a, b in combinations(range(d), 2):
                row = {t * sum(dims) + offset + u for t in range(k) for u in (a, b)}
                assert any(set(clause) == row for clause in clauses)
                tables.append(tuple(bool(row & x) for x in var[0]))
        for group in patterns:
            for t, aux in enumerate(group):
                tests = clauses_by_aux[aux]
                table = tuple(all(any((abs(lit) in assignment) == (lit > 0)
                                      for lit in row) for row in tests)
                              for assignment in var[t])
                if t == 0:
                    tables.append(table)
                else:
                    assert table == tables[-1]
        assert sorted(tables) == expected, (label, len(tables), len(expected))
        print("CNF", label, "truth tables", len(tables), "questions", len(board),
              "slots", k, "shape", (nv, len(clauses)))


def manuscript_witnesses():
    body = (bundle / "paper/main.tex").read_text()
    boards = re.findall(r"^\((\d+),(\d+),(\d+)\)&: (.*)$", body, re.MULTILINE)
    assert len(boards) == 8
    for a, b, c, text in boards:
        dims = (int(a), int(b), int(c))
        qs = [tuple(map(int, q)) for q in re.findall(r"(?<!\d)\d{3}(?!\d)", text)]
        assert len(set(qs)) == 11 and all(q in words(dims) for q in qs)
        responses = {tuple(score(q, s) for q in qs) for s in words(dims)}
        assert len(responses) == len(words(dims))
        print("WITNESS", dims, len(responses))


manuscript_witnesses()
encoded_semantics()
all_boards()
print("CHECKER_SHA256", sha256(Path(__file__).read_bytes()).hexdigest())
