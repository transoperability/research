from fractions import Fraction
from itertools import combinations
from math import factorial
from pathlib import Path
import runpy

source = runpy.run_path(str(Path(__file__).with_name("verify_v05_fullerene_algebra.py")))
PRIME = 65537


def remove_known_roots(coeffs):
    while coeffs and coeffs[0] == 0:
        coeffs = coeffs[1:]
    while len(coeffs) > 1 and sum(coeffs) == 0:
        quotient = [0] * (len(coeffs) - 1)
        quotient[-1] = coeffs[-1]
        for i in range(len(quotient) - 2, -1, -1):
            quotient[i] = coeffs[i + 1] + quotient[i + 1]
        coeffs = quotient
    return coeffs


def trim(coeffs):
    while coeffs and coeffs[-1] == 0:
        coeffs.pop()
    return coeffs


def modular_gcd(a, b):
    while b:
        a = a.copy()
        inverse = pow(b[-1], -1, PRIME)
        while a and len(a) >= len(b):
            shift = len(a) - len(b)
            factor = a[-1] * inverse % PRIME
            for i, coefficient in enumerate(b):
                a[i + shift] = (a[i + shift] - factor * coefficient) % PRIME
            trim(a)
        a, b = b, a
    return a


def certify(differences):
    stripped = [remove_known_roots(p) for p in differences]
    if not any(p and p[-1] % PRIME for p in stripped):
        return False
    gcd = []
    for p in stripped:
        gcd = modular_gcd(gcd, trim([c % PRIME for c in p]))
        if len(gcd) == 1:
            return True
    return False


def trace_sums(adj, a, b, c, limit):
    n = len(adj)
    matrix = [[a * (j in adj[i]) if i != j else b * len(adj[i])
               for j in range(n)] for i in range(n)]
    power = [[int(i == j) for j in range(n)] for i in range(n)]
    total = Fraction(n)
    for k in range(1, limit + 1):
        columns = list(zip(*matrix))
        power = [[sum(x * y for x, y in zip(row, col)) for col in columns] for row in power]
        total += Fraction(sum(power[j][j] for j in range(n)), c**k * factorial(k))
    return total


def main():
    count = 0
    late = []
    diagonal = []
    for n in range(20, 46, 2):
        orders = source["enum_fullerenes"](n)
        poly = [source["traces_poly_t"](graph, 14 if n >= 42 else 8) for _, graph in orders]
        for (i, f), (j, g) in combinations(enumerate(poly), 2):
            differences = [trim([x[k] - y[k] if k < len(x) and k < len(y)
                                 else x[k] if k < len(x) else -y[k]
                                 for k in range(max(len(x), len(y)))]) for x, y in zip(f, g)]
            if not certify(differences[:8]):
                late.append((n, i, j))
            if not certify(differences):
                raise SystemExit(f"Unresolved nontrivial factor at C{n}: {(i, j)}")
            if all(sum(p) == 0 for p in differences):
                if not all(sum(x) == sum(y) for x, y in zip(
                        source["traces_poly_t"](orders[i][1], n // 2 + 2),
                        source["traces_poly_t"](orders[j][1], n // 2 + 2))):
                    raise SystemExit(f"Extra diagonal candidate at C{n}: {(i, j)}")
                diagonal.append((n, i, j))
            count += 1
        if n == 32:
            cases = ((2, 3, 1, 6, 8, 22, -1), (2, 3, 1, 3, 4, 22, 1),
                     (3, 4, 3, 8, 128, 26, 1), (3, 4, 3, 8, 9, 26, -1),
                     (2, 3, 3, 11, 176, 26, -1), (2, 3, 3, 11, 12, 26, 1))
            for i, j, a, b, c, k, sign in cases:
                diff = trace_sums(orders[i][1], a, b, c, k) - trace_sums(orders[j][1], a, b, c, k)
                rho = Fraction(6 * (a + b), c)
                bound = 18 * rho**(k + 1) / factorial(k + 1) * (k + 2) / (k + 2 - rho)
                if sign * diff <= bound:
                    raise SystemExit(f"Insufficient signed margin: {(i, j, a, b, c)}")
            print("C32 exact dense-matrix endpoint signs: 6/6")
            for i in (2, 3, 4):
                graph = orders[i][1]
                edges = [f"{u}-{v}" for u, row in enumerate(graph) for v in row if u < v]
                print(f"G{i} adjacency edges: {' '.join(edges)}")

    if count != 5961 or len(diagonal) != 1 or diagonal[0][0] != 44:
        raise SystemExit(f"Coverage mismatch: {count}, {diagonal}")
    if certify([[0, -2, 1], [0, 4, -2]]):
        raise SystemExit("Negative control missed a shared nontrivial root")
    print(f"Pairs requiring more than eight trace degrees: {late}; diagonal pair: {diagonal}")
    print("FULLERENE_CROSSCHECK_PASS pairs=5961 endpoints=6 modular_negative_control=1")


if __name__ == "__main__":
    main()
