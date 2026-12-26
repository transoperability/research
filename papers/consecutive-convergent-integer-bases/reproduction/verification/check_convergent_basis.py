from fractions import Fraction
from math import gcd


def quotients(numerator, denominator):
    while denominator:
        q, rem = divmod(numerator, denominator)
        yield q
        numerator, denominator = denominator, rem


def main():
    pairs = 0
    for p in range(1, 65):
        for q in range(1, 65):
            if gcd(p, q) != 1:
                continue
            a, b = 0, 1
            c, d = 1, 0
            for term in quotients(p, q):
                a, b, c, d = b, term * b + a, d, term * d + c
                det = a * d - b * c
                if abs(det) != 1:
                    raise ValueError((p, q, det))
                for x, y in ((3, 2), (-2, 5), (0, 1)):
                    u, v = det * (d * x - b * y), det * (a * y - c * x)
                    if (a * u + b * v, c * u + d * v) != (x, y):
                        raise ValueError((p, q, x, y))
                pairs += 1
            if Fraction(b, d) != Fraction(p, q):
                raise ValueError((p, q))
    print(f"CONVERGENT_BASIS_PASS pairs={pairs}")


if __name__ == "__main__":
    main()
