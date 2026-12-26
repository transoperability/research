"""Exact arithmetic replay for the centered moment and kernel overlap bounds."""
from fractions import Fraction as F
from itertools import product


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def moment(row, power):
    return sum(x**power for x in row)


def coefficient(u, d):
    return 10*u**3 + 10*u**2*d + 5*u*d**2 + d**3


def probability_rows(size, denominator):
    for nums in product(range(denominator+1), repeat=size):
        if sum(nums) == denominator:
            yield tuple(F(n, denominator) for n in nums)


def main():
    row_count = overlap_count = narrow_count = 0
    for n in range(2, 5):
        rows = list(probability_rows(n, 5))
        u = F(1, n)
        for p in rows:
            d = tuple(x-u for x in p)
            e5 = moment(p, 5)
            check(e5 == u**4 + sum(x*x*coefficient(u,x) for x in d), "binomial identity")
            m = max(p)
            if m < 2*u:
                narrow_count += 1
            check(e5 <= u**4 + coefficient(u,m-u)*(moment(p,2)-u), "centered bound")
            check(e5 <= m**3*moment(p,2), "pointwise cap bound")
            row_count += 1
            for q in rows:
                overlap = sum(x*y for x,y in zip(p,q))
                check(overlap**5 <= n**3*e5*moment(q,5), "powered composition bound")
                overlap_count += 1
        uniform_moment = n*u**5
        check(u**5 == n**3*uniform_moment**2, "sharp support factor")
        check(u**5 > uniform_moment**2, "support-free negative control")
    check(narrow_count > 0, "small-cap cases missing")
    print(f"MOMENT_KERNEL_BOUNDS_PASS rows={row_count} overlaps={overlap_count} small_caps={narrow_count}")


if __name__ == "__main__":
    main()
