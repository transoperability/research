"""
H101 / 10.5281/zenodo.25431666 / v1.0.0 / §4 Questions 1–3 and §2.
Author: Henry Chan Jung. Independent extension of the published collapse law.
Source: correction to the published collapse law (version 1.0.0, DOI 10.5281/zenodo.25431666).
PDF SHA256 b0a79fa7e59c40a0178287e7bc65f7ab0457ab1972c5a65e4db64d0b17c4e352.
ZIP SHA256 683b1b205be6c3addd40a178e545ab8198f387372141a96868bdce1c69698241.
Archive PDF and standalone PDF match. All five manifest entries match.
The author checker passes 156 checks with byte-identical basic and optimized output.
Live DOI media was unavailable through the retrieval tool. No priority claim.

Proposed replacement for Question 2.
"For any budget a >= 2, the upper bound is tight exactly when the blown-up
graph is C4-free. If the base graph is C4-free, this is equivalent to requiring
that every vertex replaced by two or more copies is a leaf whose neighbor
has one copy. At budget 1 the bound is always tight."

Proof. In the blown-up graph, UB counts every singleton weighting once and
every weighting with support S of size at least two once per common neighbor.
A duplicated pair has a positive allocation of any total a >= 2, and any
duplicated larger support contains a duplicated pair. In a simple graph,
two vertices have two distinct common neighbors exactly when they are
opposite vertices of a 4-cycle. For a C4-free base, two copies of u have
D_u = sum_{v in N(u)} k_v common neighbors, so a duplicated block requires
D_u = 1. Two vertices in different blocks can have common neighbors in at
most one base block I_v. If that common block is duplicated while D_v = 1,
v has just one base neighbor, contradiction. These exhaust all pairs.

Proposed addition for Questions 1 and 3.
"For bounded base codegree, the collapse formula can be supplemented by
an exact correction with O_t(n + c4) terms given the 4-cycle list. For
K_{2,3}-free graphs, each pair of vertices with codegree two contributes
one product, and there are exactly 2 c4 such pairs."

Proof. For a base support T of size >= 2, let mu(T) be its number of common
neighbors and set W_T(x)=prod_{u in T}((1+x)^k_u-1). Subtract
(mu(T)-1) W_T from the paper's f-polynomial for each T with mu(T)>=2.
For the budget series substitute x=z/(1-z). This is exact for any base.
To enumerate the corrections, recover each intersection of two base
neighborhoods of size >= 2 from the 4-cycle list by grouping opposite
pairs of centers and collecting the other pair's vertices. Enumerate
subsets T of each such intersection with |T|>=2. Each T appears exactly
binom(mu(T),2) times, which recovers mu(T) via the integer square root.
With codegree at most t-1, each center pair generates at most 2^(t-1)
subsets and there are at most 2 c4 center pairs. Thus the stated term
bound holds. It excludes reading the original graph and finding its
4-cycles. For general unbounded codegree or an unconditional O(n) bound
in the K_{2,t}-free case, this argument supplies no such bound.

Handbook proposal: isolate exactly which supports are overcounted, then
recover their multiplicities from witness pairs. Distinguish evaluation
from enumeration when stating the operation count.
Run python3 -I -B REVIEW-20261220-0800-H101-Codegree-Correction.py and repeat with -O.
"""

from collections import Counter
from itertools import combinations
from math import comb, isqrt


def subsets(items, minimum):
    return (choice for size in range(minimum, len(items) + 1)
            for choice in combinations(sorted(items), size))


def require(condition):
    if not condition:
        raise ValueError("certificate mismatch")


def corrected(neighbors, weights, pair_only=False):
    degree = [sum(weights[u] for u in hood) for hood in neighbors]
    hist = Counter()
    for size in range(1, max(degree) + 1):
        hist[size] = sum(comb(d, size) for d in degree)
        hist[size] -= sum((len(hood) - 1) * comb(w, size)
                          for hood, w in zip(neighbors, weights))
    repeats = Counter(t for a, b in combinations(neighbors, 2)
                      for t in subsets(a & b, 2))
    for support, count in repeats.items():
        if pair_only and len(support) != 2:
            continue
        mu = (1 + isqrt(1 + 8 * count)) // 2
        require(comb(mu, 2) == count)
        poly = [1]
        for u in support:
            factor = [0] + [comb(weights[u], j) for j in range(1, weights[u] + 1)]
            product = [0] * (len(poly) + len(factor) - 1)
            for i, a in enumerate(poly):
                for j, b in enumerate(factor):
                    product[i + j] += a * b
            poly = product
        for size, coeff in enumerate(poly):
            hist[size] -= (mu - 1) * coeff
    return +hist


def verify(neighbors, weights):
    blocks = [set((u, i) for i in range(w)) for u, w in enumerate(weights)]
    hoods = [set.union(*(blocks[u] for u in hood)) for hood in neighbors]
    direct = Counter(map(len, {s for hood in hoods for s in subsets(hood, 1)}))
    require(corrected(neighbors, weights) == direct)
    if max((len(a & b) for a, b in combinations(neighbors, 2)), default=0) <= 1:
        pair_count = sum(comb(len(hoods[u]), 2) * weights[u] for u in range(len(weights)))
        tight = pair_count == direct[2]
        criterion = all(w == 1 or len(hoods[u]) == 1 for u, w in enumerate(weights))
        require(tight == criterion)
    return direct


cases = 0
for n in range(2, 6):
    edges = list(combinations(range(n), 2))
    for mask in range(1 << len(edges)):
        neighbors = [set() for _ in range(n)]
        for i, (u, v) in enumerate(edges):
            if mask & (1 << i):
                neighbors[u].add(v)
                neighbors[v].add(u)
        if not all(neighbors):
            continue
        for weights in ([1] * n, [1 + i % 2 for i in range(n)]):
            verify(neighbors, weights)
            cases += 1

k23 = [{2, 3, 4}, {2, 3, 4}, {0, 1}, {0, 1}, {0, 1}]
require(corrected(k23, [1] * 5, pair_only=True)[3] == 2)
require(verify(k23, [1] * 5)[3] == 1)
print(f"{cases} exhaustive graph-and-weight cases passed; dropped triple correction detected.")
