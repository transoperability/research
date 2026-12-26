from collections import Counter
from math import isqrt

def prime(x):
    return x>1 and all(x%d for d in range(2,isqrt(x)+1))

for q,p in ((83,167),(30269,60539)):
    if not (prime(q) and prime(p) and pow(4,q,p)==1):
        raise SystemExit("Wrong toy subgroup")

g,q,p,witness=4,83,167,37
y=pow(g,witness,p)
real=Counter((pow(g,r,p),c,(r+c*witness)%q) for r in range(q) for c in range(q))
simulated=Counter(((pow(g,z,p)*pow(y,-c,p))%p,c,z) for c in range(q) for z in range(q))
if real!=simulated or len(real)!=q*q or set(real.values())!={1}:
    raise SystemExit("Transcript distribution mismatch")

g,q,p=4,30269,60539
for j in range(1,21):
    r=5*j+11
    commitment=pow(g,r,p)
    y=pow(g,j,p)
    for c in (2*j+3,4*j+7):
        z=(r+c*j)%q
        if pow(g,z,p)!=commitment*pow(y,c,p)%p:
            raise SystemExit("Completeness mismatch")
        if pow(g,z+1,p)==commitment*pow(y,c,p)%p:
            raise SystemExit("Altered response accepted")
print("SCHNORR_TRANSCRIPT_PASS distinct=6889 honest_accept=40")
