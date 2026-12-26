"""Standalone certificate consumer. Counts by item DP; no search/producer imports."""
import json, itertools, math, sys
from functools import cache
from collections import Counter
from pathlib import Path

def _need(ok):
    if not ok: raise ValueError("check failed")

def normal(n,d,pools):
    # Discard tautologies and redundant supersets, then reproduce a legal relabeling.
    hs=set(p for p in pools if p.bit_count()<=n-d)
    if 0 in hs:return (0,0,(0,))
    # Producer's order for equal-size pools uses set iteration on original input.
    hs=[p for p in sorted(set(pools),key=int.bit_count) if p in hs and not any(a!=p and a&p==a for a in hs)]
    labels=sorted(range(n),key=lambda i:sum((p>>i&1)<<j for j,p in enumerate(hs)))
    return n,d,tuple(sorted(sum((p>>i&1)<<j for j,i in enumerate(labels)) for p in hs))
@cache
def ways(n,d,H):
    dp={(0,0):1}
    for i in range(n):
        hit=sum((p>>i&1)<<j for j,p in enumerate(H))
        old=dp;dp=old.copy()
        for (k,s),z in old.items():
            if k<d:dp[k+1,s|hit]=dp.get((k+1,s|hit),0)+z
    return dp.get((d,(1<<len(H))-1),0)
def project(n,H,drop,discard):
    labels=[i for i in range(n) if not drop>>i&1]
    return [sum((p>>i&1)<<j for j,i in enumerate(labels)) for p in H if not discard(p)]
def validate(file):
    obj=json.loads(Path(file).read_text()); checked=[]
    permitted={(6,20,18),(7,21,20),(5,17,15),(6,18,17),(4,17,13),(4,16,12),(4,15,12),(3,14,10),(5,15,14),(4,12,11)}
    for rec in obj['nodes']:
        n,d,H,k=(rec['n'],rec['d'],tuple(rec['H']),rec['k'])
        if not (0<=d<=n<=23 and 0<=k<=17 and all(0<=p<1<<n for p in H)): raise ValueError('assertion failed')
        what=rec['kind'];size=ways(n,d,H)
        if not (size>=2): raise ValueError('assertion failed')
        def edge(index,state,time):
            if not (0<=index<len(checked) and checked[index]==(*state,time)): raise ValueError('assertion failed')
        if what=='count':_need(size>2**k)
        elif what=='G':_need(d==5 and n>=17 and len(H)==1 and H[0].bit_count()>=3 and k<14)
        elif what=='S7':_need(d==6 and n>=20 and len(H)==1 and H[0].bit_count()>=3 and k<17)
        elif what=='M':
            dd,nn,c=rec['source']
            if not (not H and (dd,nn,c) in permitted and d>=dd and n-d>=nn-dd and c>k): raise ValueError('assertion failed')
        elif what in ('bad','pair'):
            q=rec['q'];_need(0<q<1<<n and q.bit_count()==(1 if what=='bad' else 2))
            # Every unsatisfied pool is required entirely on the remaining coordinates.
            rest=project(n,H,q,lambda p:p&q==q)
            edge(rec['link'],normal(n-q.bit_count(),d-1,rest),k-(what=='pair'))
        else:
            if not (what=='all'): raise ValueError('assertion failed')
            groups={}
            for i in range(n):
                groups.setdefault(tuple(p>>i&1 for p in H),[]).append(i)
            edges={q:(side,index) for q,side,index in rec['edges']}
            if not (len(edges)==len(rec['edges'])): raise ValueError('assertion failed')
            for parts in itertools.product(*[[sum(1<<i for i in g[:j]) for j in range(len(g)+1)] for g in groups.values()]):
                q=sum(parts)
                negative=normal(n-q.bit_count(),d,project(n,H,q,lambda p:False)) if n-q.bit_count()>=d else None
                nz=ways(*negative) if negative else 0
                if nz==0 or nz==size:continue
                side,index=edges.pop(q)
                if not (side in (0,1)): raise ValueError('assertion failed')
                edge(index,normal(n,d,[*H,q]) if side else negative,k-1)
            if not (not edges): raise ValueError('assertion failed')
        checked.append((n,d,H,k))

    return checked
