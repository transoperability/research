"""Answers to Questions 2 and 3 of Jung, DOI 10.5281/zenodo.25430992.
PDF SHA-256 bcc4b28b45795c5f5df5d9bb071765d455816c56dda605f23a8629bb72b5d2c7.
Replay with python3 -I -B or python3 -I -B -O followed by this file name.

Fixed maximum degree. For any integer D>=1 the attainable ratios are
exactly Q intersect [1/D,1]. Indeed, the size s of any false-twin class
of maximum-degree vertices is at most D, because each vertex in its
common nonempty neighborhood is adjacent to all s class members. Thus
the reciprocal of the ratio is the mean class size, bounded by D.

For a reduced fraction p/q in that interval choose p integers s_i in
[1,D] summing to q. For s_i<D, a component K_(s_i,D) contributes one
maximum-degree twin class of size s_i. For s_i=D use K_(D,D), which
contributes two maximum-degree twin classes of size D. Take two copies
of each component with s_i<D and one copy of each with s_i=D. The union
has 2p classes and 2q maximum-degree vertices. It works also at D=1.

C4-free formula. Let A_u(x)=(1+x)^k_u-1 and D_v=sum_{u in N(v)} k_u.
Distinct open neighborhoods overlap in at most one vertex: two shared
vertices form a 4-cycle with the two distinct hosts. Thus a nonempty
support T with at least two base vertices has a unique host. A singleton
{u} has deg_G(u) hosts, so the nonempty face polynomial of N(G(k)) is

  sum_v ((1+x)^D_v-1) - sum_u (deg_G(u)-1)*A_u(x).

For r>=1 this gives e_r=sum_v binom(D_v,r)-sum_u (deg_G(u)-1)*binom(k_u,r).
One pass over edges gives all D_v, followed by a vertex sum. The same
support argument gives F(G(k),a) for a>=1 by replacing binom(t,r) with
binom(t+a-1,a), since each counted neighborhood or block is a simplex.
These proofs extend the exact scope of the source; priority was not assessed.
"""

from math import comb
from fractions import Fraction
from itertools import combinations


def require(condition, description):
    if not condition:
        raise ValueError(description)


def graph(order, edges):
    adjacency = [set() for _ in range(order)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    return adjacency


def realize(degree, ratio):
    numerator, denominator = ratio.numerator, ratio.denominator
    floor, remaining = divmod(denominator, numerator)
    edges = []
    order = 0
    for i in range(numerator):
        size = floor + (i < remaining)
        for _ in range(1 if size == degree else 2):
            edges.extend((order+u, order+size+v) for u in range(size) for v in range(degree))
            order += size + degree
    return graph(order, edges)


def check_faces(base, weights):
    block = []
    for u, size in enumerate(weights):
        block.extend([u] * size)
    faces = set()
    for host in base:
        neighbors = [i for i, u in enumerate(block) if u in host]
        for r in range(1, len(neighbors)+1):
            faces.update(combinations(neighbors,r))
    degrees = [sum(weights[u] for u in host) for host in base]
    for r in range(1, max(degrees)+1):
        literal = sum(len(s) == r for s in faces)
        formula = sum(comb(d,r) for d in degrees) - sum(
            (len(host)-1)*comb(k,r) for host,k in zip(base,weights))
        require(literal == formula, "face count")
    for budget in range(1, 6):
        literal = sum(comb(budget-1,len(s)-1) for s in faces)
        formula = sum(comb(d+budget-1,budget) for d in degrees) - sum(
            (len(host)-1)*comb(k+budget-1,budget) for host,k in zip(base,weights))
        require(literal == formula, "weighting count")


if __name__ == "__main__":
    count = 0
    for degree in range(1,9):
        for q in range(1,17):
            for p in range(1,q+1):
                ratio = Fraction(p,q)
                if ratio < Fraction(1,degree) or ratio.denominator != q:
                    continue
                adjacency = realize(degree,ratio)
                require(max(map(len,adjacency)) == degree, "maximum degree")
                maximal = [frozenset(n) for n in adjacency if len(n) == degree]
                require(Fraction(len(set(maximal)),len(maximal)) == ratio, "prescribed ratio")
                count += 1
    cases = ([(0,1),(1,2),(2,3),(3,4)], [(0,1),(1,2),(2,3),(3,4),(4,0)],
             [(0,1),(1,2),(2,0),(0,3),(0,4)])
    for edges in cases:
        check_faces(graph(5,edges),[2,1,3,2,1])
    try:
        check_faces(graph(4,[(0,1),(1,2),(2,3),(3,0)]),[2,1,2,1])
    except ValueError as error:
        require(str(error) == "face count", "C4 negative control")
    else:
        raise ValueError("C4 control accepted")
    print(f"{count} inverse ratio instances, three weighted graphs, and the 4-cycle control passed.")
