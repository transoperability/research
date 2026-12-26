# Section 1 of the repair note: on [-1,b]^n with alpha(1+b)^n<=1, Wealth_max = prod(1+x_i), psi = alpha*prod.
import os, sys; sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
from zd import *
from random import Random
from math import prod
R=Random(20261226); cnt=0; fails=[]
for n in range(1,7):
    for b in (F(1,7),F(1,2),F(1),F(5,2)):
        edge=(1+b)**(-n)
        for alpha in (edge, edge*F(9,10), edge/3):
            for _ in range(60):
                # random rationals in [-1,b], with forced specials: -1, 0, b, repeats
                xs=[]
                for j in range(n):
                    r=R.random()
                    if r<0.12: xs.append(F(-1))
                    elif r<0.24: xs.append(F(0))
                    elif r<0.36: xs.append(b)
                    elif r<0.45 and xs: xs.append(xs[-1])
                    else: xs.append(F(-1)+(b+1)*F(R.randint(0,997),997))
                W=wealth(xs,alpha); p=prod(1+x for x in xs)
                if not (W==p and alpha*W<=1): fails.append((n,b,alpha,xs))
                # bet on every coordinate equals x_all (A_i), as claimed
                for i,(x) in enumerate(bets([F(v) for v in xs],alpha)):
                    o=xs[:i]+xs[i+1:]
                    if x!=integ(poly(o),F(0),F(1)): fails.append(('bet',n,b,xs,i))
                cnt+=1
        # sharpness: slightly larger b -> all-b sample wastes
        alpha=edge*F(11,10)
        xs=[b]*n
        if n>=2 and not (alpha*prod(1+x for x in xs)>1 and psi(xs,alpha)==1): fails.append(('sharp',n,b))
print('box samples',cnt,'failures',len(fails)); print(fails[:3])
