"""Endpoint table and log-concavity checks for paving constants R(d,t)."""
import sys
if sys.argv[1:] not in ([], ["--negative"]): raise SystemExit(2)
NEGATIVE = sys.argv[1:] == ["--negative"]
from fractions import Fraction as Q
from math import factorial as f
def R(d,t):return Q(f(d)**t,(d*f(t-1))**d*(d-1)**(d-t))
bad=[];n=0
for d in range(4,81):
    z=Q(d-2,d) if 7<=d<=10 else Q(1)
    x=[]
    for t in range(3,d):
        if R(d,t)<1:bad.append((d,t))
        x.append(R(d,t)/z**(d-2*t))
        n+=1
    if not (min(x)>=(2 if NEGATIVE else 1)): raise RuntimeError('check failed: min(x) lower bound')
    if not (all(b*b>=a*c for a,b,c in zip(x,x[1:],x[2:]))): raise RuntimeError('check failed at line 13')
    if d<=14:print(d,int(1000*x[0]),int(1000*x[-1]))
    y=Q((d+1)**2,2*d)*Q(d,d+1)**d*Q(d-1,d)**(d-3)
    if not (R(d+1,3)==R(d,3)*y): raise RuntimeError('check failed at line 16')
    if d>=14:
        if not (Q((d+1)**2,2*d)>Q(11,4)**2): raise RuntimeError('check failed at line 17')
print('uncorrected failures',bad)
if not (bad==[(d,3) for d in range(7,11)]): raise RuntimeError('check failed at line 19')
print('corrected comparisons',n)
