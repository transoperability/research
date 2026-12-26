"""Replay for the Toeplitz minimum-seed non-recurrence claim (run from the bundle root).
(1) direct Toeplitz simulation of the (3,4)/(4,3) non-recurrence witness, a recurrence control and a negative control;
(2) compile verification/rect.c, enumerate all cells with 2<=h<d0, d0+h<=12, and compare found counts with raw/run_rect.log;
(3) brute force over all 2-dim subspaces for (n,m)=(3,4): exactly 4 optimal W, one of them not of the form f*F2[z]_{<2}."""
import os, re, subprocess, sys, tempfile
from itertools import combinations
ok = True
out = subprocess.run([sys.executable, '-I', '-B', '-O', 'verification/toeplitz_direct.py'], capture_output=True, text=True, check=True).stdout
want = ['uniform=True', 'uniform=True', 'uniform=True', 'False']
got = [l.rsplit(' ', 1)[1] for l in out.strip().splitlines()]
g1 = got == want; print(f"DIRECT witness/control/negative {'PASS' if g1 else 'FAIL'}"); ok &= g1
rec = {}
for l in open('raw/run_rect.log'):
    m = re.match(r"n=(\d+) m=(\d+) d0=\d+ h=\d+ found=(\d+) nonrec=(\d+)", l)
    if m: rec[(int(m[1]), int(m[2]))] = (int(m[3]), int(m[4]))
tmp = tempfile.mkdtemp(); exe = os.path.join(tmp, 'rect')
subprocess.run(['clang', '-O3', '-o', exe, 'verification/rect.c'], check=True)
cells = 0
for s in range(5, 13):
    for h in range(2, s):
        d0 = s - h
        if h >= d0: continue
        for n, m in ((h, d0), (d0, h)):
            rows = [l.split() for l in subprocess.run([exe, str(n), str(m)], capture_output=True, text=True, check=True).stdout.splitlines() if l.startswith('W ')]
            got = (len(rows), sum(int(r[2]) for r in rows))
            g = rec.get((n, m)) == got; ok &= g; cells += 1
            if not g: print(f"MISMATCH n={n} m={m} {got} vs {rec.get((n, m))}")
print(f"C replay cells={cells} {'PASS' if ok else 'FAIL'}")
def mul(a, b):
    p = 0
    while b:
        if b & 1: p ^= a
        a <<= 1; b >>= 1
    return p
F = {mul(a, b) for a in range(1, 8) for b in range(1, 16)}
subs = {frozenset({a, b, a ^ b}) for a, b in combinations(range(1, 64), 2) if not {a, b, a ^ b} & F}
nonrec = [s for s in subs if not any({f, f << 1, f ^ (f << 1)} == set(s) for f in s)]
g3 = len(subs) == 4 and len(nonrec) == 1; ok &= g3
print(f"BRUTE (3,4) optimal={len(subs)} nonrecurrence={len(nonrec)} {'PASS' if g3 else 'FAIL'}")
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
