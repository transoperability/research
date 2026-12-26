"""Positive controls for cegar.py: extension-sets that ARE compactly sem-realizable must give SAT (no false UNSAT)."""
import json, random, subprocess, sys
exec(open('base_tables.py').read().split('# negative controls')[0])
W = json.load(open('../compact_example/witness_Z3.json')); o = [0] * 12
for a, b in W['attacks']: o[a] |= 1 << b
cases = [(12, tables(12, o)[1], 'F12')]
random.seed(99)
while len(cases) < 13:
    n = random.randint(5, 10); out = [sum(1 << j for j in range(n) if j != i and random.random() < 0.3) for i in range(n)]
    st, sem, cov = tables(n, out)
    if cov == (1 << n) - 1 and (len(sem) > 1): cases.append((n, sem, f'rand n={n} stb={st}'))
bad = 0
for n, sem, tag in cases:
    json.dump({'n': n, 'S': sem}, open('/private/tmp/claude-501/s/351597908334/scratchpad/pc.json', 'w'))
    r = subprocess.run([sys.executable, '-u', 'cegar.py', 'file', '/private/tmp/claude-501/s/351597908334/scratchpad/pc.json', '20'], capture_output=True, text=True).stdout
    v = 'SAT' if 'verdict=SAT' in r else ('UNSAT' if 'verdict=UNSAT' in r else 'NONE')
    rc = [l for l in r.splitlines() if l.startswith('RECHECK')]
    ok = v == 'SAT' and rc and 'sem==S True' in rc[0]
    bad += not ok; print(f'{tag:22s} |S|={len(sem):3d} {v} {rc[0] if rc else ""}', flush=True)
print('POSCTRL', 'PASS' if bad == 0 else f'FAIL {bad}')
