# Section 2 of the repair note: algebraic steps, exact, for a random bounded symmetric h on a finite value set.
from fractions import Fraction as F
from itertools import product, combinations
from math import comb, factorial, prod
from random import Random
R=Random(7)
b=F(1,2)
V=[F(-1),F(-1,2),F(0),F(1,3),b]          # includes -1, 0 and b
n=4
hv={}
def h(t):
    k=tuple(sorted(t))
    if k not in hv: hv[k]=F(R.randint(-50,50),17)
    return hv[k]
def E(law,k,tail):   # E_{law^k} h(z_1..z_k, tail)
    s=F(0)
    for z in product(range(len(law)),repeat=k):
        s+=prod(law[i][1] for i in z)*h(tuple(law[i][0] for i in z)+tail)
    return s
def Hk(Q,k): return E(Q,k,(F(-1),)*(n-k))
ok=True
# (a) binomial decomposition of E_{P_p} h
Q=[(F(-1,2),F(1,4)),(F(1,3),F(1,4)),(b,F(1,2))]
for p in (F(1,5),F(2,3)):
    P=[(F(-1),1-p)]+[(x,p*w) for x,w in Q]
    lhs=E(P,n,())
    rhs=sum(comb(n,k)*p**k*(1-p)**(n-k)*Hk(Q,k) for k in range(n+1))
    ok&=lhs==rhs
print('(a) E_{P_p} h = sum_k C(n,k) p^k (1-p)^(n-k) H_k(Q):',ok)
# (b) H_k(Q_t) polynomial of degree <=k in t: Lagrange through k+1 nodes in [0,b/(1+b)) reproduces t=1, and t=2 (degree check)
def Qt(Rl,t): return [(b,1-t)]+[(x,t*w) for x,w in Rl]
def lag(ts,ys,x): return sum(y*prod((x-v)/(t-v) for v in ts if v!=t) for t,y in zip(ts,ys))
okb=True; nb=0
for k in range(0,n+1):
    for _ in range(4):
        Rl=[(R.choice(V[1:]),F(R.randint(1,5))) for _ in range(R.randint(1,3))]
        tot=sum(w for _,w in Rl); Rl=[(x,w/tot) for x,w in Rl]
        ts=[F(j,1)*b/(2*(k+1)*(1+b)) for j in range(k+1)]
        assert all(sum(x*w for x,w in Qt(Rl,t))>0 for t in ts)   # probe means positive
        ys=[Hk(Qt(Rl,t),k) for t in ts]
        okb&=lag(ts,ys,F(1))==Hk(Rl,k) and lag(ts,ys,F(2))==Hk(Qt(Rl,F(2)),k)
        nb+=1
print('(b) Lagrange extrapolation exact on',nb,'cases:',okb)
# (c) polarization: k! h(z,-1^(n-k)) = sum_{S nonempty} (-1)^(k-|S|) |S|^k H_k(R_S), R_S uniform on indices S
okc=True; nc=0
for k in range(1,n+1):
    for z in product(V[1:],repeat=k):          # values in (-1,b], includes 0 and repeats
        rhs=F(0)
        for m in range(1,k+1):
            for S in combinations(range(k),m):
                RS=[(z[i],F(1,m)) for i in S]
                rhs+=(-1)**(k-m)*m**k*Hk(RS,k)
        okc&= rhs==factorial(k)*h(z+(F(-1),)*(n-k)); nc+=1
print('(c) polarization exact on',nc,'tuples (zeros, repeats included):',okc)
