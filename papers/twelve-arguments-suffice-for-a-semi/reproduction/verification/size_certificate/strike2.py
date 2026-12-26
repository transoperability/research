"""independent strike2 — graded B-gate score; Z3-symmetric (n=12,15,18) and asymmetric (n=12..14)."""
import random, time, json
t0 = time.time(); fails = []
exec(open('strike.py').read().split('# negative / positive controls')[0])
def deficit(n, S):
    P = [0] * n
    for E in S:
        for a in range(n):
            if E >> a & 1: P[a] |= E
    d = 99
    for E in S:
        if not E: continue
        for a in range(n):
            if not E >> a & 1: d = min(d, bin(E & ~P[a]).count('1'))
    return d
def gscore(n, out):
    st, sem, cov = tables(n, out); return bin(cov).count('1') - 3 * deficit(n, sem)
found = []
def climb(n, init, mutate, budget, tag):
    tm = time.time(); best = -999
    while time.time() - tm < budget and not found:
        st = init(); sc = gscore(n, st())
        for it in range(400):
            if time.time() - tm > budget: break
            undo = mutate(st); s2 = gscore(n, st())
            if s2 >= sc: sc = s2
            else: undo()
            if sc == n: found.append((n, list(st()), tag)); break
        best = max(best, sc)
    print(f'{tag} n={n}: best {best} (n = witness) t={time.time()-t0:.1f}s', flush=True)
random.seed(362)
for m, budget in ((4, 9), (5, 12), (6, 14)):
    slots = [(a, b, d) for a in range(m) for b in range(m) for d in range(3) if not (a == b and d == 0)]
    class Z:
        def __init__(s): s.bits = set(z for z in slots if random.random() < 0.25)
        def __call__(s): return build(m, s.bits)[1]
    def mut(z):
        k = random.choice(slots); z.bits ^= {k}
        return lambda: z.bits.__ixor__({k})
    climb(3 * m, Z, mut, budget, 'Z3')
    if found: break
for n, budget in ((12, 7), (13, 7), (14, 7)):
    if found: break
    class G:
        def __init__(s): s.o = [sum(1 << j for j in range(n) if j != i and random.random() < 0.22) for i in range(n)]
        def __call__(s): return s.o
    def mutg(g):
        i, j = random.sample(range(n), 2); g.o[i] ^= 1 << j
        def u(): g.o[i] ^= 1 << j
        return u
    climb(n, G, mutg, budget, 'asym')
check(bool(found), f'C1 B-gate sem-compact witness found: {[(f[0], f[2]) for f in found]}')
for n, out, tag in found:
    sem, prf, stb, comp = exact(n, out)
    ok = comp and not stb and bgate(n, sem)
    check(ok, f'C2 exact recheck n={n}: sem={len(sem)} prf={len(prf)} stb={len(stb)} compact={comp} Bgate={bgate(n, sem)} sem==prf={sem == prf}')
    json.dump({'n': n, 'tag': tag, 'attacks': [(i, j) for i in range(n) for j in range(n) if out[i] >> j & 1], 'sem': sem, 'prf': prf}, open(f'witness_n{n}.json', 'w'))
print(f'time {time.time()-t0:.1f}s'); print('SEAL2_VERDICT FAILS=' + str(len(fails)), fails)
