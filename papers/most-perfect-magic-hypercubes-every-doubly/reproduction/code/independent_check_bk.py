# independent check: (1) brute-force 4x4 most-perfect count (Bhargava definition: lines, 2x2 compact, complete);
# (2) brute-force KR = number of ordered direct-sum factorisations H_1+...+H_m = {0..N-1}, |H_r|=k_r, 0 in H_r;
# (3) KR*prod((k/2)! 2^(k/2)) vs Bhargava Cor 11(b) 4^m(2m)! and Ollerenshaw-Bree A051235 (total/8).
# Flags: --six enables the slow 6x6 brute-force check; --negative runs a mutated check (exit 1);
# unknown flags exit with code 2.
import itertools, math, sys
from math import factorial

def mp_square(k):
    # backtracking fill row-major with constraints: compact 2x2 (toroidal) sum = 2(k^2+1), complete x + x+(k/2,k/2) = k^2+1, rows/cols = k(k^2+1)/2
    N=k*k; T=N+1; M=k*T//2; g=[[0]*k for _ in range(k)]; used=[False]*(N+1); c=[0]
    cells=[(i,j) for i in range(k) for j in range(k)]
    def ok(i,j):
        v=g[i][j]
        a,b=(i+k//2)%k,(j+k//2)%k
        if g[a][b] and g[a][b]+v!=T: return False
        for di in (0,-1):
            for dj in (0,-1):
                q=[((i+di+x)%k,(j+dj+y)%k) for x in (0,1) for y in (0,1)]
                vals=[g[x][y] for x,y in q]
                if all(vals) and sum(vals)!=2*T: return False
        if all(g[i]) and sum(g[i])!=M: return False
        col=[g[x][j] for x in range(k)]
        if all(col) and sum(col)!=M: return False
        return True
    def rec(t):
        if t==N: c[0]+=1; return
        i,j=cells[t]
        for v in range(1,N+1):
            if not used[v]:
                g[i][j]=v; used[v]=True
                if ok(i,j): rec(t+1)
                g[i][j]=0; used[v]=False
    rec(0); return c[0]

def KR(ks):
    m=len(ks); N=math.prod(ks); H=[[0] for _ in ks]; cov=bytearray(N); cov[0]=1; n=[0]
    def sumset(sets):
        s={0}
        for A in sets: s={x+a for x in s for a in A}
        return s
    def rec(x):
        while x<N and cov[x]: x+=1
        if x==N:
            if all(len(H[r])==ks[r] for r in range(m)): n[0]+=1
            return
        for r in range(m):
            if len(H[r])>=ks[r]: continue
            new=[x+s for s in sumset(H[:r]+H[r+1:])]
            if all(v<N and not cov[v] for v in new):
                for v in new: cov[v]=1
                H[r].append(x); rec(x+1); H[r].pop()
                for v in new: cov[v]=0
    rec(1); return n[0]

def total(ks): return KR(ks)*math.prod(factorial(k//2)*2**(k//2) for k in ks)

if __name__=='__main__':
    run_six = False
    negative = False
    for arg in sys.argv[1:]:
        if arg == '--six':
            run_six = True
        elif arg == '--negative':
            negative = True
        else:
            print(f'ERROR: unknown flag: {arg}', file=sys.stderr)
            raise SystemExit(2)

    cnt4 = mp_square(4)
    print('4x4 brute most-perfect =',cnt4,'(Bhargava/Rosser-Walker 384)')
    expected4 = 385 if negative else 384
    if cnt4 != expected4:
        print(f'FAIL: expected 4x4 count {expected4}, got {cnt4}', file=sys.stderr)
        raise SystemExit(1)

    print('6x6 brute most-perfect =',mp_square(6) if run_six else 'skipped')
    for m in (2,3,4):
        got = total([4]*m)
        ref = 4**m*factorial(2*m)
        print('k=4 m=%d total'%m,got,'Cor11(b)',ref)
        if got != ref:
            raise SystemExit(1)
    for k,ref in ((4,48),(8,368640),(12,22295347200),(16,932242784256000)):
        got = total([k,k])//8
        print('m=2 k=%d total/8'%k,got,'A051235',ref)
        if got != ref:
            raise SystemExit(1)
    got83 = total([8,8,8])
    print('k=8 m=3 total',got83,'report 95126814720')
    if got83 != 95126814720:
        raise SystemExit(1)
    print('KR (4,8)',KR([4,8]),'(8,4)',KR([8,4]),'(4,12)',KR([4,12]),'(4,4,8)',KR([4,4,8]))
    print('INDEPENDENT_CHECK_BK_PASS')
