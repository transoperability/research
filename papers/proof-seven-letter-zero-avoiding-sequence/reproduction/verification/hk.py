# Independent check: Shallit A_7 (Postscript, arXiv:2612.10148v3 Sec 6) — exact shifted Hankel determinants, Bareiss.
def lam(j):
    while j%2==1: j//=2
    return (-1)**((j//2)%2)
def A(i):
    r,k=divmod(i,4);L=lam(r+1)
    t={(0,1):(169,169,117,32),(0,-1):(323,271,326,326),(1,1):(169,169,271,323),(1,-1):(323,271,117,23)}[(r%2,L)]
    return t[k]
def det(M):
    M=[row[:] for row in M];n=len(M);p=1;sg=1
    for k in range(n-1):
        if M[k][k]==0:
            for r in range(k+1,n):
                if M[r][k]!=0: M[k],M[r]=M[r],M[k];sg=-sg;break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n): M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//p
        p=M[k][k]
    return sg*M[-1][-1]
import sys
S,N=(int(sys.argv[1]),int(sys.argv[2])) if len(sys.argv)>2 else (64,24)
seq=[A(i) for i in range(S+2*N+2)]
assert set(seq)=={23,32,117,169,271,323,326},set(seq)
zero=0;bad9=0;bad121=0;cnt=0
for s in range(S):
    for n in range(1,N+1):
        h=det([[seq[s+i+j] for j in range(n)] for i in range(n)]);cnt+=1
        if h==0: zero+=1
        if s%2==1 and h%9==0: bad9+=1
        if s%2==0 and h%121==0: bad121+=1
print(f'A_7 checked s<{S}, n<={N}: {cnt} determinants, zero={zero}, odd-s divisible by 9: {bad9}, even-s divisible by 121: {bad121}')
print('lambda check (A034947 starts 1,1,-1,1,1,-1,-1,1):',[lam(j) for j in range(1,9)])
