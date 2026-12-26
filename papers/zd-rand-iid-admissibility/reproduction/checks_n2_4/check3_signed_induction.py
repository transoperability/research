# Independent value-level check of the i.i.d. induction for n = 2..4 (positive maxima),
# with the box result of the repair note sec.1-2 used for every sample whose maximum is <= 0.
# For target c = (-1^(N-1), z-multiset, B), weights w (P(z_j) ~ eps^w_j), cost(y) = sum counts_j w_j:
#  C1 cost(y) <  e, max(y) > 0      => key(interior(y)) < key(interior(c))   (induction hypothesis)
#  C2 cost(y) == e                  => counts(y) == counts(c)  (y in the c(k) family)
#  C3 cost(y) <= e, max(y)>0 unique => sorted(y) <= sorted(c(1)) entrywise  (waste => psi(c(1))=1, Lemmas 18,19)
#  C4 (for the case psi(c(1))=1) c(0) has max <= 0 (box) or key(interior(c(0))) < key(interior(c))
# key(S) = (len S, #distinct S, multiplicity of max S); interior = entries in (-1, max) when max > 0.
import os, sys; sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__)))
from fractions import Fraction as F
from itertools import combinations_with_replacement as mcomb
from zd import psi, wealth
def interior(y):
    M=max(y); return tuple(v for v in y if -1<v<M) if M>0 else None
def key(S): return (len(S),len(set(S)),S.count(max(S)) if S else 0)
NEW={():(),(1,):(1,),(2,):(1,),(3,):(1,),(1,1):(2,3),(2,1):(1,3),(1,2):(1,3),(1,1,1):(1,4,6)}
OLD={():(),(1,):(1,),(2,):(1,),(3,):(1,),(1,1):(2,3),(2,1):(1,10),(1,2):(3,4),(1,1,1):(1,10,15)}
B=F(3)
def value_sets(s):
    # every sign phase q (z_1..z_q <= 0 < z_{q+1}..), with and without an exact 0 at z_q
    neg=[F(-3,4),F(-1,2),F(-1,4)]; pos=[F(1,2),F(1),F(2)]
    out=[]
    for q in range(s+1):
        base=neg[3-q:]+pos[:s-q] if q<=3 else None
        out.append(tuple(base))
        if q>=1: out.append(tuple(neg[3-q:-1]+[F(0)]+pos[:s-q]) if q>=1 else None)
    return out
def run(W,label,numeric=False):
    viol=[]; rows=0; nnum=0
    for pat,w in W.items():
        s=len(pat); r=sum(pat)
        for zs in value_sets(s):
            zm=tuple(v for v,m in zip(zs,pat) for _ in range(m))
            e=sum(m*x for m,x in zip(pat,w))
            for n in range(r+1,5):
                N=n-r
                c1=tuple(sorted((F(-1),)*(N-1)+zm+(B,)))
                kc=key(interior(c1))
                c0=tuple(sorted((F(-1),)*N+zm))
                if max(c0)>0 and not key(interior(c0))<kc: viol.append(('C4',pat,zs,n))
                for y in mcomb((F(-1),)+zs+(B,),n):
                    rows+=1
                    cnt=tuple(y.count(v) for v in zs); cost=sum(a*x for a,x in zip(cnt,w))
                    M=max(y)
                    if cost<e and M>0 and not key(interior(y))<kc: viol.append(('C1',pat,zs,n,y))
                    if cost==e and cnt!=pat: viol.append(('C2',pat,zs,n,y))
                    if cost<=e and M>0 and y.count(M)==1 and not all(a<=b for a,b in zip(sorted(y),c1)):
                        viol.append(('C3',pat,zs,n,y))
                if numeric:
                    # direct ZD-rand check of the facts the proof takes from Lemmas 18-20
                    for alpha in (F(1,20),F(1,4),F(1,2),F(9,10)):
                        fam=[tuple(sorted((F(-1),)*(N-k)+zm+(B,)*k)) for k in range(N+1)]
                        ps=[psi(list(y),alpha) for y in fam]
                        for k in range(N):
                            if ps[k]>0 and ps[k+1]!=1: viol.append(('L20',pat,zs,n,alpha,k))
                        p1=ps[1]
                        for y in mcomb((F(-1),)+zs+(B,),n):
                            cnt=tuple(y.count(v) for v in zs); cost=sum(a*x for a,x in zip(cnt,w))
                            if cost<=e and alpha*wealth(list(y),alpha)>1 and p1!=1: viol.append(('waste',pat,zs,n,alpha,y))
                        nnum+=1
    print(label,'rows',rows,'violations',len(viol),'numeric families',nnum); 
    for v in viol[:6]: print('  ',v)
    return viol
run(NEW,'the repair note weights',numeric=True)
run(OLD,'Table-1 weights')
# earlier failures: y=(z1,z1,z1,z1), z1<=0 -> max<=0, so covered by the box (h=0 there)
print('earlier failure sample y=(z1,)*4 with z1<=0 has max<=0: in box [-1,b]^4 for every b>0 -> h(y)=0 by the repair note sec.2')
