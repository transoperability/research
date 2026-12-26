"""independent strike — hand gadget K9 (Lemma G shape) + k extra args; graded B-gate search with co-occurrence pairs protected."""
import random, time, json
t0 = time.time(); fails = []
exec(open('base_tables.py').read().split('# negative controls')[0])
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
def pmap(n, S):
    P = [0] * n
    for E in S:
        for a in range(n):
            if E >> a & 1: P[a] |= E
    return P
def deficit(n, S):
    P = pmap(n, S); d = 99
    for E in S:
        if E:
            for a in range(n):
                if not E >> a & 1: d = min(d, bin(E & ~P[a]).count('1'))
    return d
def bgate(n, S): return deficit(n, S) == 0
CORE = [(0, 1), (1, 2), (2, 0), (5, 2), (6, 2), (5, 4), (4, 5), (6, 3), (3, 6), (4, 7), (3, 8)]
PROT = {frozenset(p) for p in [(0, 3), (0, 4), (3, 4), (0, 5), (3, 5), (0, 6), (4, 6)]}
def mk(n, edges):
    o = [0] * n
    for i, j in edges: o[i] |= 1 << j
    return o
st, sem, cov = tables(7, mk(7, CORE[:9]))
check(st, f'G1a K7 has a stable extension (not a witness): sem={sem}')
st, sem, cov = tables(9, mk(9, CORE))
check(st or cov != 511, f'G1b K9 not a witness: stb={st}, compact={cov == 511}, sem={sem}')
def gscore(n, o): st, sem, cov = tables(n, o); return bin(cov).count('1') - 3 * deficit(n, sem)
random.seed(2350); found = []
for n, budget in ((12, 9), (13, 9), (14, 10), (15, 11), (16, 12)):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j and frozenset((i, j)) not in PROT]
    tm = time.time(); best = -999
    while time.time() - tm < budget and not found:
        o = mk(n, CORE)
        for i, j in pairs:
            if (i >= 9 or j >= 9) and random.random() < 0.2: o[i] |= 1 << j
        sc = gscore(n, o)
        for it in range(500):
            if time.time() - tm > budget: break
            i, j = random.choice(pairs); o[i] ^= 1 << j; s2 = gscore(n, o)
            if s2 >= sc: sc = s2
            else: o[i] ^= 1 << j
            if sc == n: found.append((n, list(o))); break
        best = max(best, sc)
    print(f'K9+{n-9} n={n}: best {best} (n = witness) t={time.time()-t0:.1f}s', flush=True)
    if found: break
check(bool(found), f'G2 gadget witness: {[f[0] for f in found]}')
for n, out in found:
    def att(S): q = 0; [q := q | out[x] for x in range(n) if S >> x & 1]; return q
    full = (1 << n) - 1; CF = [S for S in range(1 << n) if not att(S) & S]
    A = [S for S in CF if all(not (S & out[y]) or (att(S) >> y & 1) for y in range(n))]
    R = {S: S | att(S) for S in A}; rs = set(R.values()); mx = {q for q in rs if not any(p != q and p & q == q for p in rs)}
    SEM = sorted(S for S in A if R[S] in mx); PRF = sorted(S for S in A if not any(T != S and T & S == S for T in A))
    STB = [S for S in CF if S | att(S) == full]; cv = 0
    for S in SEM: cv |= S
    check(cv == full and not STB and bgate(n, SEM), f'G3 exact n={n}: sem={len(SEM)} prf={len(PRF)} stb={len(STB)} compact={cv == full} Bgate={bgate(n, SEM)} sem==prf={SEM == PRF}')
    json.dump({'n': n, 'attacks': [(i, j) for i in range(n) for j in range(n) if out[i] >> j & 1], 'sem': SEM, 'prf': PRF}, open(f'witness_n{n}.json', 'w'))
print(f'time {time.time()-t0:.1f}s'); print('SEAL_VERDICT FAILS=' + str(len(fails)), fails)
