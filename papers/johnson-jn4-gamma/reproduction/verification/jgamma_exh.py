import itertools, sys, time
def build(n):
    V=[frozenset(c) for c in itertools.combinations(range(n),4)]
    idx={s:i for i,s in enumerate(V)}
    cov=[]
    for s in V:
        m=0
        for a in s:
            for b in range(n):
                if b not in s: m|=1<<idx[frozenset(s-{a}|{b})]
        m|=1<<idx[s]
        cov.append(m)
    return V,cov
EXPECT = {(6,2): None,
          (7,3): None,
          (7,4): [(0, 1, 2, 3), (0, 1, 2, 4), (0, 1, 2, 5), (3, 4, 5, 6)],
          (6,3): [(0, 1, 2, 3), (0, 1, 2, 4), (0, 3, 4, 5)]}
bad = 0
for (n,K) in [(6,2),(7,3),(7,4),(6,3)]:
    t0=time.time(); V,cov=build(n); N=len(V); allm=(1<<N)-1
    found=None; cnt=0
    for S in itertools.combinations(range(N),K):
        cnt+=1
        m=0
        for i in S: m|=cov[i]
        if m==allm:
            found=[tuple(sorted(V[i])) for i in S]; break
    print(f"n={n} K={K}: subsets checked={cnt}/{sum(1 for _ in [0])if False else ''} found={found} t={round(time.time()-t0,2)}s")
    if found != EXPECT[(n,K)]:
        bad += 1
        print(f"MISMATCH n={n} K={K}: expected {EXPECT[(n,K)]} got {found}")
if bad:
    print(f"JGAMMA_EXH_FAIL {bad}")
    sys.exit(1)
print("JGAMMA_EXH_PASS")
