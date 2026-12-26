"""independent strike3 — Z3-symmetric AFs (n=3m), hill climb with plateau moves; target: sem-compact and no stable extension."""
import random, time, json
t0 = time.time(); fails = []
src = open('strike.py').read(); exec(src.split('# negative controls')[0])
def check(c, m): print(('PASS ' if c else 'FAIL ') + m, flush=True); (None if c else fails.append(m))
def build(m, bits):  # arg (o,r) -> index 3*o + r ; slot (o1,o2,d): (o1,r) attacks (o2,r+d)
    n = 3 * m; out = [0] * n
    for (o1, o2, d) in bits:
        for r in range(3):
            a, b = 3 * o1 + r, 3 * o2 + (r + d) % 3
            if a != b: out[a] |= 1 << b
    return n, out
# negative controls
st, sem, cov = tables(3, [0b010, 0b100, 0b001]); check(not st and cov == 0, 'NEG C3 not compact, no stable')
# 6 args: a,b,c = 0,1,2 cycle; p_a=3 <-> c, p_b=4 <-> a, p_c=5 <-> b
o = [0] * 6
for x, y in [(0, 1), (1, 2), (2, 0), (3, 2), (2, 3), (4, 0), (0, 4), (5, 1), (1, 5)]: o[x] |= 1 << y
st, sem, cov = tables(6, o); check(st, 'NEG cycle+paired defenders has a stable extension (not a witness)')
random.seed(3); found = None
for m, budget in ((4, 14), (5, 18), (6, 24)):
    slots = [(a, b, d) for a in range(m) for b in range(m) for d in range(3) if not (a == b and d == 0)]
    tm = time.time(); best = -999
    while time.time() - tm < budget and not found:
        bits = set(s for s in slots if random.random() < 0.25); bits.add((0, 0, 1))  # orbit-0 is a 3-cycle
        n, out = build(m, bits); st, sem, cov = tables(n, out); sc = bin(cov).count('1') - 100 * st
        for it in range(300):
            if time.time() - tm > budget: break
            s = random.choice(slots); bits ^= {s}
            n, out = build(m, bits); st, sem, cov = tables(n, out); s2 = bin(cov).count('1') - 100 * st
            if s2 >= sc: sc = s2
            else: bits ^= {s}
            if sc == n: found = (n, out, sorted(bits)); break
        best = max(best, sc)
    print(f'n={3*m}: best {best} (n = witness) t={time.time()-t0:.1f}s', flush=True)
    if found: break
check(found is not None, f'R1 Z3-symmetric sem-compact stb=∅ AF at n={found[0] if found else None}')
if found:
    n, out, bits = found
    def att(S): r = 0; [r := r | out[x] for x in range(n) if S >> x & 1]; return r
    def cf(S): return att(S) & S == 0
    full = (1 << n) - 1; A = []
    for S in range(1 << n):
        if not cf(S): continue
        a = att(S)
        if all(not (S & out[y]) or (a >> y & 1) for y in range(n)): A.append(S)
    stb = [S for S in range(1 << n) if cf(S) and S | att(S) == full]
    R = {S: S | att(S) for S in A}; rs = set(R.values())
    mx = {r for r in rs if not any(q != r and q & r == r for q in rs)}
    SEM = [S for S in A if R[S] in mx]; cv = 0
    for S in SEM: cv |= S
    check(not stb and cv == full, f'R2 pure-Python recheck: stb={len(stb)}, sem={len(SEM)}, cover all={cv == full}')
    json.dump({'n': n, 'attacks': [(i, j) for i in range(n) for j in range(n) if out[i] >> j & 1], 'orbit_slots': bits}, open('witness_Z3.json', 'w'))
print(f'time {time.time()-t0:.1f}s'); print('SEAL3_VERDICT FAILS=' + str(len(fails)), fails)
