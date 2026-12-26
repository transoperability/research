# Independent exact-rational (Fractions) failure probability check for the helper-bucket protocol.
# Fail = no candidate, no helper, or no bucket that is non-empty and has exactly one candidate with X=1.
from fractions import Fraction as F
from math import comb
def clog2(x): return (x-1).bit_length()
def pfail(n,c):
    ell=clog2(4*(c+1)*clog2(n)); L=2**ell
    tot=F(2,2**n)                                   # m=0 or m=n
    for m in range(1,n):
        h=n-m; p=F(1,2**clog2(m)); q=m*p*(1-p)**(m-1)
        dist=[F(0)]*(L+1); dist[0]=F(1)              # number of non-empty buckets after h helpers
        for _ in range(h):
            nd=[F(0)]*(L+1)
            for j,pr in enumerate(dist):
                if pr:
                    nd[j]+=pr*F(j,L)
                    if j<L: nd[j+1]+=pr*F(L-j,L)
            dist=nd
        pf=sum(pr*(1-q)**j for j,pr in enumerate(dist))
        tot+=F(comb(n,m),2**n)*pf
    return tot,5+ell
bad=0
for c in (1,2):
    for n in (8,16,32,64,96,128):
        p,T=pfail(n,c); b=F(7,4)/F(n)**(c+1)
        print(f"c={c} n={n:4d} rounds={T} Pfail={float(p):.3e} bound 7/4 n^-(c+1)={float(b):.3e} n^-c={float(F(1,n**c)):.3e} {'ok' if p<F(1,n**c) else 'OVER n^-c'}")
        bad+= p>=F(1,n**c)
print('violations of P<n^-c:',bad)
