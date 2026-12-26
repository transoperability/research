"""Finite exact positive controls for the modulus inequalities in TYPE_A_PROOF.md."""
from math import gcd


def prime(x):
    return x >= 2 and all(x % d for d in range(2, x) if d * d <= x)


count = [0, 0]
for p in filter(prime, range(2, 32)):
    for f in range(1, 6):
        q = p**f
        for n in range(3, 19):
            if (n, q) != (3, 4):
                N = ((q**n - 1) // (q - 1)) // gcd(n, q - 1)
                quotient = {pow(q, j, N) for j in range(n)}
                survivors = [(k, b) for k in range(f) for b in (0, 1)
                             if ((-1)**b * pow(p, k, N)) % N in quotient]
                if survivors != [(0, 0)]:
                    raise ValueError(("PSL", n, q, N, survivors))
                count[0] += 1
            if (n, q) != (3, 2):
                m = n if n % 2 else n - 1
                M = (q**m + 1) // (q + 1) if n == m else q**m + 1
                N = M // gcd(n, q + 1)
                quotient = {pow(-q, j, N) for j in range(m)}
                survivors = [k for k in range(2*f) if pow(p, k, N) in quotient]
                if survivors != [0] or (N - 1)**3 <= q**m:
                    raise ValueError(("PSU", n, q, N, survivors))
                count[1] += 1
print(f"TYPE A ARITHMETIC PASS PSL={count[0]} PSU={count[1]}")
