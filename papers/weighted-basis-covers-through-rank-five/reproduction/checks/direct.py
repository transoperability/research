"""Non-sparse paving examples and direct checks of each face inequality."""
import sys
if sys.argv[1:] not in ([], ["--negative"]): raise SystemExit(2)
NEGATIVE = sys.argv[1:] == ["--negative"]
from fractions import Fraction as Q
from itertools import combinations,permutations
from math import prod,factorial as fac,comb
from csv import DictReader
from pathlib import Path
tests=set()
rows=[]
with open(Path(__file__).resolve().parent / 'entry.csv', encoding='utf-8') as fh:
    for rec in DictReader(fh):
        parts=[]
        for x in rec['parts'].split():
            word,n=x.split('^')
            parts.extend([sum(1<<(ord(c)-97) for c in word)]*int(n))
        rows.append((parts,len(parts)-int(rec['r'])))
for perm in permutations(range(6)):
    tbl=[sum(1<<perm[i] for i in range(6) if s>>i&1) for s in range(64)]
    for parts,k in rows:tests.add((tuple(sorted(tbl[s] for s in parts)),k))
if not (len(tests)==22500): raise RuntimeError('check failed at line 18')
for parts,k in tests:
    if not (all(sum(not (p&(1<<i)) for p in parts)==k for i in range(6))): raise RuntimeError('check failed at line 20')
    if not (all(1<=p.bit_count()<=3 for p in parts)): raise RuntimeError('check failed at line 21')
def mask(S):return sum(1<<j for j in S)
def model(d):
    # All d-subsets outside listed hyperplanes are bases.
    # Grow the list in a deterministic order. Pairwise intersections at
    # most d-2 ensure that d-1 points determine at most one blocker.
    E=list(range(2*d+2));B=(1<<d)-1
    L=[mask(list(range(d,2*d))+[0,1]),mask(list(range(2,d))+[d,d+1,2*d])]
    if not (all(H&B!=B for H in L)): raise RuntimeError('check failed at line 29')
    for size in (d+1,d):
        for D in combinations(E,size):
            h=mask(D)
            if h&B!=B and all((h&G).bit_count()<=d-2 for G in L):L.append(h)
            if len(L)>=45:break
    if not (all((h&g).bit_count()<=d-2 for h,g in combinations(L,2))): raise RuntimeError('check failed at line 35')
    bases=[D for D in combinations(E,d) if all(u&H!=u for u in (mask(D),) for H in L)]
    return L,bases
def weights(d,case):
    n=2*d+2
    if case==0:return [1]*n
    if case==1:return [10**6 if d<=i<2*d else 1 for i in range(n)]
    if case==2:return [2**(n-i) for i in range(n)]
    if case==3:return [0 if i in (0,1,d+2,2*d) else 1+(i*i+3*i)%17 for i in range(n)]
    return [1+((i+3)*(case+2)**2+i**3)%29 for i in range(n)]
def evaluate(d,bases,w):
    v=[0]*(1<<d)
    for D in bases:
        u=mask(i for i in D if i<d)
        j=u
        while True:
            v[j]+=prod(w[i] for i in D if not (j>>i&1))
            if j==0:break
            j=(j-1)&u
    return v
counts=[0]*6
for d in range(4,9):
    L,bases=model(d)
    print('rank',d,'large hyperplanes',sum(h.bit_count()>d for h in L),'bases',len(bases))
    for case in range(6):
        w=weights(d,case)
        G=evaluate(d,bases,[0]*d+w[d:])
        e=[sum(prod(S) for S in combinations(w[d:],i)) for i in range(d+1)]
        if not (G[0]>0 and G[-1]==1): raise RuntimeError('check failed at line 63')
        if d==6:
            for values in [G,evaluate(d,bases,w)]:
                for parts,k in tests:
                    if not (prod(values[p] for p in parts)>=values[0]**k): raise RuntimeError('check failed at line 67')
                    counts[0]+=1
        q=[None]+[Q(i*e[i],e[i-1]) for i in range(1,d)]+[Q(d*G[0],e[d-1])]
        if not (all(q[i]>=q[i+1] for i in range(1,d))): raise RuntimeError('check failed at line 70')
        if not (prod(q[1:])==fac(d)*G[0]): raise RuntimeError('check failed at line 71')
        order=[];p=0
        for h in range(1,d+1):
            i=max((j for j in range(d) if not (p>>j&1)),key=lambda j:G[p+(1<<j)])
            p|=1<<i;order.append(i)
            if not (G[p]*(d-h+1)>=e[d-h]): raise RuntimeError('check failed at line 76')
            counts[1]+=1
        for j in range(1,(1<<d)-1):
            t=d-j.bit_count()
            a=j
            while True:
                if not (G[j]*e[d-a.bit_count()-1]>=G[a]*e[t-1]): raise RuntimeError('check failed at line 81')
                counts[2]+=1
                if not a:break
                a=(a-1)&j
            if t<3:continue
            h=next(h for h,x in enumerate(order) if not (j>>x&1))
            C=d if not h else (d-h)*(d-h+1)
            if not (G[j]*fac(t-1)*C>=prod(q[d-i] for i,b in enumerate(order) if not (j>>b&1))): raise RuntimeError('check failed at line 88')
            counts[3]+=1
        if d==6:
            for parts,k in tests:
                cost=1
                for j in parts:
                    h=next(h for h,x in enumerate(order) if not (j>>x&1))
                    cost*=fac(d-j.bit_count()-1)*(d if not h else (d-h)*(d-h+1))
                if not (cost<=fac(d)**k): raise RuntimeError('check failed at line 96')
                counts[4]+=1
# Check the truncated direct sum on all subsets and all separations.
d=6
B=63; W=16383^B
blocks=[mask([i,i+1,i+6,i+7]) for i in (0,2,4)]
def rank(a):
    return min(6,(a>>12).bit_count()+sum(min(2,(a&b).bit_count()) for b in blocks))
for a in range(1,16383):
    if not (rank(a)+rank(16383^a)-6>=min(a.bit_count(),14-a.bit_count(),2)): raise RuntimeError('check failed at line 105')
    if a&W==a:
        if not (rank(a)==min(6,a.bit_count())): raise RuntimeError('check failed at line 106')
bases=[D for D in combinations(range(14),6) if rank(mask(D))==6]
G=evaluate(d,bases,[0]*6+[1]*8)
if not (len(bases)==1476 and G[0]==28): raise RuntimeError('check failed at line 109')
for j in (3,12,48):
    if not (G[j]==15 and G[j]*comb(8,5)<G[0]*comb(8,3)): raise RuntimeError('check failed at line 111')
if not (G[0]**2>G[3]*G[12]*G[48] if NEGATIVE else G[0]**2<G[3]*G[12]*G[48]): raise RuntimeError('check failed: 74 inequality')
print('3-connected example: 16382 oriented proper cuts,',len(bases),'bases')
print('price step fails:',G[0]*comb(8,3),'>',G[3]*comb(8,5))
print('74 passes:',G[0]**2,'<',G[3]*G[12]*G[48])
print('direct, prefix, nested prices, part bounds, combined costs',*counts[:5])
