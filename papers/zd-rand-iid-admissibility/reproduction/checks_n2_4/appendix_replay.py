from fractions import Fraction as F
from itertools import combinations_with_replacement as multi, product, combinations
from math import prod, factorial
from random import Random


def ck(ok, label):
    if not ok: raise ArithmeticError(label)


def integral(xs,a,b):
    c=[F(1)]
    for x in xs:
        z=[F(0)]*(len(c)+1)
        for j,v in enumerate(c):
            z[j]+=v; z[j+1]+=v*x
        c=z
    return sum((v*(b**(j+1)-a**(j+1))/(j+1) for j,v in enumerate(c)),F(0))


def bet(xs,alpha):
    a=integral(xs,F(0),F(1))
    M=max(xs,default=F(-1))
    return min(a,(1/alpha-1)*integral(xs,-1/M,F(0))) if M>0 else a


def wealth(xs,alpha):
    return 1+sum(x*bet(xs[:i]+xs[i+1:],alpha) for i,x in enumerate(xs))


count=faces=outside=0
for n in range(1,7):
    for b in (F(1,5),F(1),F(3,2)):
        edge=(1+b)**(-n)
        for alpha in (edge,edge/2):
            for xs in multi((-F(1),-F(1,2),F(0),b/2,b),n):
                W=wealth(xs,alpha); p=prod(1+x for x in xs)
                ck(W==p and 0<=alpha*W<=1,('box',xs,alpha))
                if -1 in xs:
                    ck(W==0,'face'); faces+=1
                count+=1
        a=(1+edge)/2; xs=(b,)*n
        ck(min(1,a*wealth(xs,a))<a*prod(1+x for x in xs),'outside')
        outside+=1
print('box',count,'zero faces',faces,'outside controls',outside)


# Finite probes: polynomial extrapolation of H_k, followed by indexed polarization.
rng=Random(175)
def H(k,law,vals):
    weights={}
    for x,w in law: weights[x]=weights.get(x,F(0))+w
    result=F(0)
    for z in multi(sorted(weights),k):
        mult=factorial(k)
        for x in set(z): mult//=factorial(z.count(x))
        result+=mult*prod(weights[x] for x in z)*vals[z]
    return result
def evalat1(ts,ys):
    return sum(y*prod((1-v)/(t-v) for v in ts if v!=t) for t,y in zip(ts,ys))
pcount=0
grid=(-F(1,2),F(0),F(1,2),F(1))
b=F(1)
for k in range(1,6):
    h={z:F(rng.randint(-9,9),11) for z in multi(grid,k)}
    ts=[F(j,4*(k+1)) for j in range(k+1)]
    for z in multi(grid,k):
        rhs=F(0)
        for m in range(1,k+1):
            for ix in combinations(range(k),m):
                R=[(z[i],F(1,m)) for i in ix]
                ys=[]
                for t in ts:
                    Q=[(b,1-t)]+[(x,t*w) for x,w in R]
                    ck(sum(x*w for x,w in Q)>0,'probe mean')
                    ys.append(H(k,Q,h))
                v=evalat1(ts,ys)
                ck(v==H(k,R,h),'interpolation')
                rhs+=(-1)**(k-m)*m**k*v
        ck(rhs==factorial(k)*h[z],('polarization',z))
        pcount+=1
print('finite probe exact tuples',pcount)


def key(z):
    return len(z),len(set(z)),z.count(max(z)) if z else 0
W={():(),(1,):(1,), (2,):(1,), (1,1):(2,3),
   (3,):(1,), (2,1):(1,10), (1,2):(3,4), (1,1,1):(1,10,15)}
# Independent precomputation of constraints; enumerate all signed phases incl actual zero.
def constraints(pat,n):
    s=len(pat); B=s+1
    z=tuple(i for i,m in enumerate(pat,1) for _ in range(m))
    c=(0,)*(n-1-len(z))+z+(B,)
    out=[]
    for y in multi(range(B+1),n):
        counts=tuple(y.count(i) for i in range(1,B))
        for q in range(s+1):
            pos=y[-1]>q
            iy=tuple(i for i in y if 0<i<y[-1]) if pos else ()
            badcheap=pos and key(iy)>=key(z)
            badtie=counts!=pat
            badwaste=pos and y.count(y[-1])==1 and any(a>b for a,b in zip(y,c))
            out.append((counts,badcheap,badtie,badwaste))
    return out
def ok(pat,w,rows):
    e=sum(a*b for a,b in zip(pat,w))
    for counts,bc,bt,bw in rows:
        v=sum(a*b for a,b in zip(counts,w))
        if (v<e and bc) or (v==e and bt) or (v<=e and bw): return False
    return True
total=0
for pat,w in W.items():
    rows=[r for n in range(sum(pat)+1,5) for r in constraints(pat,n)]
    total+=len(rows)
    ck(ok(pat,w,rows),('original',pat))
    e=sum(a*b for a,b in zip(pat,w))
    cand=sorted(product(range(1,e+1),repeat=len(pat)),key=lambda v:(sum(a*b for a,b in zip(pat,v)),v))
    v=next(v for v in cand if ok(pat,v,rows))
    print('weights',pat,w,e,'->',v,sum(a*b for a,b in zip(pat,v)))
print('signed rows',total)


