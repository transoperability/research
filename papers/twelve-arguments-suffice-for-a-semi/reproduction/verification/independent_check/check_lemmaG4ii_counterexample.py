"""Check the reviewer's 8-argument counterexample to Lemma G, part 4(ii)
('the restriction to A \\ range(E) contains at least three arguments').
Also re-checks the pair-list reason in Remark rem:notsep from the seven semi-stable sets of F12.
No dependency; pure enumeration. Run: python3 -I -B -O this_file.py
"""
from itertools import combinations

# --- 1. Lemma G 4(ii) counterexample ---
names = ['e1','e2','d1','d2','a','x','z','zp']
H = {n:i for i,n in enumerate(names)}
n = len(names)
pairs = [('x','x'),('x','a'),('d1','x'),('d2','x'),('d1','e2'),('d2','e1'),
         ('e2','d1'),('e1','d2'),('e2','z'),('z','z'),('e1','zp'),('zp','zp'),('z','zp'),('zp','z')]
att = set()
for u,v in pairs:
    att.add((H[u],H[v]))

def cf(S): return all((u,u) not in att for u in S) and all((u,v) not in att and (v,u) not in att for u,v in combinations(S,2))
def attacks_from(S,x): return any(u!=x and (u,x) in att for u in S) or any((u,x) in att for u in S)
def AS(S,x): return any((u,x) in att for u in S)
def adm(S): return cf(S) and all(AS(S,y) for u in S for y in range(n) if (y,u) in att)
def rng(S): return set(S) | {x for x in range(n) if AS(S,x)}
def stb(S): return cf(S) and rng(S) == set(range(n))

adms = [frozenset(S) for k in range(n+1) for S in combinations(range(n),k) if adm(S)]
sem = [S for S in adms if not any(rng(T) > rng(S) for T in adms)]
E = frozenset({H['e1'],H['e2']})
lab = lambda S: '{'+','.join(sorted(names[i] for i in S))+'}'
print('[1] admissible sets:', len(adms), [lab(S) for S in adms])
print('[1] semi-stable sets:', [lab(S) for S in sem])
print('[1] E =', lab(E), 'admissible:', adm(E), 'semi-stable:', E in sem)
miss = set(range(n)) - rng(E)
print('[1] range(E) misses:', lab(miss), 'count', len(miss))
print('[1] E1={e1,d1,a} admissible:', adm(frozenset({H['e1'],H['d1'],H['a']})))
print('[1] E2={e2,d2,a} admissible:', adm(frozenset({H['e2'],H['d2'],H['a']})))
print('[1] stb sets:', [lab(S) for S in adms if stb(S)])
print('[1] verdict: at_least_three_arguments_in_restriction =', len(miss) >= 3)

# --- 2. Remark rem:notsep pair reason ---
seven = [[0,1,2],[0,8],[1,6],[2,7],[3,10],[4,11],[5,9]]
pairs7 = [(0,1),(0,2),(1,2),(1,6),(2,7),(0,8),(5,9),(3,10),(4,11)]
def cop(u,v): return any(u in S and v in S for S in seven)
print('[2] seven sets:', seven)
print('[2] pair list matches sets:', all(cop(u,v)==((u,v) in pairs7 or (v,u) in pairs7) for u in range(12) for v in range(u+1,12)))
for S in seven:
    lonely = [u for u in S if not any(cop(u,v) for v in range(12) if v not in S)]
    print('[2] set', S, 'members with no partner outside:', lonely)
