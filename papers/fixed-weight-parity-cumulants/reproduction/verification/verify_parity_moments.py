"""Compare parity moments from enumeration, a recurrence and binomial counts."""

from fractions import Fraction as F
from itertools import combinations
from math import comb


def require(condition, case):
    if not condition:
        raise ValueError(case)


def direct(n,w,d):
    if d>n:
        raise ValueError(d)
    return F(sum((-1)**j*comb(d,j)*comb(n-d,w-j)
                 for j in range(max(0,w-n+d),min(w,d)+1)),comb(n,w))


def recurrence(n,w,d):
    b=[F(1),F(n-2*w,n)]
    for j in range(1,d):
        b.append(((n-2*w)*b[-1]-j*b[-2])/(n-j))
    return b


checks=0
for n,w in ((7,2),(11,3),(12,5)):
    states=[sum(1<<i for i in r) for r in combinations(range(n),w)]
    rec=recurrence(n,w,n)
    for d in range(n+1):
        inside=(1<<d)-1
        exact=F(sum(1-2*((state&inside).bit_count()%2) for state in states),len(states))
        require(exact==direct(n,w,d)==rec[d],(n,w,d))
        checks+=1

for n,w,d in ((17669,67,76),(35851,101,114),(57637,132,150)):
    rec=recurrence(n,w,4*d)
    for j in (d,2*d-2,2*d,3*d,4*d):
        require(direct(n,w,j)==rec[j],(n,w,j))
        checks+=1

print(f'VERIFIED_FIXED_WEIGHT_PARITY checks={checks}')
