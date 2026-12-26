"""Replay the rounded N9 export and compare its exact classes with Pistol's notebook."""
import sys
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from itertools import combinations
from math import comb, lcm, prod
from pathlib import Path
import platform
import re



PISTOL_URL = (
    "https://raw.githubusercontent.com/meapistol/Spectra-of-graphs/"
    "9593d34843790d64fa5f4603592cbb81496ca162/LargeGraphs.nb"
)
PISTOL_SHA256 = "1b250da5e49353068cd65b1876d332256113970ab5a6a3f0b32eaa11391f1061"


def require(value, details):
    if not value:
        raise ValueError(details)


def graph(edges):
    adjacency = [set() for _ in range(9)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = {0}
    todo = [0]
    while todo:
        u = todo.pop()
        for v in adjacency[u] - seen:
            seen.add(v)
            todo.append(v)
    require(len(seen) == 9, ('disconnected', edges))
    return adjacency


def scattered(adj):
    arcs = [(u, v) for u in range(9) for v in sorted(adj[u])]
    return [[(Fraction(2, len(adj[v]))-int(u == y)) if v == x else Fraction(0)
             for x, y in arcs] for u, v in arcs]


def polynomial(matrix):
    n = len(matrix)
    scale = lcm(*(entry.denominator for row in matrix for entry in row))
    rows = [[(i, int(val*scale)) for i, val in enumerate(row) if val] for row in matrix]
    power = [[int(i == j) for j in range(n)] for i in range(n)]
    traces = [0]
    coef = [1]
    for k in range(1, n+1):
        power = [[sum(val*power[i][j] for i, val in row) for j in range(n)] for row in rows]
        traces.append(sum(power[i][i] for i in range(n)))
        numerator = -sum(coef[k-i]*traces[i] for i in range(1, k+1))
        c, remainder = divmod(numerator, k)
        require(remainder == 0, ('Newton identities', k))
        coef.append(c)
    return tuple(Fraction(c, scale**i) for i, c in enumerate(coef))


def branch_controls():
    expected = [0]*25
    for k in range(6):
        level = (-1)**k * comb(5, k)
        expected[4*k] += level
        expected[4*k+4] += level
    for left in (1, 2, 3):
        edges = [(0, j) for j in range(3, 9)]
        edges += [(1 if j < 3+left else 2, j) for j in range(3, 9)]
        adj = graph(edges)
        require(polynomial(scattered(adj)) == tuple(expected), left)
        degree_product = prod(map(len, adj))
        require(degree_product == (1920, 3072, 3456)[left-1], left)
        print(f'Branches {left}+{6-left}: exact scattering polynomial (z^4-1)^5(z^4+1), degree product {degree_product}')


def archived_export():
    path = Path(__file__).resolve().parents[1] / 'raw/n9_groups.txt'
    pairs = tuple(combinations(range(9), 2))
    sizes = Counter()
    no_degree_two = 0
    seen = set()
    for index, line in enumerate(path.read_text().splitlines(), 1):
        masks = tuple(map(int, line.split()))
        require(len(masks) >= 2, ('short line', index))
        spectra = set()
        group_no_degree_two = True
        for mask in masks:
            require(0 < mask < 2**36 and mask not in seen, ('invalid or repeated mask', index, mask))
            seen.add(mask)
            edge_list = [pair for b, pair in enumerate(pairs) if mask >> b & 1]
            adj = graph(edge_list)
            group_no_degree_two &= all(len(row) != 2 for row in adj)
            spectra.add(signature(edge_list))
        require(len(spectra) == 1, ('rounded mismatch', index))
        sizes[len(masks)] += 1
        no_degree_two += group_no_degree_two
    require(sizes == {2: 305, 3: 10, 4: 1} and no_degree_two == 59, (sizes, no_degree_two))
    print(f'N9_EXPORT_PASS: {sum(sizes.values())} groups, {len(seen)} distinct masks, 59 degree-two-free groups, zero mismatches')
    print(f'{platform.python_implementation()} {platform.python_version()} | stdlib-exact | {platform.system()} {platform.machine()}')


VERTICES = 9
EDGES = tuple(combinations(range(VERTICES), 2))


def determinant(rows):
    """Fraction-free elimination, with row pivoting for singular leading minors."""
    sign, divisor = 1, 1
    size = len(rows)
    for k in range(size - 1):
        pivot_row = next((i for i in range(k, size) if rows[i][k]), None)
        if pivot_row is None:
            return 0
        if pivot_row != k:
            rows[k], rows[pivot_row] = rows[pivot_row], rows[k]
            sign = -sign
        pivot = rows[k][k]
        for i in range(k + 1, size):
            weight = rows[i][k]
            for j in range(k + 1, size):
                rows[i][j] = (pivot * rows[i][j] - weight * rows[k][j]) // divisor
            rows[i][k] = 0
        divisor = pivot
    return sign * rows[-1][-1]


def signature(edges):
    # The edge count plus the normalized characteristic polynomial determines
    # equilateral scattering by the determinant identity for reversal on arcs.
    matrix = [[0] * VERTICES for _ in range(VERTICES)]
    for u, v in edges:
        matrix[u][v] = matrix[v][u] = -1
    degrees = [-sum(row) for row in matrix]
    degree_product = prod(degrees)
    if not degree_product:
        raise ValueError("Isolated vertex in archive")
    evaluations = []
    # Nine values determine a monic polynomial of degree nine.
    for x in range(2, 2 + VERTICES):
        rows = [row.copy() for row in matrix]
        for index, degree in enumerate(degrees):
            rows[index][index] = x * degree
        evaluations.append(Fraction(determinant(rows), degree_product))
    return len(edges), tuple(evaluations)


def neighbours(edges):
    adjacency = [set() for _ in range(VERTICES)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    return adjacency


def isomorphic(left, right):
    def colors(adjacency):
        return [
            (len(row), tuple(sorted(len(adjacency[v]) for v in row)))
            for row in adjacency
        ]

    left_colors, right_colors = colors(left), colors(right)
    if Counter(left_colors) != Counter(right_colors):
        return False
    candidates = {
        u: tuple(v for v in range(VERTICES) if right_colors[v] == left_colors[u])
        for u in range(VERTICES)
    }
    order = sorted(candidates, key=lambda u: len(candidates[u]))

    def extend(mapping, used):
        if len(mapping) == VERTICES:
            return True
        u = order[len(mapping)]
        for v in candidates[u]:
            if v in used or any((i in left[u]) != (j in right[v]) for i, j in mapping):
                continue
            if extend(mapping + [(u, v)], used | {v}):
                return True
        return False

    return extend([], set())


def check_exact_export(archive):

    groups_by_signature = defaultdict(list)
    sizes = Counter()
    all_masks = set()
    for number, line in enumerate(archive.read_text().splitlines(), start=1):
        masks = tuple(map(int, line.split()))
        classes, graphs = set(), []
        for mask in masks:
            if not 0 < mask < (1 << len(EDGES)) or mask in all_masks:
                raise ValueError(f"Invalid or reused mask on line {number}: {mask}")
            all_masks.add(mask)
            edges = [edge for i, edge in enumerate(EDGES) if mask & (1 << i)]
            classes.add(signature(edges))
            graphs.append(neighbours(edges))
        if len(classes) != 1:
            raise ValueError(f"Exact mismatch in line {number}: {masks}")
        if any(isomorphic(a, b) for a, b in combinations(graphs, 2)):
            raise ValueError(f"Isomorphic members in line {number}: {masks}")
        groups_by_signature[classes.pop()].append(number)
        sizes[len(masks)] += 1

    split_lines = [lines for lines in groups_by_signature.values() if len(lines) > 1]
    if sizes != {2: 305, 3: 10, 4: 1}:
        raise ValueError(f"Unexpected size table: {sizes}")
    require(len(all_masks) == 644 and not split_lines, ("Unexpected exact class counts", split_lines))

    controls = []
    for left in (1, 2, 3):
        edges = [(0, v) for v in range(3, 9)]
        edges.extend((1 if v < 3 + left else 2, v) for v in range(3, 9))
        controls.append(signature(edges))
    if len(set(controls)) != 1:
        raise ValueError("The exact branch controls differ")

    print(f"N9_EXACT_EXPORT groups={sum(sizes.values())} masks={len(all_masks)} exact_signatures={len(groups_by_signature)}")
    print(f"N9_EXACT_EXPORT split_lines={split_lines}")
    print(f"N9_EXACT_CONTROLS matching=3 in_archived_export={controls[0] in groups_by_signature}")


def decode_graphs(notebook_text):
    text = notebook_text.split('RowBox[{"ninevertices", "=",', 1)[1]
    cell = text.split('}, Closed]],', 1)[0]
    graph_boxes = cell.split("Typeset`graph = HoldComplete[")[1:]
    for index, box in enumerate(graph_boxes, 1):
        sparse = re.search(
            r"SparseArray\[\s*Automatic,\s*\{9,\s*9\},\s*0,\s*\{\s*1,\s*"
            r"\{\{([\d,\s]+)\},\s*\{([\d{},\s]+)\}\},\s*Pattern\}",
            box,
        )
        drawing = re.search(r"ArrowBox\[(\{\{[\d{},\s]+\}\}),\s*[\d.]", box)
        if sparse is None or drawing is None:
            raise ValueError(f"Cannot decode notebook graph {index}")
        offsets, columns = (list(map(int, re.findall(r"\d+", group))) for group in sparse.groups())
        if len(offsets) != 10 or offsets[0] != 0 or offsets[-1] != len(columns):
            raise ValueError(f"Invalid notebook adjacency offsets at graph {index}")
        arcs = {
            (u, columns[position] - 1)
            for u in range(9)
            for position in range(offsets[u], offsets[u + 1])
        }
        drawn_edges = {
            (int(u) - 1, int(v) - 1)
            for u, v in re.findall(r"\{\s*(\d+)\s*,\s*(\d+)\s*\}", drawing.group(1))
        }
        edges = sorted((u, v) for u, v in arcs if u < v)
        if (
            set(edges) != drawn_edges
            or arcs != set(edges) | {(v, u) for u, v in edges}
            or len(arcs) != len(columns)
            or not all(0 <= u < v < 9 for u, v in edges)
        ):
            raise ValueError(f"SparseArray and drawing disagree at graph {index}")
        yield edges


def check_notebook(notebook_bytes, archive):
    require(hashlib.sha256(notebook_bytes).hexdigest() == PISTOL_SHA256, "Notebook SHA-256 differs")
    pistol = defaultdict(list)
    for index, edges in enumerate(decode_graphs(notebook_bytes.decode()), 1):
        pistol[signature(edges)].append((index, neighbours(edges)))
    sizes = Counter(map(len, pistol.values()))
    total = sum(sizes[size] * size for size in sizes)
    if len(pistol) != 316 or total != 644:
        raise ValueError(f"Unexpected size of the checked notebook cell: {sizes}")
    for members in pistol.values():
        if any(isomorphic(g, h) for (_, g), (_, h) in combinations(members, 2)):
            raise ValueError(f"Repeated graph in notebook class: {members}")
    print(f"PISTOL_NOTEBOOK classes={len(pistol)} graphs={total} sizes={dict(sorted(sizes.items()))}")

    matched = set()
    extras = []
    for number, line in enumerate(archive.read_text().splitlines(), 1):
        for mask in map(int, line.split()):
            edges = [edge for i, edge in enumerate(EDGES) if mask & (1 << i)]
            key = signature(edges)
            graph = neighbours(edges)
            members = pistol.get(key, ())
            matches = [index for index, known in members if isomorphic(graph, known)]
            if len(matches) > 1 or matched.intersection(matches):
                raise ValueError(f"Repeated notebook match on archive line {number}: {matches}")
            if matches:
                matched.update(matches)
            else:
                extras.append((number, mask, len(members), edges))

    missing = set(range(1, total + 1)) - matched
    require(not missing and not extras, ("Graph sets differ", sorted(missing), extras))
    print(f"PISTOL_COMPARE matched={len(matched)} missing=[] extra=0")


if __name__ == "__main__":
    archive = Path(__file__).resolve().parents[1] / "raw/n9_groups.txt"
    branch_controls()
    archived_export()
    check_exact_export(archive)
    if len(sys.argv) == 3 and sys.argv[1] == "--pistol-notebook":
        check_notebook(Path(sys.argv[2]).read_bytes(), archive)
