from itertools import combinations
ALL = []
for s in combinations(range(23), 5):
    m = 0
    for v in s: m |= 1 << v
    ALL.append(m)
def mask_of(S):
    m = 0
    for v in S: m |= 1 << v
    return m
def H_family(S, b, X):
    Sm = mask_of(S); bm = 1 << b; Xm = mask_of(X)
    out = set()
    for m in ALL:
        if m == Xm: out.add(m); continue
        inter = m & Sm
        if inter == 0: continue
        if inter != bm or (m & Xm) != 0: out.add(m)
    return out
def dt(H0, H):
    return (len(H0 - H), len(H - H0))
E = frozenset({3,4,5,6,7})
H0 = H_family({0,1,2}, 2, E)
print("|H0| =", len(H0))
# CORRECTED center-swap: same S={0,1,2}, center 2 -> 1
print("center-swap S={0,1,2},b=1,X=E (d,t)=", dt(H0, H_family({0,1,2},1,E)))
# the erroneous notation H({0,2},1,E) for the record
print("wrong-notation H({0,2},1,E) (d,t)=", dt(H0, H_family({0,2},1,E)))
# non-E X' with b'=1 (unchanged, S={0,1,2})
for k in (4,3,2,1,0):
    Xp = set(list(E)[:k]) | set(range(8, 8+5-k))
    print("non-E b'=1 |X'cap E|=%d (d,t)=%s" % (k, dt(H0, H_family({0,1,2},1,frozenset(Xp)))))
# cover-change spot checks (b' in S')
print("cover-change S'={0,1,8},b'=8,X'=E (d,t)=", dt(H0, H_family({0,1,8},8,E)))
print("cover-change S'={8,9,10},b'=8,X'=E (d,t)=", dt(H0, H_family({8,9,10},8,E)))
