"""Exact uniform-transcript checks for the stop-loss lower bound."""

from fractions import Fraction
from itertools import combinations


def require(condition, label):
    if not condition:
        raise ValueError(label)


def radii(lengths):
    extended = (0, *lengths, 0)
    return [
        Fraction(b*(a+b)*(b+c), 4*(a+2*b+c))
        for a,b,c in zip(extended,extended[1:],extended[2:])
    ]


def bound(grid):
    lengths = [b-a for a,b in zip(grid,grid[1:])]
    integer_lengths = [int(h*12) for h in lengths]
    require(all(a == 12*b for a,b in zip(integer_lengths,lengths)), 'wrong grid')
    n = len(lengths)
    result = radii(integer_lengths)
    w = max(result) / 12**2
    require(w >= Fraction(1,4*(n+2)**2), ('uniform transcript radius',grid,w))
    slopes = [(a+b-2)/2 for a,b in zip(grid, grid[1:])]
    slopes = [-1, *slopes, 0]
    for i,h in enumerate(lengths,1):
        left = slopes[i] - slopes[i-1]
        right = slopes[i+1] - slopes[i]
        require(h*left*right/(2*(left+right)) == result[i-1]/12**2,
                ('independent slope formula',grid,i))
    return w


grid = [Fraction(i,12) for i in range(1,12)]
checked = 0
for i in range(len(grid)+1):
    for knots in combinations(grid,i):
        bound((Fraction(0),*knots,Fraction(1)))
        checked += 1
require(bound((Fraction(0),Fraction(1))) == Fraction(1,8), 'endpoint radius')
print(f'ADAPTIVE_LOWER_CHECK_PASS grids={checked}')
