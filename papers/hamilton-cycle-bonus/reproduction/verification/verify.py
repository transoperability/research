"""Exact finite checks for the padding identity and the tripartite example."""

from fractions import Fraction as Q
from functools import lru_cache
from itertools import permutations
from math import factorial
from random import Random


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def padding():
    rng = Random(261223755)
    for n in (8, 12, 20):
        for field in range(30):
            matrix = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i):
                    matrix[i][j] = matrix[j][i] = int(rng.randrange(10) < 6)
            degrees = list(map(sum, matrix))
            average = Q(sum(degrees), n)
            exceptional = set(rng.sample(range(n), 1 + field % 3))
            regular = set(range(n)) - exceptional
            h = [max(Q(d), average / 4) if i in exceptional else average for i, d in enumerate(degrees)]
            q = [[average * matrix[i][j] / (h[i] * h[j]) for j in range(n)] for i in range(n)]
            for i in exceptional:
                fill = (1 - sum(q[i][j] for j in regular)) / len(regular)
                require(fill >= 0, "padding lost domination")
                for j in regular:
                    q[i][j] += fill
                    q[j][i] += fill
                require(sum(q[i][j] for j in regular) == 1, "padding row failure")
            defect = sum(map(sum, q)) - n
            expected = 2 * sum(1 - degrees[i] / average for i in exceptional)
            expected += sum(q[i][j] + matrix[i][j] / average for i in exceptional for j in exceptional)
            require(defect == expected, "padding mass identity failure")
    print("PADDING_PASS: 90 random symmetric integer inputs, exact mass identity")


@lru_cache(None)
def color_words(a, b, c, last):
    counts = (a, b, c)
    if sum(counts) == 0:
        return int(last != 0)
    result = 0
    for next_color, count in enumerate(counts):
        if count and next_color != last:
            rest = list(counts)
            rest[next_color] -= 1
            result += color_words(*rest, next_color)
    return result


def turan():
    for m in (2, 4, 8, 16, 24):
        n = 3 * m
        twice_cycles = color_words(m - 1, m, m, 0) * factorial(m - 1) * factorial(m) ** 2
        if m == 2:
            brute = sum(all(path[i] // m != path[(i + 1) % n] // m for i in range(n))
                        for path in ((0,) + tail for tail in permutations(range(1, n))))
            require(twice_cycles == brute, "Turan recurrence failed brute check")
        ratio = Q(twice_cycles * 3 ** n, factorial(n - 1) * 2 ** n)
        require(2 < ratio < 4, "Turan ratio not in test bracket")
        scaled = ratio.numerator * 1000000 // ratio.denominator
        print(f"TURAN_K3: n={n:2} H/E(n,2/3) in [{scaled}/10^6, {scaled + 1}/10^6)")

def exact_turan_witness(k, m):
    """Complete k-partite graph with the small-part matching removed."""
    if k < 3 or m < 2 or m % 2:
        raise ValueError("need at least three parts and positive even m")
    n = k * m + 1
    colors = [0] * (m + 1)
    for part in range(1, k):
        colors.extend([part] * m)
    adjacency = [
        {j for j in range(n) if colors[i] != colors[j]} for i in range(n)
    ]
    for part in range(k - 1):
        left = m + 1 + part * m
        right = m + 1 + ((part + 1) % (k - 1)) * m + m // 2
        for i in range(m // 2):
            adjacency[left + i].remove(right + i)
            adjacency[right + i].remove(left + i)
    return adjacency


def directed_cycles(adjacency):
    """Count cycles starting at vertex zero by subset dynamic programming."""
    states = {(1, 0): 1}
    for _ in range(1, len(adjacency)):
        next_states = {}
        for (mask, end), count in states.items():
            for other in adjacency[end]:
                if mask & (1 << other):
                    continue
                target = (mask | (1 << other), other)
                next_states[target] = next_states.get(target, 0) + count
        states = next_states
    return sum(count for (_, end), count in states.items() if 0 in adjacency[end])


def exact_density():
    for k, m in ((3, 2), (3, 4), (4, 2), (5, 2), (6, 2)):
        adjacency = exact_turan_witness(k, m)
        n = len(adjacency)
        degree = (k - 1) * m
        require(all(len(row) == degree for row in adjacency), "bad degree")
        require(all(i not in row and all(i in adjacency[j] for j in row)
                    for i, row in enumerate(adjacency)), "not a simple graph")
        require(Q(degree, n - 1) == Q(k - 1, k), "bad exact density")
        count = directed_cycles(adjacency)
        require(count > 0 and count % 2 == 0, "invalid cycle count")
        if n == 7:
            brute = sum(all(path[(i + 1) % n] in adjacency[path[i]] for i in range(n))
                        for path in ((0,) + tail for tail in permutations(range(1, n))))
            require(count == brute, "subset count disagrees with permutations")
        print(f"EXACT_DENSITY_PASS: k={k} n={n} p={Q(k - 1, k)} cycles={count // 2}")


def alternating_contraction():
    """Check that odd-order expansion gives two orientations per base cycle."""
    for m in (2, 3, 4):
        n = 2 * m + 1
        adjacency = [
            {j for j in range(n) if (i < m) != (j < m)} for i in range(n)
        ]
        adjacency[m].add(m + 1)
        adjacency[m + 1].add(m)
        expected = 2 * factorial(m) * factorial(m - 1)
        require(directed_cycles(adjacency) == expected, "odd-order count mismatch")
    print("ODD_CONTRACTION_PASS: n=5,7,9")


if __name__ == "__main__":
    padding()
    turan()
    exact_density()
    alternating_contraction()
