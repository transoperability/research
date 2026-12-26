# Exact binary branch numbers d(A)=min_{x!=0} wt(x)+wt(Ax) and d(A^T) for circ(2,3,1,1) over GF(2^m).
# Wang et al. Lemma 1 uses only d >= s+1 = 5 (block MDS). 12-05.
import itertools, sys
from mini import matrix
def par(v): return bin(v).count('1')&1
def d_of(rows, n, maxw):
    best=None; arg=None
    for w in range(1, maxw+1):
        for S in itertools.combinations(range(n), w):
            x=sum(1<<i for i in S)
            t=w+sum(par(r&x) for r in rows)
            if best is None or t<best: best,arg=t,x
        if best is not None and best<=w+1: break   # larger input weight cannot go lower
    return best,arg
for m in map(int, sys.argv[1:]):
    R=matrix(m); n=4*m
    RT=[sum(((R[u]>>v)&1)<<u for u in range(n)) for v in range(n)]   # rows of A^T
    full = n<=16
    for name,rows in (("A",R),("A^T",RT)):
        d,x=d_of(rows,n,n if full else 6)
        print(f"m={m} {name}: d_bin={d} (MDS guarantee 5)  witness x={x:#x} wt={bin(x).count('1')}  {'exhaustive' if full else 'wt(x)<=6, sufficient since d<=7'}")
