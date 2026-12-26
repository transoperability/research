# Independent independent check of PKG67's global jitter hyperbolic corollary: prod_k (1 + U_k/(1-s)) <= 2  =>  RM-schedulable.
# Exact test (Audsley et al. 1993, release jitter): R_i = C_i + sum_{j<i} ceil((R_i + J_j)/T_j) C_j, need J_i + R_i <= T_i.
# Natural constraint 0 <= J_k <= T_k - C_k; s = max J_k/T_k. Exact rationals.
import random, math
from fractions import Fraction as F
random.seed(20261223)
def rta(ts):
    for i,(C,T,J) in enumerate(ts):
        R=C
        while True:
            Rn=C+sum(math.ceil((R+Jj)/Tj)*Cj for (Cj,Tj,Jj) in ts[:i])
            if Rn==R: break
            R=Rn
            if J+R>T: return False
        if J+R>T: return False
    return True
tested=0; bad=[]; tight=0
for trial in range(200000):
    n=random.randint(2,5)
    T=sorted(random.randint(4,60) for _ in range(n))
    ts=[]
    for t in T:
        C=random.randint(1,max(1,t//3))
        J=random.randint(0,t-C)
        ts.append((C,t,J))
    s=max(F(J,T) for C,T,J in ts)
    if s>=1: continue
    prod=F(1)
    for C,T,J in ts: prod*=1+F(C,T)/(1-s)
    if prod<=2:
        tested+=1
        if prod>F(19,10): tight+=1
        if not rta(ts): bad.append(ts)
print('task sets passing the corollary:',tested,'(with product > 1.9:',tight,') failing exact RTA:',len(bad), bad[:2])
