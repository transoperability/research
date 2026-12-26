"""independent strike4 — shrink the n=12 witness: delete k args, then hill climb from there (n=11, 10)."""
import random, time, json, itertools
t0 = time.time(); fails = []
exec(open('strike.py').read().split('# negative controls')[0])
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
W = json.load(open('witness_Z3.json')); N0 = W['n']
def sub(keep):
    ix = {a: k for k, a in enumerate(keep)}; out = [0] * len(keep)
    for a, b in W['attacks']:
        if a in ix and b in ix: out[ix[a]] |= 1 << ix[b]
    return out
def sc(n, out): st, sem, cov = tables(n, out); return bin(cov).count('1') - 100 * st
random.seed(10); res = {}
for k, budget in ((1, 22), (2, 30)):
    n = N0 - k; tk = time.time(); best = -999; found = None
    combos = list(itertools.combinations(range(N0), k)); random.shuffle(combos)
    while time.time() - tk < budget and not found:
        for dele in combos:
            if time.time() - tk > budget or found: break
            out = sub([a for a in range(N0) if a not in dele]); s = sc(n, out)
            for it in range(150):
                if s == n: found = list(out); break
                i, j = random.sample(range(n), 2); out[i] ^= 1 << j; s2 = sc(n, out)
                if s2 >= s: s = s2
                else: out[i] ^= 1 << j
            if s == n: found = list(out)
            best = max(best, s)
    res[n] = found
    print(f'n={n}: best {best} found={found is not None} t={time.time()-t0:.1f}s', flush=True)
def recheck(n, out):
    def att(S): r = 0; [r := r | out[x] for x in range(n) if S >> x & 1]; return r
    full = (1 << n) - 1; A = []
    for S in range(1 << n):
        a = att(S)
        if a & S: continue
        if all(not (S & out[y]) or (a >> y & 1) for y in range(n)): A.append(S)
    stb = sum(1 for S in range(1 << n) if not att(S) & S and S | att(S) == full)
    R = {S: S | att(S) for S in A}; rs = set(R.values()); mx = {r for r in rs if not any(q != r and q & r == r for q in rs)}
    cv = 0
    for S in A:
        if R[S] in mx: cv |= S
    return stb, cv == full
check(res[11] is not None, 'T1 n=11 witness found')
check(res[10] is None, 'T2 no n=10 witness by this method')
for n in (10, 11):
    if res[n]:
        stb, comp = recheck(n, res[n]); check(stb == 0 and comp, f'recheck n={n}: stb={stb}, compact={comp}')
        json.dump({'n': n, 'attacks': [(i, j) for i in range(n) for j in range(n) if res[n][i] >> j & 1]}, open(f'witness_n{n}.json', 'w'))
print(f'time {time.time()-t0:.1f}s'); print('SEAL4_VERDICT FAILS=' + str(len(fails)), fails)
