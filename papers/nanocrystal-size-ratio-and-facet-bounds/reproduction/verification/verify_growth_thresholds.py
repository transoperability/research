#!/usr/bin/env python3
from fractions import Fraction
from itertools import combinations


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check_pair(x, y):
    q = x*x + x*y + y*y
    c_abs = Fraction(x*y, x+y)
    c_rel = Fraction(x*y*(x+y), q)
    c = (c_abs + c_rel) / 2
    require(0 < c_abs < c_rel < x < y, (x, y, "threshold order"))
    require(x - c_rel == Fraction(x**3, q), (x, y, "growth"))
    mean_gap = Fraction(x+y, 2) - c_rel
    require(mean_gap == Fraction((x+y)*(x*x-x*y+y*y), 2*q), (x, y, "mean"))
    v_x = (1 - c/x) / x
    v_y = (1 - c/y) / y
    gap = v_y-v_x
    ratio = v_y/x - v_x*y/x**2
    require(gap == Fraction(y-x, x*x*y*y)*((x+y)*c-x*y), (x, y, "gap derivative"))
    require(ratio == Fraction(y-x, x**4*y*y)*(q*c-x*y*(x+y)), (x, y, "ratio derivative"))
    require(0 < v_x < v_y and gap > 0 > ratio, (x, y, "opposite spread changes"))
    return mean_gap, c, gap, ratio


pairs = list(combinations(range(2, 9), 2))
for x, y in pairs:
    check_pair(x, y)
require(len(pairs) == 21 and pairs[-1] == (7, 8), "missing pairs")
example = check_pair(2, 3)
require(example == (Fraction(35, 38), Fraction(132, 95), Fraction(1, 38), Fraction(-1, 40)),
        "incorrect (2, 3) example")
print("GROWTH_THRESHOLDS_PASS pairs=21/21 mean_gap=35/38 c=132/95 gap_prime=1/38 ratio_prime=-1/40")
