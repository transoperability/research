# Independent check: the signed independence polynomial of K_{r,q-r} used in Theorem 3,
# mu(z) = sum over independent sets S of (-z)^|S| = (1-z)^(q-r) + (1-z)^r - 1, against brute force over all vertex subsets,
# and qcap = 1/(smallest positive root) computed by exact bisection on rationals.
from itertools import combinations
from fractions import Fraction as F
def brute(a,b,z):
    V=[('L',i) for i in range(a)]+[('R',j) for j in range(b)]; s=F(0)
    for k in range(len(V)+1):
        for S in combinations(V,k):
            if {x[0] for x in S}<= {'L'} or {x[0] for x in S}<={'R'}: s+=(-z)**k
    return s
bad=0
for q in range(2,11):
    for r in range(1,q):
        for z in (F(1,7),F(2,5),F(3,4)):
            if brute(r,q-r,z)!=(1-z)**(q-r)+(1-z)**r-1: bad+=1
def root(r,b):
    f=lambda z:(1-z)**b+(1-z)**r-1; lo,hi=F(0),F(1)
    for _ in range(60):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    return float(1/lo)
print('formula mismatches:',bad,'| qcap K_{r,q-r} q=20:',[round(root(r,20-r),6) for r in range(1,11)])
