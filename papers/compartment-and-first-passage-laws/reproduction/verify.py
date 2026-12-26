from fractions import Fraction as Q
from itertools import product
from math import prod


def require(condition, label):
    if not condition:
        raise SystemExit("FAIL " + label)


count = 0
for m in range(1, 5):
    for total in range(7):
        distributions = [d for d in product(range(total+1), repeat=m) if sum(d) == total]
        squares = [sum(x*x for x in d) for d in distributions]
        q, r = divmod(total, m)
        require(min(squares) == (m-r)*q*q+r*(q+1)**2 and max(squares) == total**2, "extrema")
        for d in distributions:
            for t in map(Q, ("1/10", "1", "4")):
                relative = (1+t)**(m+total)/prod(1+(1+x)*t for x in d)
                require((relative > 1) if total else (relative == 1), "Laplace comparison")
                count += 1
print(f"PASS integer_extrema=28 Laplace_witnesses={count}")
