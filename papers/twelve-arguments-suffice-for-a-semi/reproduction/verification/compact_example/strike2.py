"""independent strike2 — realize S_k (reduced Baumann Example 11) as sem(F) with attacks only on non-co-occurring pairs."""
import numpy as np, random, time, json, itertools
t0 = time.time(); fails = []
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
exec(open('strike.py').read().split('# negative controls')[0].split('def score')[0])
def Sk(k):
    names = [f'{c}{i}' for c in 'vwxyrst' for i in range(1, k + 1)]; ix = {s: n for n, s in enumerate(names)}
    S = set()
    for i in range(1, k + 1):
        for j in range(1, k + 1):
            for e in ((f'v{i}', f'y{j}', f'r{i}', f's{j}'), (f'w{i}', f'x{j}', f't{i}', f's{j}'), (f'v{i}', f'w{j}', f'r{i}', f't{j}')):
                S.add(sum(1 << ix[a] for a in e))
    return names, sorted(S)
def realize(k, budget):
    names, S = Sk(k); n = len(names); Sset = set(S)
    co = set((a, b) for E in S for a in range(n) for b in range(n) if E >> a & 1 and E >> b & 1)
    slots = [(a, b) for a in range(n) for b in range(n) if a != b and (a, b) not in co]
    def cost(out):
        st, sem, cov = tables(n, out); return len(Sset.symmetric_difference(sem)), st, sem
    best = None; tk = time.time()
    while time.time() - tk < budget:
        out = [0] * n
        for a, b in slots:
            if random.random() < 0.5: out[a] |= 1 << b
        c = cost(out)[0]
        for it in range(3000):
            if c == 0 or time.time() - tk > budget: break
            a, b = random.choice(slots); out[a] ^= 1 << b
            c2 = cost(out)[0]
            if c2 <= c: c = c2
            else: out[a] ^= 1 << b
        if best is None or c < best[0]: best = (c, list(out))
        if c == 0: break
    return names, S, slots, best
random.seed(11)
names1, S1, slots1, b1 = realize(1, 12)
check(b1[0] > 0, f'Q2 S_1 (7 args, {len(slots1)} slots) NOT realized under sem: best |sem Δ S| = {b1[0]}')
names, S, slots, b = realize(2, 40)
print(f'S_2: {len(S)} extensions, {len(names)} args, {len(slots)} directed slots, best |sem Δ S| = {b[0]}')
check(b[0] == 0, 'Q1 S_2 realized as sem(F), 14 args')
if b[0] == 0:
    out = b[1]; n = len(names)
    st, sem, cov = tables(n, out)
    check(not st and cov == (1 << n) - 1, f'witness: stb=∅ {not st}, sem-compact {cov == (1 << n) - 1}')
    edges = [(names[i], names[j]) for i in range(n) for j in range(n) if out[i] >> j & 1]
    json.dump({'args': names, 'attacks': edges}, open('witness_S2.json', 'w')); print('attacks', len(edges))
print(f'time {time.time() - t0:.1f}s'); print('SEAL2_VERDICT FAILS=' + str(len(fails)), fails)
