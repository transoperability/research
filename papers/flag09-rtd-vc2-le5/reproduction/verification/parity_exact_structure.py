"""Structure of the 24 exact-locus survivors and equivalence with ALL-EQUAL-SUBSET (MODEL-R)."""
import itertools
pairs=[(0,1),(0,2),(1,2)]
pat=[(0,0),(0,1),(1,0),(1,1)]
idx={p:k for k,p in enumerate(pat)}
allr=list(itertools.product((0,1),repeat=3))
def proj(r,e): return (r[pairs[e][0]], r[pairs[e][1]])
def cols(f,r): return [f[e][idx[proj(r,e)]] for e in range(3)]
def T(f,i): return [r for r in allr if r!=(0,0,0) and all(c!=i for c in cols(f,r))]
def exact_ok(f):
    for i in range(4):
        Ti=T(f,i)
        for e in range(3):
            need={pat[t] for t in range(4) if f[e][t]!=i}
            if {proj(r,e) for r in Ti}!=need: return False
    return True

surv=[]
for perm in itertools.product(itertools.permutations(range(4)),repeat=3):
    f=[list(p) for p in perm]
    if exact_ok(f): surv.append(f)
print("exact survivors:",len(surv))

# earlier MODEL-R "all-equal": R = triples whose three pair colours coincide
def ae_R(f):
    return {r for r in allr if len(set(cols(f,r)))==1}
def ae_ok(f):
    R=ae_R(f)
    if (0,0,0) in R: return False
    return all(len({proj(r,e) for r in R})==4 for e in range(3))
ae=[]
for perm in itertools.product(itertools.permutations(range(4)),repeat=3):
    f=[list(p) for p in perm]
    if ae_ok(f): ae.append(f)
print("all-equal-subset (MODEL-R) survivors:",len(ae))
S1={tuple(tuple(x) for x in f) for f in surv}
S2={tuple(tuple(x) for x in f) for f in ae}
print("identical sets:",S1==S2,"|sym diff|=",len(S1^S2))

# structure of exact survivors
print("\npatterns order 00,01,10,11 -> colour vectors per pair:")
for f in surv[:6]:
    print([f[e] for e in range(3)])
# is f_e a fixed 'side labelling' S0 composed with a last perm? check diversity
from collections import Counter
print("\nper-pair colour-vector multiset:",Counter(tuple(f[e]) for f in surv for e in range(3)))
