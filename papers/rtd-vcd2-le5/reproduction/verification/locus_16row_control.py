"""16-row control re-check: A={0^4} x P, B_i={e_i} x (P minus p_i)."""
import itertools
P=sorted({r for r in itertools.product((0,1),repeat=3) if r[0]^r[1]^r[2]==1})
pats=list(itertools.product((0,1),repeat=2)); pairs=[(0,1),(0,2),(1,2)]
A={(0,0,0,0)+t for t in P}
B=set()
for i,t in enumerate(P):
    for s in P:
        if s!=t:
            e=[0,0,0,0]; e[i]=1
            B.add(tuple(e)+s)
C=A|B
print("|A|,%d |B|,%d |C|,%d  A&B,%d"%(len(A),len(B),len(C),len(A&B)))
def proj(r,e): return (r[4+pairs[e][0]], r[4+pairs[e][1]])
ok=0
for i,t in enumerate(P):
    Bi={r for r in C if sum(r[:4])==1 and r[i]==1}
    for e in range(3):
        need={p for p in pats if p!=(t[pairs[e][0]],t[pairs[e][1]])}
        if {proj(r,e) for r in Bi}==need: ok+=1
print("opposite-side realisations:",ok,"/12")
def vcdim(X,n=7):
    for k in range(n,0,-1):
        for S in itertools.combinations(range(n),k):
            if len({tuple(r[j] for j in S) for r in X})==2**k: return k
    return 0
print("VCdim(C) =",vcdim(C)," |C| =",len(C))
print("A realises 4 patterns on every pair:",all(len({proj(r,e) for r in A})==4 for e in range(3)))
print("A patterns all odd parity, 000 absent:", all(r[4]^r[5]^r[6]==1 for r in A))
