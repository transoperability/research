import itertools, sys, time
from functools import lru_cache

def build(n):
    V=[frozenset(c) for c in itertools.combinations(range(n),4)]
    idx={s:i for i,s in enumerate(V)}
    Nb=[]
    for s in V:
        nb=[idx[frozenset(s-{a}|{b})] for a in s for b in range(n) if b not in s]
        Nb.append(([idx[s]]+nb))
    Nb=[list(dict.fromkeys(x)) for x in Nb]
    return V,Nb

def pathA(n,K,limit_nodes=2_000_000):
    """branch on lowest-index uncovered vertex, over its closed neighborhood"""
    V,Nb=build(n)
    N=len(V); allmask=(1<<N)-1
    cov=[0]*N
    for i in range(N):
        m=0
        for j in Nb[i]: m|=1<<j
        cov[i]=m
    nodes=[0]
    def dfs(covered,depth):
        nodes[0]+=1
        if nodes[0]>limit_nodes: raise RuntimeError("node limit")
        if covered==allmask: return []
        if depth==0: return None
        # lowest uncovered
        u=(~covered & allmask)
        v=(u & -u).bit_length()-1
        for f in Nb[v]:
            if cov[f] & ~covered == 0: continue
            r=dfs(covered|cov[f],depth-1)
            if r is not None: return [f]+r
        return None
    try:
        return dfs(0,K),nodes[0]
    except RuntimeError:
        return "LIMIT",nodes[0]

def pathB(n,K,limit_nodes=2_000_000):
    """different order: branch on the uncovered vertex with FEWEST usable covers, descending index ties"""
    V,Nb=build(n)
    N=len(V); allmask=(1<<N)-1
    cov=[]
    for i in range(N):
        m=0
        for j in Nb[i]: m|=1<<j
        cov.append(m)
    nodes=[0]
    def dfs(covered,depth):
        nodes[0]+=1
        if nodes[0]>limit_nodes: raise RuntimeError("node limit")
        if covered==allmask: return []
        if depth==0: return None
        best=None;bn=10**9
        un=[i for i in range(N) if not (covered>>i)&1]
        for v in un:
            cnt=sum(1 for f in Nb[v] if cov[f] & ~covered)
            if cnt<bn: bn=cnt;best=v
            if cnt==0: return None
        for f in sorted(Nb[best],reverse=True):
            if cov[f] & ~covered == 0: continue
            r=dfs(covered|cov[f],depth-1)
            if r is not None: return [f]+r
        return None
    try:
        return dfs(0,K),nodes[0]
    except RuntimeError:
        return "LIMIT",nodes[0]

for n in range(4,8):
    t0=time.time()
    # find min K: test k=1,2,... 
    res=None
    for K in range(1,12):
        a,na=pathA(n,K); b,nb=pathB(n,K)
        if (a=="LIMIT" or b=="LIMIT"): print(f"n={n} K={K}: LIMIT A={na} B={nb}"); break
        ok = (a is not None)
        if ok != (b is not None):
            print(f"n={n} K={K} MISMATCH A={a} B={b}")
        if ok:
            res=(K,a,V:=build(n)[0]); break
    if res:
        K,setv,V=res
        print(f"n={n}: gamma={K}  set={[tuple(sorted(V[i])) for i in setv]}  A nodes={na} B nodes={nb} t={round(time.time()-t0,2)}s")
