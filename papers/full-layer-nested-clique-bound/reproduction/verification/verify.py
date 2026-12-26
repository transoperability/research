import itertools
import math
from fractions import Fraction


def make_nested(m, rs):
    k = len(rs)
    n = k + m
    M = [[0] * n for _ in range(n)]
    for j, rj in enumerate(rs):
        for c in range(k, k + rj):
            M[j][c] = M[c][j] = 1
    for a in range(k, k + m):
        for b in range(k, k + m):
            M[a][b] = 1
    return M


def z_brute_inhom(n, edges, M, m, mu_vecs):
    s = len(M)
    k = s - m
    tot = Fraction(0)
    for col in itertools.product(range(s), repeat=n):
        ok = True
        for u, v in edges:
            if M[col[u]][col[v]] == 0:
                ok = False
                break
        if not ok:
            continue
        w = Fraction(1)
        for v in range(n):
            c = col[v]
            if c < k:
                w *= mu_vecs[v][c]
        tot += w
    return tot


def num_pos_eigs_symmetric(M):
    n = len(M)

    def matmul(A, B):
        return [[sum(A[i][t] * B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]

    def tr(A):
        return sum(A[i][i] for i in range(n))

    B = [row[:] for row in M]
    coeffs = [1]
    for k in range(1, n + 1):
        ck = tr(B) // k
        coeffs.append(-ck)
        if k < n:
            B = matmul(M, [[B[i][j] - (ck if i == j else 0) for j in range(n)] for i in range(n)])
    nz = [x for x in coeffs if x != 0]
    return sum(1 for i in range(len(nz) - 1) if nz[i] * nz[i + 1] < 0)



def check_partition_inequality(n, edges, m, layers, fugacities):
    matrix = make_nested(m, layers)
    degrees = [0] * n
    neighbors = [set() for _ in range(n)]
    for u, v in edges:
        degrees[u] += 1
        degrees[v] += 1
        neighbors[u].add(v)
        neighbors[v].add(u)

    powers = [degree + 1 for degree in degrees]
    exponent = math.lcm(*powers)
    lhs = z_brute_inhom(n, edges, matrix, m, fugacities) ** exponent
    rhs = Fraction(1)
    effective = []
    for degree, power, weights in zip(degrees, powers, fugacities):
        one_layer = sum(weight * size ** degree for weight, size in zip(weights, layers))
        effective.append(Fraction(one_layer, m ** power))
        rhs *= (m ** power + power * one_layer) ** (exponent // power)

    pending = set(range(n))
    expect_equality = True
    while pending:
        frontier = {pending.pop()}
        component = set(frontier)
        while frontier:
            vertex = frontier.pop()
            new = neighbors[vertex] & pending
            pending.difference_update(new)
            component.update(new)
            frontier.update(new)
        values = {effective[v] for v in component}
        is_clique = all(degrees[v] == len(component) - 1 for v in component)
        expect_equality &= values == {0} or (is_clique and len(values) == 1)
    if lhs < rhs or (lhs == rhs) != expect_equality:
        raise RuntimeError(f"Incorrect inequality or equality: {n}, {edges}, {fugacities}")


def main():
    profiles = [(2, (1, 2), (2, 2)), (3, (1, 3), (2, 2)),
                (3, (1, 2, 3), (3, 3)), (4, (1, 2, 3, 4), (4, 4)),
                (3, (1, 2), (3, 2))]
    for m, layers, signature in profiles:
        matrix = make_nested(m, layers)
        negated = [[-entry for entry in row] for row in matrix]
        if (num_pos_eigs_symmetric(matrix), num_pos_eigs_symmetric(negated)) != signature:
            raise RuntimeError(f"Incorrect inertia for {m}, {layers}")

    checks = 0
    for n in range(1, 5):
        pool = list(itertools.combinations(range(n), 2))
        tests = [
            [(0, 0)] * n,
            [(1, 1)] * n,
            [(Fraction(1, 2), Fraction(3, 4)) if v % 2 == 0 else
             (Fraction(2, 3), Fraction(1, 5)) for v in range(n)],
            [(2, Fraction(1, 2)) if v % 2 == 0 else (1, 1) for v in range(n)],
        ]
        for bits in itertools.product((False, True), repeat=len(pool)):
            edges = [edge for edge, used in zip(pool, bits) if used]
            for weights in tests:
                check_partition_inequality(n, edges, 2, (1, 2), weights)
                checks += 1
    print(f"FULL_LAYER_REPLAY_PASS inertia={len(profiles)} weighted_comparisons={checks}")


if __name__ == "__main__":
    main()
