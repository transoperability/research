"""independent strike — Z3-symmetric AFs: sem-compact with B-gate (non-tight in Baumann's Ex.11 sense); then sem==prf."""
import random, time, json
t0 = time.time(); fails = []
exec(open('base_tables.py').read().split('# negative controls')[0])
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
def bgate(n, S):  # exists E in S, a not in E, every e in E co-occurs with a in some extension
    P = [0] * n
    for E in S:
        for a in range(n):
            if E >> a & 1: P[a] |= E
    return any(E and not E >> a & 1 and E & P[a] == E for E in S for a in range(n))
def build(m, bits):
    n = 3 * m; out = [0] * n
    for (o1, o2, d) in bits:
        for r in range(3):
            a, b = 3 * o1 + r, 3 * o2 + (r + d) % 3
            if a != b: out[a] |= 1 << b
    return n, out
def score(n, out):
    st, sem, cov = tables(n, out); return bin(cov).count('1') - 100 * st + (n if bgate(n, sem) else 0)
# negative / positive controls
W = json.load(open('../compact_example/witness_Z3.json')); o12 = [0] * 12
for a, b in W['attacks']: o12[a] |= 1 << b
check(not bgate(12, tables(12, o12)[1]), 'NEG V02 n=12 witness: B-gate fails (tight)')
v, y, r, s, w, x, t = (1 << k for k in range(7))
check(bgate(7, [v | y | r | s, w | x | t | s, v | w | r | t]), 'POS Ex.11-shape hand set: B-gate holds (s vs {v,w,r,t})')
random.seed(36); found = []
for m, budget in ((4, 12), (5, 16), (6, 22)):
    slots = [(a, b, d) for a in range(m) for b in range(m) for d in range(3) if not (a == b and d == 0)]
    tm = time.time(); best = -999
    while time.time() - tm < budget:
        bits = set(z for z in slots if random.random() < 0.25); bits.add((0, 0, 1))
        n, out = build(m, bits); sc = score(n, out)
        for it in range(300):
            if time.time() - tm > budget or sc == 2 * n: break
            z = random.choice(slots); bits ^= {z}; n, out = build(m, bits); s2 = score(n, out)
            if s2 >= sc: sc = s2
            else: bits ^= {z}
        best = max(best, sc)
        if sc == 2 * n:
            found.append((n, list(build(m, bits)[1]), sorted(bits)))
            if len(found) >= 6: break
    print(f'n={3*m}: best {best} (2n = witness) witnesses so far {len(found)} t={time.time()-t0:.1f}s', flush=True)
    if found: break
check(bool(found), f'B1 sem-compact + B-gate witness at n={found[0][0] if found else None}')
def exact(n, out):
    def att(S): q = 0; [q := q | out[x] for x in range(n) if S >> x & 1]; return q
    full = (1 << n) - 1; CF = [S for S in range(1 << n) if not att(S) & S]
    A = [S for S in CF if all(not (S & out[yy]) or (att(S) >> yy & 1) for yy in range(n))]
    R = {S: S | att(S) for S in A}; rs = set(R.values()); mx = {q for q in rs if not any(p != q and p & q == q for p in rs)}
    sem = sorted(S for S in A if R[S] in mx); As = set(A)
    prf = sorted(S for S in A if not any(T != S and T & S == S for T in A))
    stb = [S for S in CF if S | att(S) == full]; cv = 0
    for S in sem: cv |= S
    return sem, prf, stb, cv == full
best_prf = None
for n, out, bits in found:
    sem, prf, stb, comp = exact(n, out)
    ok = comp and not stb and bgate(n, sem)
    print(f'  witness n={n}: exact sem={len(sem)} prf={len(prf)} stb={len(stb)} compact={comp} Bgate={bgate(n, sem)} sem==prf={sem == prf}')
    if ok and sem == prf and best_prf is None: best_prf = (n, out, bits, sem)
    if ok: json.dump({'n': n, 'attacks': [(i, j) for i in range(n) for j in range(n) if out[i] >> j & 1], 'orbit_slots': bits, 'sem': sem, 'sem_eq_prf': sem == prf}, open(f'witness_n{n}_{found.index((n, out, bits))}.json', 'w'))
check(bool(found) and all(exact(n, o)[3] and not exact(n, o)[2] for n, o, b in found[:1]), 'B3 pure-Python recheck of first witness')
check(best_prf is not None, 'B2 a witness with sem == prf (Thm 36(6) shape)')
print(f'time {time.time()-t0:.1f}s'); print('SEAL_VERDICT FAILS=' + str(len(fails)), fails)
