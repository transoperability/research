# Is circ(2,3,1,1) over GF(2^m) MDS? All square submatrices nonsingular over the field.
import itertools
P={3:0b1011,4:0b10011,8:0b100011011}
def mul(a,b,m):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>m: a^=P[m]
    return r
def det(M,m):
    M=[r[:] for r in M]; k=len(M); d=1
    for c in range(k):
        p=next((r for r in range(c,k) if M[r][c]),None)
        if p is None: return 0
        M[c],M[p]=M[p],M[c]; d=mul(d,M[c][c],m)
        inv=next(x for x in range(1,1<<m) if mul(x,M[c][c],m)==1)
        for r in range(c+1,k):
            f=mul(M[r][c],inv,m)
            if f: M[r]=[M[r][j]^mul(f,M[c][j],m) for j in range(k)]
    return d
for m in (3,4,8):
    C=[[ [2,3,1,1][(j-i)%4] for j in range(4)] for i in range(4)]
    bad=[(R,Cc) for k in range(1,5) for R in itertools.combinations(range(4),k) for Cc in itertools.combinations(range(4),k)
         if det([[C[r][c] for c in Cc] for r in R],m)==0]
    print(f"m={m}: MDS={not bad}  singular submatrices={len(bad)} {bad[:3]}")
