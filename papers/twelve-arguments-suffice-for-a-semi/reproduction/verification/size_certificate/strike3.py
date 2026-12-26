"""independent strike3 — skeleton-fixed: no attacks inside {0,1,2}; graded B-gate score."""
import random, time, json
t0 = time.time(); fails = []
exec(open('strike2.py').read().split('found = []')[0])
random.seed(363); found = []; bests = {}
CORE = {0, 1, 2}
for n, budget in ((10, 9), (11, 9), (12, 10), (13, 11), (14, 12)):
    pairs = [(i, j) for i in range(n) for j in range(n) if i != j and not (i in CORE and j in CORE)]
    tm = time.time(); best = -999
    while time.time() - tm < budget and not found:
        o = [0] * n
        for i, j in pairs:
            if random.random() < 0.22: o[i] |= 1 << j
        sc = gscore(n, o)
        for it in range(500):
            if time.time() - tm > budget: break
            i, j = random.choice(pairs); o[i] ^= 1 << j; s2 = gscore(n, o)
            if s2 >= sc: sc = s2
            else: o[i] ^= 1 << j
            if sc == n: found.append((n, list(o))); break
        best = max(best, sc)
    bests[n] = best; print(f'skeleton n={n}: best {best} t={time.time()-t0:.1f}s', flush=True)
    if found: break
check(bool(found), f'D1 skeleton witness: {[f[0] for f in found]}')
check(bool(found) or all(bests[n] == n - 3 for n in bests), f'D2 plateau n-3 everywhere: {bests}')
for n, out in found:
    sem, prf, stb, comp = exact(n, out)
    check(comp and not stb and bgate(n, sem), f'exact n={n}: sem={len(sem)} prf={len(prf)} stb={len(stb)} compact={comp} Bgate={bgate(n, sem)} sem==prf={sem == prf}')
    json.dump({'n': n, 'attacks': [(i, j) for i in range(n) for j in range(n) if out[i] >> j & 1], 'sem': sem, 'prf': prf}, open(f'witness_skel_n{n}.json', 'w'))
print(f'time {time.time()-t0:.1f}s'); print('SEAL3_VERDICT FAILS=' + str(len(fails)), fails)
