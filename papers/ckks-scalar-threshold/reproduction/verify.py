from fractions import Fraction as Q


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)


def iterate(g, b, initial, steps, lam=Q(0)):
    e = initial
    for _ in range(steps):
        e = g*e + lam*e**2 + b
    return e


def polynomial(steps):
    coefficients = [Q(1)]
    for _ in range(steps):
        new = [Q(0)]*(2*len(coefficients))
        new[0] = Q(1, 2)
        for i, left in enumerate(coefficients):
            new[i] += 2*left
            for j, right in enumerate(coefficients):
                new[i+j+1] += left*right
        coefficients = new
    return coefficients


def horner(coefficients, value):
    result = Q(0)
    for c in reversed(coefficients):
        result = result*value+c
    return result


def main():
    for g in (1, 2, 3, 4):
        for n in (1, 5, 10, 20):
            require(iterate(g, Q(1,2), Q(1), n) == g**n + Q(1,2)*sum(g**j for j in range(n)),
                    "affine solution")
    for d in range(1, 7):
        require(iterate(2, Q(1), Q(1), d) == 2**(d+1)-1 and
                iterate(2, Q(1), Q(1), 2**d-1) == 2**(2**d)-1, "depth illustration")
    coefficients = polynomial(6)
    require(len(coefficients) == 64 and all(c > 0 for c in coefficients), "polynomial")
    l = coefficients[0]
    require(l == Q(191,2) and coefficients[1] == Q(17055,4), "first coefficient")
    rows = [(1,"223037500000","223038500000"), (3,"1523.805","1523.815"),
            (8,"1.19545","1.19555"), (12,"1.0109755","1.0109765"),
            (13,"1.0054685","1.0054695"), (20,"1.000035","1.000045")]
    for e, lower, upper in rows:
        lam = Q(1, 2**e)
        ratio = horner(coefficients,lam)/l
        require(ratio == iterate(2,Q(1,2),Q(1),6,lam)/l, "independent evaluation at " + str(e))
        require(Q(lower) < ratio < Q(upper), "printed interval at " + str(e))
    target = Q(101,100)
    require(1+coefficients[1]/(4096*l) > target, "analytic exclusion at 4096")
    require(horner(coefficients,Q(1,8192))/l < target, "acceptance at 8192")
    require(not horner(coefficients,Q(1,4096))/l < target, "off-by-one negative control")
    require(iterate(2,Q(1,2),Q(1),6,Q(0))/l == 1, "zero-parameter control")
    print("CKKS_SCALAR_PASS degree=63 affine=16 depths=6 rounding_intervals=6 threshold=8192 controls=2/2")


if __name__ == "__main__":
    main()
