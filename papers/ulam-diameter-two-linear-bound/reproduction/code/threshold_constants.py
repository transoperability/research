"""Exact constants for the all-diameter threshold.  Standard library only.

I(d)     = constant of Proposition 4.1 of arXiv:2612.40620v1
I1, I2   = the same count with |F| = 2 for a non-aligning candidate set and
           |F| <= 2 min(r,r') for an aligning one
Theta    = 2^d (I + C),  C = sum_r M_r L_{d,r}
Theta_a  = 2^d (max(I1,I2) + C)
Theta_b  = 2^d max(I1, I2 + C)       (covering balls come only from aligning sets)
"""
import sys
from fractions import Fraction as Q
from math import comb, factorial as f, floor


def constants(d):
    I = I1 = I2 = Q(0)
    for j in range(1, d + 1):
        I += Q(2 * j * j * comb(d + j, j) * comb(d, j) * comb(2 * j, j), f(j))
        total = 0
        for t in range(j + 1):
            for p in range(j - t + 1):
                q = j - t - p
                r, s = t + p, t + q
                if r + s > d:
                    continue
                pairs = Q(f(d), f(r) * f(s) * f(d - r - s)) * Q(f(j), f(t) * f(p) * f(q))
                total += pairs
                w = pairs * Q(comb(2 * j, j), f(j - 1))
                I1 += 2 * w
                I2 += 2 * min(r, s) * w      # zero when r or s is zero
        if total != comb(d + j, j) * comb(d, j):
            print("FAILED: index-pair identity", d, j)
            sys.exit(1)
    C = sum(comb(d, r) * comb(d - r, r) * comb(2 * r, r)
            * Q(2 * r * (r + 1) + (d - r) * (2 * d + 1), f(r)) for r in range(d // 2 + 1))
    k = 2 ** d
    return I, I1, I2, C, k * (I + C), k * (max(I1, I2) + C), k * max(I1, I2 + C)


print("d  I  I1  I2  C  Theta  Theta_a  Theta_b  ratio(x1000)  first n for the maximum")
for d in range(2, 13):
    I, I1, I2, C, T, A, B = constants(d)
    if not (B < A < T or (B <= A < T)):
        print("FAILED: order", d)
        sys.exit(1)
    print(d, I, I1, I2, C, T, A, B, floor(1000 * T / B), floor(B) + comb(d, 2) + 1)
last = 0
for d in range(2, 121):
    B = constants(d)[6]
    if B + comb(d, 2) < min(4096 ** d, 2 ** 121 * d ** 3):
        if last not in (0, d - 1):
            print("range not an interval at", d)
        last = d
print("Theta_b + C(d,2) is below min(4096^d, 2^121 d^3) exactly for 2 <= d <=", last,
      "among d <= 120")
def first(pred):
    n = 5
    while not all(pred(m) for m in range(n, n + 400)):
        n += 1
    return n
for a, b in ((160, 204), (32, -26)):
    print("bound %dn%+d: below n(n-1) from n=%d, below (n-1)^2+1 from n=%d, below"
          " C(n,2)+35 from n=%d" % (a, b, first(lambda n: n * (n - 1) > a * n + b),
          first(lambda n: (n - 1) ** 2 + 1 > a * n + b),
          first(lambda n: n * (n - 1) // 2 + 35 > a * n + b)))
