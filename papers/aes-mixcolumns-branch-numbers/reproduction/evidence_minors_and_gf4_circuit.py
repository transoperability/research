# Verify the 69 AES minors and the 14-gate small-field circuit.
from itertools import combinations
def gmul(a,b,mod,m):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>m &1: a^=mod
    return r
def det(M,mod,m):  # Gaussian elimination over GF(2^m)
    M=[row[:] for row in M]; n=len(M); d=1
    def inv(a):
        for x in range(1,1<<m):
            if gmul(a,x,mod,m)==1: return x
    for c in range(n):
        p=next((r for r in range(c,n) if M[r][c]),None)
        if p is None: return 0
        M[c],M[p]=M[p],M[c]; d=gmul(d,M[c][c],mod,m); iv=inv(M[c][c])
        for r in range(c+1,n):
            f=gmul(M[r][c],iv,mod,m)
            M[r]=[M[r][j]^gmul(f,M[c][j],mod,m) for j in range(n)]
    return d
row=[2,3,1,1]; A=[[row[(j-i)%4] for j in range(4)] for i in range(4)]
cnt=zero=0
for k in range(1,5):
    for R in combinations(range(4),k):
        for Cc in combinations(range(4),k):
            cnt+=1; zero+= det([[A[r][c] for c in Cc] for r in R],0x11B,8)==0
print(f"AES circ(2,3,1,1) over GF(2^8): square minors {cnt}, zero {zero}")
if cnt != 69 or zero != 0:
    raise SystemExit("unexpected AES minor counts")
# binary matrix for m=2 (modulus t^2+t+1 = 0b111), bits constant-first, element j -> bits 2j,2j+1
m=2; mod=0b111
def binmat():
    Bm=[[0]*8 for _ in range(8)]
    for col in range(8):
        x=[0]*4; x[col//2]=1<<(col%2)
        y=[0]*4
        for i in range(4):
            for j in range(4): y[i]^=gmul(A[i][j],x[j],mod,m)
        for i in range(4):
            for b in range(2): Bm[2*i+b][col]=(y[i]>>b)&1
    return Bm
Bm=binmat()
pairs=[(3,6),(4,8),(1,9),(2,10),(5,10),(7,11),(6,13),(0,14),(12,15),(3,15),(5,17),(4,18),(13,19),(11,18)]
outs=[11,19,20,14,16,12,17,21]
ok=True
for col in range(8):
    v=[1 if k==col else 0 for k in range(8)]
    for a,b in pairs: v.append(v[a]^v[b])
    for r,o in enumerate(outs):
        ok &= v[o]==Bm[r][col]
print("GF(4) 14-gate circuit equals binary matrix of circ(2,3,1,1) in §1 bit order:", ok, "| gates:", len(pairs))
if not ok or len(pairs) != 14:
    raise SystemExit("the small-field circuit differs from the reference matrix")
