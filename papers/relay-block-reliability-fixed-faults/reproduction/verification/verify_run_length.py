"""Exact initial-run-length checks, independent of the main verifier."""
from fractions import Fraction as F
from math import comb
from itertools import combinations,groupby
from collections import Counter
import sys

def need(c,msg):
    if not c: raise SystemExit(msg)

def pmf(a,b):
    def tail(k):return F(comb(a,k)+comb(b,k),comb(a+b,k))
    return {k:tail(k)-tail(k+1) for k in range(1,a+b)}

def main():
    unknown = [arg for arg in sys.argv[1:] if arg != '--negative-check']
    if unknown:
        print(f"ERROR: unrecognized argument(s): {' '.join(unknown)}", file=sys.stderr)
        raise SystemExit(2)
    pairs=0
    for n in range(4,22):
        for a in range(2,n//2+1):
            b=n-a; P,Q=pmf(a,b),pmf(a-1,b+1)
            for m,(x,y) in ((P,(a,b)),(Q,(a-1,b+1))):
                for k in m:
                    count=(comb(n-k-1,x-k) if x>=k else 0)+(comb(n-k-1,y-k) if y>=k else 0)
                    need(F(count,comb(n,x))==m[k],'prefix probability')
                need(sum(m.values())==1,'mass')
            need(all(sum(Q[i]-P[i] for i in P if i>=k)>=0 for k in P),'dominance')
            pairs+=1
    need(pairs==90,'pair count')
    C=Counter()
    for pos in combinations(range(1,6),2):
        s=['A' if i in pos else 'B' for i in range(1,6)]
        J=next(i for i,x in enumerate(s,1) if x!=s[0]); T=len(list(next(groupby(s))[1]))
        need(J==T+1,'index/run mismatch'); C[T]+=1
    need(C=={1:6,2:3,3:1},'example frequencies')
    P,Q=pmf(2,3),pmf(1,4)
    need(sum(abs(P[k]-Q[k]) for k in P)/2==F(3,10),'TV')
    need(sum(k*(Q[k]-P[k]) for k in P)==F(7,10),'duration')
    if '--negative-check' in sys.argv: raise SystemExit('AABBB has J=3 and T=2, not J=T')
    print('90 pairs; (2,3): 6,3,1; TV=3/10; duration=7/10; RUN_LENGTH_PASS')
if __name__=='__main__': main()
