"""Enumerate all rank-five incidence multisets with one to five indexed parts."""
import sys
if sys.argv[1:] not in ([], ["--negative"]): raise SystemExit(2)
NEGATIVE = sys.argv[1:] == ["--negative"]
from itertools import combinations,product
from collections import Counter
from math import prod
def covers():
 for m in range(1,6):
  for r in range(1,m+1):
   for J in multisets(range(32),m):
    if all(sum(bool(b&i) for b in J)==r for i in bits):yield J,m-r
from itertools import combinations_with_replacement as multisets
bits=[1<<i for i in range(5)]
sets=list(covers())
print('parts/excess',sorted(Counter((len(j),k) for j,k in sets).items()))
data=[]
for J,k in sets:
 pair=[]
 for i,j in combinations(bits,2):
  ell=sum(bool(b&i) and not b&j for b in J)
  if ell:pair.append((i,j,ell))
 data.append((J,k,pair))
def run(name,n,bases):
 B={frozenset(b) for b in bases}
 if not (all(any(b-{i}|{j} in B for j in a-b) for a in B for b in B for i in b-a)): raise RuntimeError('check failed at line 23')
 base=sorted(min(B,key=lambda b:tuple(sorted(b))))
 out=set(range(n))-set(base);cnt=Counter()
 for step in range(10):
  x=[1+(j+1)*(step+1)%13 for j in range(n)]
  if step==0:
   for j in out:x[j]=0
  if step in (1,2):
   for j in out:
    if j%2==step-1:x[j]=0
  if step>=5:
   for i in base[:step-4]:x[i]=0
  y=[frozenset(base[i] for i in range(5) if a>>i&1) for a in range(32)]
  f=[sum(prod(x[j] for j in b-s) for b in B if s<=b) for s in y]
  off={p:sum(1<<i for i,l in enumerate(base) if (set(base)-{l}|{p}) in B) for p in out if x[p]}
  info={}
  for i,j in combinations(bits,2):
   a=31-i-j;u=f[a];w=prod(x[l] for l in y[a])
   c=sum(x[p] for p,S in off.items() if S&i and S&j)
   delta=f[a+i]*f[a+j]-u
   if not (2*delta>=c*c and (delta==0)==(c==0)): raise RuntimeError('check failed at line 43')
   info[i,j]=(w,u,c,delta)
  for J,k,pairs in data:
   L=prod(f[b] for b in J)-f[0]**k
   if not (L>0 if NEGATIVE else L>=0): raise RuntimeError('check failed: L nonnegativity')
   ok=all(len({tuple(bool(b&i) for b in J) for i in bits if S&i})<=1 for S in off.values())
   if step<5:
    if not ((L==0)==ok): raise RuntimeError('check failed at line 50')
    cnt['positive equality' if ok else 'positive strict']+=1
   else:
    cnt['boundary']+=1
    if f[0] and L==0 and not ok:cnt['boundary extra equality']+=1
   if L==0 and ok and any(S.bit_count()>1 for S in off.values()) and pairs:cnt['nontrivial direct sum']+=1
   for i,j,ell in pairs:
    w,u,c,d=info[i,j]
    if not (L>=w**k*u**(k-ell)*((u+d)**ell-u**ell)): raise RuntimeError('check failed at line 58')
    if not (2*L>=ell*w**k*u**(k-1)*c*c): raise RuntimeError('check failed at line 59')
    cnt['pair checks']+=1
 print(name,len(B),sorted(cnt.items()),flush=True)
 return cnt
C=Counter()
C.update(run('uniform',8,combinations(range(8),5)))
C.update(run('parallel',8,product([0,5],[1,6],[2,7],[3],[4])))
C.update(run('two lines',(9),(a+b+(8,) for a in combinations(range(4),2) for b in combinations(range(4,8),2))))
L=[{2*i,2*i+1} for i in range(4)]
bad=[L[i]|L[j] for i,j in combinations(range(4),2) if (i,j)!=(2,3)]
C.update(run('Vamos plus coloop',9,(b+(8,) for b in combinations(range(8),4) if set(b) not in bad)))
C.update(run('Fano plus two coloops',9,((a,b,c,7,8) for a,b,c in combinations(range(7),3) if (a+1)^(b+1)^(c+1))))
C.update(run('sparse paving',9,(b for b in combinations(range(9),5) if sum(b)%9)))
print('total',len(data),sorted(C.items()))
