"""Exact finite checks for mass-aware centering and partitioned overlap."""
from fractions import Fraction as F
from itertools import product


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def moment(row, k):
    return sum(x**k for x in row)


def centered(row):
    p = sum(row)
    n = len(row)
    u = p/n
    M = max(row)-u
    dev = [x-u for x in row]
    R = lambda d: 10*u**3 + 10*u*u*d + 5*u*d*d + d**3
    check(sum(dev)==0, "actual-mass centering")
    check(moment(row,5)==p**5/n**4+sum(d*d*R(d) for d in dev), "centering identity")
    check(moment(row,5)<=p**5/n**4+R(M)*(moment(row,2)-p*p/n), "capped bound")


def overlap_power(x, y):
    return sum(a*b for a,b in zip(x,y))**5


def cap_power(x,y):
    return len(x)**3*moment(x,5)*moment(y,5)


def main():
    vals = [F(k,4) for k in range(5)]
    rows = list(product(vals,repeat=3))
    for row in rows:
        centered(row)
    pairs = 0
    for p in rows:
        for q in rows:
            for bounds in ((0,3),(0,2),(2,3)):
                a,b=bounds
                check(overlap_power(p[a:b],q[a:b])<=cap_power(p[a:b],q[a:b]), "block overlap")
                pairs += 1
    p=(F(1,4),F(1,4),F(1,2))
    q=(F(1,3),)*3
    check(overlap_power(p[:2],q[:2])==cap_power(p[:2],q[:2]), "first block sharp")
    check(overlap_power(p[2:],q[2:])==cap_power(p[2:],q[2:]), "second block sharp")
    check(overlap_power(p,q)<cap_power(p,q), "strict refinement example")
    u=F(1,2)
    check(sum(x-u for x in p[:2])<0, "upper mass is not exact centering")
    print(f"PARTITIONED_MOMENTS_PASS rows={len(rows)} block_checks={pairs} controls=2")


if __name__ == "__main__":
    main()
