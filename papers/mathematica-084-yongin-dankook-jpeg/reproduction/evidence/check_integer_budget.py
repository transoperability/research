"""Independently test the floor/ceiling rule and harmonic tie switch."""
from fractions import Fraction as Q

checks=0
ties=0
for n0 in map(Q,(1,2,4,9)):
    for lower in (Q(1,10),Q(1,3),Q(1,2),Q(1)):
        lo=-(-n0.numerator//n0.denominator)
        hi=int(n0/lower)
        for j in range(1,30):
            target=Q(j,20)
            lam=Q(1,4)
            alpha=2*lam*(1-target)
            if hi<lo or alpha<0:
                continue
            def value(n):
                r=n0/n
                return alpha*r+lam*(1-r)**2
            allowed=range(lo,hi+1)
            best=min(map(value,allowed))
            observed={n for n in allowed if value(n)==best}
            point=n0/target
            clamped=max(lo,min(hi,point))
            a=clamped.numerator//clamped.denominator if isinstance(clamped,Q) else clamped
            b=-(-clamped.numerator//clamped.denominator) if isinstance(clamped,Q) else clamped
            harmonic=Q(2*a*b,a+b)
            expected={a} if clamped<harmonic else ({b} if clamped>harmonic else {a,b})
            if observed!=expected:
                raise ValueError((n0,lower,target,observed,expected))
            checks+=1
            ties+=len(observed)==2
if checks==0 or ties==0:
    raise ValueError("missing test coverage")
print(f"Exact integer-budget floor/ceiling census: {checks} cases, {ties} ties")
samples=(
    (Q(1,5),Q(1,4),Q(30),50,Q(4,25)),
    (Q(1,5),Q(1,4),Q(10),16,Q(41,256)),
    (Q(1,5),Q(1,4),Q(10),17,Q(185,1156)),
    (Q(3,10),Q(1,2),Q(1),1,Q(3,10)),
    (Q(3,10),Q(1,2),Q(1),2,Q(11,40)),
)
for alpha,lam,n0,n,want in samples:
    r=n0/n
    found=alpha*r+lam*(1-r)**2
    if found!=want:
        raise ValueError("mismatching integer example")
print(f"Exact values in worked integer examples: {len(samples)}")
