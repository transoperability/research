# Wang Thm 1 with s+1 replaced by the binary branch number D=D(A); valid if D(A^T)>=5 (Lemma 2 exclusions).
import math, itertools
from mini import matrix
def par(v): return bin(v).count('1')&1
def D(rows,n):
    best=99
    for w in range(1,n+1):
        if w+1>=best: break
        for S in itertools.combinations(range(n),w):
            x=sum(1<<i for i in S); best=min(best,w+sum(par(r&x) for r in rows))
    return best
known={2:"exact 14 (DRAT)",3:"15..32",4:"best known 42, Wang joint 31",8:"Jean 88, Wang joint 60"}
for m in (2,3,4,8):
    R=matrix(m); n=4*m; RT=[sum(((R[u]>>v)&1)<<u for u in range(n)) for v in range(n)]
    dA,dT=D(R,n),D(RT,n)
    ok=dT>=5
    lb=math.ceil((2*dA-1)*n/dA) if ok else None
    print(f"m={m} n={n} D(A)={dA} D(A^T)={dT} applies={ok} bound={lb} (D=5 version {math.ceil(9*n/5)})  vs {known[m]}")
