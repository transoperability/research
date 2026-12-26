"""ZD-rand from Orabona arXiv:2612.40567v1 eq.(17), Prop. 8, a=1. Exact Fractions. Written for this check."""
from fractions import Fraction as F
def poly(vals):
    p=[F(1)]
    for v in vals:
        q=[F(0)]*(len(p)+1)
        for k,x in enumerate(p): q[k]+=x; q[k+1]+=x*v
        p=q
    return p
def integ(p,lo,hi):
    return sum(c*(hi**(k+1)-lo**(k+1))/(k+1) for k,c in enumerate(p))
def bets(c,alpha):
    out=[]
    for i in range(len(c)):
        o=c[:i]+c[i+1:]; P=poly(o)
        xa=integ(P,F(0),F(1)); Mi=max(o) if o else F(-1)
        out.append(xa if Mi<=0 else min(xa,(1/alpha-1)*integ(P,-1/Mi,F(0))))
    return out
def wealth(c,alpha):
    c=[F(x) for x in c]; return 1+sum(ci*x for ci,x in zip(c,bets(c,F(alpha))))
def psi(c,alpha):
    return min(F(1),F(alpha)*wealth(c,alpha))
