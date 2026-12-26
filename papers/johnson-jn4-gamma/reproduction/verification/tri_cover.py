import itertools, random, sys, time
n=10
triples=list(itertools.combinations(range(n),3))
fours=list(itertools.combinations(range(n),4))
# four i contains triples: t in T
tid={t:i for i,t in enumerate(triples)}
f2t=[[tid[t] for t in itertools.combinations(f,3)] for f in fours]
# which four-sets does triple j cover
t2f=[[] for _ in triples]
for fi,ts in enumerate(f2t):
  for tj in ts: t2f[tj].append(fi)
def greedy(seed=0, rng=None):
    cov=[0]*len(fours); S=[]
    unc=set(range(len(fours)))
    while unc:
        best=None;bg=-1
        for j in range(len(triples)):
            if j in S: continue
            g=sum(1 for f in t2f[j] if cov[f]==0)
            if g>bg: bg=g;best=j
        if bg<=0: break
        S.append(best)
        for f in t2f[best]:
            cov[f]+=1
            unc.discard(f)
    return S,cov,unc
t0=time.time()
S,cov,unc=greedy()
print("greedy |S|=",len(S),"uncovered=",len(unc),"t=",round(time.time()-t0,2))
# local search: try to reduce |S| by removing one and re-greedy
best=len(S)+len(unc)
rng=random.Random(7)
for r in range(6):
    S2,rng2=None,None
    # randomized greedy
    cov=[0]*len(fours); S2=[]; unc=set(range(len(fours)))
    while unc:
        cands=[(sum(1 for f in t2f[j] if cov[f]==0), j) for j in range(len(triples)) if j not in S2]
        cands.sort(reverse=True)
        top=[c for c in cands[:3] if c[0]>0]
        if not top: break
        pick=rng.choice(top)[1]
        S2.append(pick)
        for f in t2f[pick]:
            cov[f]+=1; unc.discard(f)
    val=len(S2)+len(unc)
    if val<best: best=val; print("randomized round",r,"|S|=",len(S2),"unc",len(unc),"->",val)
    print("  round",r,"|S|=",len(S2),"unc",len(unc))
print("best objective(|S|+unc)=",best)
