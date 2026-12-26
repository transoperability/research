# Independent enumeration check: record composition distribution over alternating perms of S_{2n} (ASS §3) vs closed-form formula
import itertools, math
from collections import Counter
def E(k):  # Euler zigzag numbers via Entringer
    T=[[1]]
    for n in range(1,k+1):
        r=[0]
        for j in range(1,n+1): r.append(r[-1]+T[n-1][n-j])
        T.append(r)
    return T[k][k]
def alt(m):  # a1<a2>a3<... ? ASS example 7,2,5,4,8,... is a1>a2<a3>a4 : down-up
    for p in itertools.permutations(range(1,m+1)):
        if all((p[i]>p[i+1]) if i%2==0 else (p[i]<p[i+1]) for i in range(m-1)): yield p
def rc(p):
    b=p[0::2]; n=len(b); rec=[i+1 for i in range(n) if all(b[i]>b[j] for j in range(i))]
    rec.append(n+1); return tuple(rec[i+1]-rec[i] for i in range(len(rec)-1))
def formula(a):
    s=0;out=1
    for x in a:
        s+=x; out*=math.comb(2*s-1,2*x-1)*E(2*x-1)
    return out
for n in (2,3,4,5):
    C=Counter(rc(p) for p in alt(2*n)); tot=sum(C.values())
    bad=[(a,C[a],formula(a)) for a in C if C[a]!=formula(a)]
    allc=set()
    def comps(k):
        if k==0: yield (); return
        for i in range(1,k+1):
            for r in comps(k-i): yield (i,)+r
    miss=[a for a in comps(n) if formula(a)!=C.get(a,0)]
    print('n',n,'alt',tot,'E',E(2*n),'compositions',len(C),'mismatch',len(bad)+len(miss))
