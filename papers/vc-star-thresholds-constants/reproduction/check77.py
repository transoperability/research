# Independent check for PKG77 (own code).
from itertools import combinations, product
from functools import lru_cache
import random
def star(H, m):
    best=0
    for h0 in H:
        for S in range(1,1<<m):
            k=bin(S).count('1')
            if k<=best: continue
            if all(any((h&S)==((h0&S)^(1<<x)) for h in H) for x in range(m) if S>>x&1): best=k
    return best
# (a) every 3 distinct concepts on m=4 points have star number >= 2  => s=1 implies |H|<=2
m=4; bad=0
for H in combinations(range(1<<m),3):
    if star(H,m)<2: bad+=1
print("(a) triples on 4 points with star<2:",bad,"of",len(list(combinations(range(16),3))))
# (b) thresholds with 2^(L+1)-1 concepts: star number and Littlestone dimension
def ldim(H, m):
    @lru_cache(None)
    def L(Hs):
        best=0
        for x in range(m):
            H0=frozenset(h for h in Hs if not h>>x&1); H1=Hs-H0
            if H0 and H1: best=max(best,1+min(L(H0),L(H1)))
        return best
    return L(frozenset(H))
for Lw in (1,2,3):
    N=2**(Lw+1)-2; H=[(1<<i)-1 for i in range(N+1)]
    print("(b) L=",Lw,"|H|=",len(H),"star=",star(H,N),"Ldim=",ldim(H,N),"Thm3 bound 1+2+..+2^L =",2**(Lw+1)-1)
# (c) weighted perfect-graph product on all 64 graphs on 4 vertices, integer weights 0..3 (exhaustive)
E=list(combinations(range(4),2)); worst=0; viol=0
for gm in range(64):
    adj={e for i,e in enumerate(E) if gm>>i&1}
    sub=[s for s in range(1,16)]
    ind=[s for s in sub if all(not((s>>a&1) and (s>>b&1)) or (a,b) not in adj for a,b in E)]
    cli=[s for s in sub if all(not((s>>a&1) and (s>>b&1)) or (a,b) in adj for a,b in E)]
    for a in product(range(4),repeat=4):
        al=max(sum(a[i] for i in range(4) if s>>i&1) for s in ind)
        for b in product(range(4),repeat=4):
            om=max(sum(b[i] for i in range(4) if s>>i&1) for s in cli)
            if sum(x*y for x,y in zip(a,b))>al*om: viol+=1
print("(c) violations of sum a_i b_i <= alpha_a*omega_b over 64 graphs x 4^8 weights:",viol)
# (d) sup of min(1,2x^2)+min(1,2(1-x)^2) on [0,1] vs 293/250
from fractions import Fraction as F
mx=max(min(F(1),2*F(i,10000)**2)+min(F(1),2*(1-F(i,10000))**2) for i in range(10001))
print("(d) grid max",float(mx),"(4-2sqrt2=",4-2*2**0.5,") <= 293/250:",mx<=F(293,250))
