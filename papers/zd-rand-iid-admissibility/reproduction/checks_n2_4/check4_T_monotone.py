import os, sys; sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
from zd import poly, integ
from fractions import Fraction as F
from random import Random
def T(c):
    M=max(c)
    if M<=0: return F(1)
    j=c.index(M); P=poly(c[:j]+c[j+1:]); ng=integ(P,-1/M,F(0)); return ng/(ng+integ(P,F(0),F(1)))
R=Random(3); bad=0; tot=0
for _ in range(3000):
    n=R.randint(1,4); c=[F(R.randint(-8,24),8) for _ in range(n)]
    i=R.randrange(n); c2=list(c); c2[i]+=F(R.randint(1,16),8)
    tot+=1; bad+= T(c2)>T(c)
print('T nonincreasing in each payoff: violations',bad,'of',tot)
