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
E = frozenset({3,4,5,6,7}); W = list(range(3,23))
H0 = H_family({0,1,2}, 2, E)
print("|H0| =", len(H0))
# same-center X changes, b=2
for r in (1,2,3,4,5):
    # X with |E\X| = r: replace r elements of E by r elements of W\E
    X = set(E); 
    for i in range(r): X.discard(3+i); X.add(8+i)
    print("same-center r=%d X=%s (d,t)=%s" % (r, sorted(X), dt(H0, H_family({0,1,2},2,frozenset(X)))))
# center-swap
print("center-swap S={0,2},b=1,X=E (d,t)=", dt(H0, H_family({0,2},1,E)))
# non-E X' with b'=1, S={0,1,2}: one example per |X' cap E|
for k in (4,3,2,1,0):
    Xp = set(list(E)[:k]) | set(range(8, 8+5-k))
    print("non-E b'=1 |X'cap E|=%d X'=%s (d,t)=%s" % (k, sorted(Xp), dt(H0, H_family({0,1,2},1,frozenset(Xp)))))
