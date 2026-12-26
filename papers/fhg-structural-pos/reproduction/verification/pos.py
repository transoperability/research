# reviewer independent check (sharp-thresholds companion claim "PoS = 1 for max degree <= 2"), symmetric unweighted fractional hedonic game:
# u_i(C) = |N(i) ∩ C| / |C|. Nash stable: no agent strictly gains by moving to another coalition or to a new singleton.
# PoS = 1 iff some welfare-maximising partition is Nash stable. Exact rationals, all set partitions.
from fractions import Fraction as F
def parts(n):
    def rec(i,bl):
        if i==n: yield [list(b) for b in bl]; return
        for b in bl:
            b.append(i); yield from rec(i+1,bl); b.pop()
        bl.append([i]); yield from rec(i+1,bl); bl.pop()
    yield from rec(0,[])
def check(n,E):
    N=[set() for _ in range(n)]
    for a,b in E: N[a].add(b); N[b].add(a)
    best=None; stable_best=False
    for p in parts(n):
        w=sum(F(len(N[i]&set(C)),len(C)) for C in p for i in C)
        def ns():
            for C in p:
                for i in C:
                    u=F(len(N[i]&set(C)),len(C))
                    for D in p:
                        if D is C: continue
                        if F(len(N[i]&set(D)),len(D)+1)>u: return False
                    if len(C)>1 and u<0: return False
            return True
        if best is None or w>best: best=w; stable_best=ns()
        elif w==best and not stable_best: stable_best=ns()
    return best,stable_best
bad=[]
for n in range(2,10):
    for name,E in (('P',[(i,i+1) for i in range(n-1)]),('C',[(i,(i+1)%n) for i in range(n)] if n>=3 else None)):
        if E is None: continue
        b,s=check(n,E)
        if not s: bad.append((name,n))
print('paths and cycles n<=9 checked; PoS>1 cases:',bad)
