# Independent exhaustive check of TRIANGLE PARITY (own code).
# Pairs xy, xz, yz; each pair's 4 patterns get the 4 colours bijectively (KERNEL: colour i = the side C[Y_i=1] that misses that pattern).
# Side i (C[Y_i=1]) realises on each pair EXACTLY the 3 patterns not coloured i (KERNEL 1c).  C misses 000 on (x,y,z) (WLOG by flips).
# So side i needs a set T_i ⊆ {0,1}^3\{000} whose three pair-projections are exactly those 3 patterns.
# A ⊆ {0,1}^3\{000} must realise all 4 patterns on every pair, and contain no rainbow triple (three pair-colours distinct).
# Claim: every surviving configuration has A = one parity class.
from itertools import permutations, product, combinations
P3=[p for p in product((0,1),repeat=3) if p!=(0,0,0)]
pairs=[(0,1),(0,2),(1,2)]
proj=lambda t,e:(t[e[0]],t[e[1]])
pats=[(0,0),(0,1),(1,0),(1,1)]
def side_ok(col,i):
    need={e:{p for p in pats if col[e][p]!=i} for e in pairs}
    # union of all allowed triples (those whose every pair-pattern is allowed for side i) must project onto need
    allowed=[t for t in P3 if all(proj(t,e) in need[e] for e in pairs)]
    return all({proj(t,e) for t in allowed}==need[e] for e in pairs)
tot=valid=viol=0; parities=set()
for ps in product(list(permutations(range(4))),repeat=3):
    col={e:dict(zip(pats,ps[k])) for k,e in enumerate(pairs)}
    tot+=1
    if not all(side_ok(col,i) for i in range(4)): continue
    cand=[t for t in P3 if len({col[e][proj(t,e)] for e in pairs})<3]          # non-rainbow triples allowed in A
    if not all({proj(t,e) for t in cand}==set(pats) for e in pairs): continue   # A must shatter each pair
    # every A ⊆ cand shattering all pairs: check parity for all such A (enumerate subsets)
    ok_any=False
    for k in range(1,len(cand)+1):
        for S in combinations(cand,k):
            if all({proj(t,e) for t in S}==set(pats) for e in pairs):
                ok_any=True
                par={sum(t)%2 for t in S}
                if len(par)>1: viol+=1
                parities.add(tuple(sorted(S)))
    if ok_any: valid+=1
print("colour assignments",tot,"| survive side-realisation + A-shattering",valid,"| parity violations",viol,"| distinct A shapes",len(parities))
print(sorted(parities))
