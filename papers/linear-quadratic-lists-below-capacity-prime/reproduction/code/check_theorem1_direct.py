# direct independent check of Theorem 1: codewords g_a = X^{ct} - prod_{u in U_c}(X - f_a(u)), deg < k, distinct, agreement ct
import sys
def prim(p):
    fs=[d for d in range(2,p) if (p-1)%d==0 and all(d%e for e in range(2,d))]
    return next(g for g in range(2,p) if all(pow(g,(p-1)//d,p)!=1 for d in fs))
def polymul(a,b,p):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%p
    return r
def run(q,p,m,c):
    assert (p-1)%m==0; t=(p-1)//m; assert (t+1)%q==0; r1=(t+1)//q; k=c*t-r1+1
    g=prim(p); U=[pow(g,j,p)*pow(g,m*i,p)%p for j in range(c) for i in range(t)]; assert len(set(U))==c*t
    words=set(); maxdeg=-1
    for a in range(p):
        roots=[(pow(u+a,q,p)-pow(a,q,p))%p for u in U]; assert len(set(roots))==c*t
        Q=[1]
        for r_ in roots: Q=polymul(Q,[(-r_)%p,1],p)   # coefficients low->high
        G=[(-x)%p for x in Q]; G[c*t]=(G[c*t]+1)%p
        d=max([i for i,x in enumerate(G) if x],default=-1); maxdeg=max(maxdeg,d)
        w=tuple(sum(G[i]*pow(al,i,p) for i in range(len(G)))%p for al in range(p))
        agree=sum(w[al]==pow(al,c*t,p) for al in range(p)); assert agree==c*t,(a,agree)
        words.add(w)
    print(f"q={q} p={p} m={m} c={c} t={t} k={k} R={k}/{p}={k/p:.4f} maxdeg={maxdeg} (<k: {maxdeg<k}) distinct={len(words)} agree={c*t} gap=(r1-1)/p={(r1-1)}/{p}")
for args in [(3,89,6,5),(5,73,3,2),(5,97,4,3),(3,41,5,3),(7,71,5,4)]:
    q,p,m,c=args
    if (p-1)%m or ((p-1)//m+1)%q: print("skip",args,"(not p = 1-m mod qm)"); continue
    run(*args)
