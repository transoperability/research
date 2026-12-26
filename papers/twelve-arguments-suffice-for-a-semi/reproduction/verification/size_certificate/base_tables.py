"""independent strike — search sem-compact AFs with no stable extension, n in [10,15]; exact recheck in pure Python of the witness."""
import numpy as np, random, sys, time, json
t0 = time.time(); fails = []
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
def tables(n, out):  # out[i] = bitmask of args attacked by i
    N = 1 << n; O = np.zeros(N, np.int64); I = np.zeros(N, np.int64)
    inn = [sum(1 << j for j in range(n) if out[j] >> i & 1) for i in range(n)]
    for i in range(n):
        h = 1 << i; O[h:2 * h] = O[:h] | out[i]; I[h:2 * h] = I[:h] | inn[i]
    idx = np.arange(N, dtype=np.int64); full = N - 1
    cf = (O & idx) == 0; adm = cf & ((I & ~O) == 0); rng_ = idx | O
    stb = cf & (rng_ == full)
    A = idx[adm]; R = rng_[adm]
    ur = np.unique(R)
    maxr = [r for r in ur if not np.any(((ur & r) == r) & (ur != r))]
    semmask = np.isin(R, maxr); sem = A[semmask]
    cov = 0
    for s in sem: cov |= int(s)
    return bool(stb.any()), [int(s) for s in sem], cov
def score(n, out):
    st, sem, cov = tables(n, out)
    return bin(cov).count('1') - (100 if st else 0), st, sem, cov
# negative controls
st, sem, cov = tables(3, [0b010, 0b100, 0b001])
check(st is False and sem == [0] and cov == 0, 'NEG1 C3: no stable, sem={∅}, not compact')
st, sem, cov = tables(2, [0b10, 0b01])
check(st and sorted(sem) == [1, 2] and cov == 3, 'NEG2 a<->b: stb=sem={{a},{b}}, compact')
random.seed(20261208); found = None
for n in range(10, 16):
    tn = time.time(); best_n = -1
    while time.time() - tn < (8 if n < 13 else 6) and found is None:
        out = [0] * n
        for i in range(n):
            for j in range(n):
                if i != j and random.random() < 0.22: out[i] |= 1 << j
        out[0] |= 2; out[1] |= 4; out[2] |= 1  # seed an odd cycle 0->1->2->0
        sc = score(n, out)[0]
        for it in range(400):
            i, j = random.sample(range(n), 2); out[i] ^= 1 << j
            s2 = score(n, out)[0]
            if s2 >= sc: sc = s2
            else: out[i] ^= 1 << j
            if sc == n: found = (n, list(out)); break
        best_n = max(best_n, sc)
    print(f'n={n}: best score {best_n} (n means compact & no stable) time {time.time() - t0:.1f}s', flush=True)
    if found: break
check(found is not None, f'P1 sem-compact AF with stb=∅ found at n={found[0] if found else None} <= 15')
check(found is None or found[0] > 10, f'P2 none found at n=10 by local search')
if found:
    n, out = found
    # exact recheck in pure Python, independent of numpy tables
    def cf(S): return all(not (out[x] >> y & 1) for x in range(n) if S >> x & 1 for y in range(n) if S >> y & 1)
    def att(S): r = 0; [r := r | out[x] for x in range(n) if S >> x & 1]; return r
    def adm(S):
        if not cf(S): return False
        a = att(S); return all(not (S & out[y]) or (a >> y & 1) for y in range(n))
    full = (1 << n) - 1; ADM = [S for S in range(1 << n) if adm(S)]
    STB = [S for S in range(1 << n) if cf(S) and (S | att(S)) == full]
    rng = {S: S | att(S) for S in ADM}
    SEM = [S for S in ADM if not any(rng[T] != rng[S] and rng[T] & rng[S] == rng[S] for T in ADM)]
    cov = 0
    for S in SEM: cov |= S
    check(not STB and cov == full, f'EXACT recheck n={n}: stb=∅ ({len(STB)}), |sem|={len(SEM)}, union of sem = all {n} args')
    # P3 odd cycle: exists directed closed walk of odd length (via boolean matrix powers parity)
    import itertools
    reach = {(i, 0): {i} for i in range(n)}
    odd = False
    for s in range(n):
        cur = {(s, 0)}; seen = set(cur)
        while cur:
            nxt = set()
            for v, p in cur:
                for w in range(n):
                    if out[v] >> w & 1 and (w, 1 - p) not in seen: seen.add((w, 1 - p)); nxt.add((w, 1 - p))
            cur = nxt
        if (s, 1) in seen: odd = True; break
    check(odd, 'P3 witness has a directed odd closed walk (Richardson-necessary)')
    edges = [(i, j) for i in range(n) for j in range(n) if out[i] >> j & 1]
    json.dump({'n': n, 'attacks': edges, 'sem': [[x for x in range(n) if S >> x & 1] for S in SEM]}, open('witness.json', 'w'))
    print('attacks', len(edges), edges); print('sem extensions', [[x for x in range(n) if S >> x & 1] for S in SEM])
print(f'time {time.time() - t0:.1f}s'); print('SEAL_VERDICT FAILS=' + str(len(fails)), fails)
