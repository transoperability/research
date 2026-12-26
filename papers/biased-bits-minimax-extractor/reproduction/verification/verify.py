from fractions import Fraction
from itertools import product


def weight(x):
    return bin(x).count("1")


def bound(n, m, q):
    total = (1 << m) - 1
    k, j = divmod(n * (1 << (m - 1)), total)
    return (total - j) * q ** k + j * q ** (k + 1)


def full_two_output_replay(n, rho):
    size = 1 << n
    plus = rho.denominator + rho.numerator
    minus = rho.denominator - rho.numerator
    rows = [[plus ** (n - weight(x ^ s)) * minus ** weight(x ^ s)
             for x in range(size)] for s in range(size)]
    best = None
    minimizers = 0
    for table in product(range(4), repeat=size):
        largest = 0
        for row in rows:
            bins = [0] * 4
            for value, mass in zip(table, row):
                bins[value] += mass
            largest = max(largest, sum(x * x for x in bins))
            if best is not None and largest > best:
                break
        if best is None or largest < best:
            best = largest
            minimizers = 1
        elif largest == best:
            minimizers += 1
    exact = Fraction(4 * best, (2 * rho.denominator) ** (2 * n)) - 1
    if exact != bound(n, 2, rho ** 2):
        raise ValueError(f"nonlinear search disagreed at length {n}")
    return exact, minimizers


def verify_residues():
    checked = 0
    for m in range(2, 6):
        modulus = (1 << m) - 1
        for n in range(1, 6 * modulus):
            q, r = divmod(n, modulus)
            j = (n * (1 << (m - 1))) % modulus
            allowed = j in (0, 1 << (m - 1), (1 << (m - 1)) - 1)
            if allowed != (r in (0, 1, modulus - 1)):
                raise ValueError("antipodal residue equation failed")
            if not allowed:
                continue
            columns = list(range(1, modulus + 1)) * q
            if r == 1:
                columns.append(1)
            elif r == modulus - 1:
                columns.extend(range(1, modulus))
            weights = [sum(weight(c & w) % 2 for w in columns)
                       for c in range(1, modulus + 1)]
            if len(columns) != n or sum(Fraction(1, 4) ** k for k in weights) != bound(
                    n, m, Fraction(1, 4)):
                raise ValueError("simplex column construction failed")
            checked += 1
    return checked


def quantitative_bound(n, m, q):
    alphabet = 1 << m
    k, j = divmod(n * (alphabet // 2), alphabet - 1)
    delta = min(abs(j - s) for s in (0, alphabet - 1, alphabet // 2, alphabet // 2 - 1))
    return bound(n, m, q) + q ** k * (1 - q) ** 2 * delta / (2 * n)


def check_three_output_gap():
    n, m, rho = 2, 3, Fraction(1, 2)
    cap = 1 << m
    size = 1 << n
    rows = [[3 ** (n - weight(x ^ s)) for x in range(size)] for s in range(size)]
    best = None
    for table in product(range(cap), repeat=size):
        largest = 0
        for row in rows:
            bins = [0] * cap
            for value, mass in zip(table, row):
                bins[value] += mass
            largest = max(largest, sum(x * x for x in bins))
        best = largest if best is None else min(best, largest)
    optimum = Fraction(cap * best, (4 ** n) ** 2) - 1
    proposed = quantitative_bound(n, m, rho ** 2)
    if not bound(n, m, rho ** 2) < proposed <= optimum:
        raise ValueError("the strengthened lower bound failed the exhaustive case")
    if quantitative_bound(9, 3, rho ** 2) != Fraction(201, 32768):
        raise ValueError("the nine-input lower bound disagrees")
    print(f"4096 three-output maps at length two: certified gap, optimum {optimum}")


def main():
    for n, expected in ((1, 12), (2, 24), (3, 24)):
        optimum, count = full_two_output_replay(n, Fraction(1, 2))
        if count != expected:
            raise ValueError(f"unexpected number of minimizers for {n}")
        print(f"n={n}: all {4 ** (1 << n)} maps checked, optimum {optimum}, {count} minimizers")
    print(f"{verify_residues()} simplex constructions and all length residues passed")
    check_three_output_gap()
    for rho in (Fraction(1, 3), Fraction(2, 3)):
        for n in range(1, 4):
            optimum, _ = full_two_output_replay(n, rho)
            print(f"rho={rho}, n={n}: optimum {optimum}")
    print("BIAS_REPLAY_PASS: nine bias-length cases")

if __name__ == "__main__":
    main()
