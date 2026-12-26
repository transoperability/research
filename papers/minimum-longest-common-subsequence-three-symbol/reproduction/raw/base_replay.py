from itertools import permutations, product
P = list(permutations(range(3)))
def lcs(u,v):
    d=[0]*(len(u)+1)
    for c in v:
        p=0
        for i,a in enumerate(u,1):
            old=d[i]; d[i]=p+1 if a==c else max(d[i],d[i-1]); p=old
    return d[-1]
V=tuple((2+t-k-j)%3 for k in range(2) for t in range(3) for j in range(3))
for m in (4,5,6):
    U=(0,1,2)+(2,0,1)*(m-2)+(1,2,0)
    got=lcs(U,V)
    if got!=m+3: raise ValueError((m,got))
    print('exception',m,6,got)
for m,M,target in ((4,5,6),(5,9,10),(6,9,11)):
    cnt=maxstates=transitions=0
    for blocks in product(P,repeat=m-1):
        u=P[0]+sum(blocks,()); masks=[sum(1<<i for i,a in enumerate(u) if a==c) for c in range(3)]
        states={0}
        for k in range(M):
            new=set()
            for s in states:
                for p in P:
                    v=s
                    for c in p:
                        x=v|masks[c]; v=x&~(x-((v<<1)|1))
                    transitions+=1
                    if v.bit_count()<=target: new.add(v)
            states=new; maxstates=max(maxstates,len(states))
            if not states: break
        if states: raise ValueError(('counterexample',m,M,u,states))
        cnt+=1
    if cnt!=6**(m-1): raise ValueError('coverage')
    print('base',m,M,target,cnt,maxstates,transitions)
