"""Replay for MATHEMATICA_FZF_MIN_EXTERIOR_K3_K4 (run from the bundle root).
(1) pure Python, minimal-fort hitting (no forcing DP): for the k=3 exterior-8 and k=4 exterior-10 witnesses,
    the witness seed hits every minimal fort >= k+1 times and NO seed of size Z-1 does  -> Z exact (r=2k and r=2k+1).
(2) C robust-forcing DP (verification/zk.c): same graphs at r=2k, 2k+1, 2k+2 give Z = 11,12,12 (k=3) and 15,16,16 (k=4).
(3) C enumerator (verification/fzf.c): every two-rooted exterior on 2..7 vertices gives Z_3(G_6) = Z_3(G_7)."""
import os, subprocess, sys, tempfile
from itertools import combinations
pc = lambda x: bin(x).count('1')
CORE = [(0,3),(0,5),(0,4),(1,2),(1,4),(2,3),(2,5)]
G3 = CORE + [(3,6),(5,7)]; G4 = CORE + [(3,6),(5,7),(7,8),(8,9)]
def adj(q, E, r):
    a = [0] * (q + r)
    def add(i, j): a[i] |= 1 << j; a[j] |= 1 << i
    for u, v in E: add(u, v)
    p = [0] + list(range(q, q + r)) + [1]
    for u, v in zip(p, p[1:]): add(u, v)
    return a
def minimal_forts(a):
    N = len(a); full = (1 << N) - 1; has = bytearray(full + 1); forts = []
    for b in range(1, full + 1):
        x = b; h = 0
        while x:
            low = x & -x
            if has[b ^ low]: h = 1; break
            x ^= low
        if not h and all(b >> i & 1 or pc(a[i] & b) != 1 for i in range(N)): forts.append(b); h = 1
        has[b] = h
    return forts
ok = True
for k, q, E, r, Z, wit in ((3, 8, G3, 6, 11, 16364), (3, 8, G3, 7, 12, 8187), (4, 10, G4, 8, 15, 262124), (4, 10, G4, 9, 16, 131067)):
    t = k + 1; a = adj(q, E, r); F = minimal_forts(a); N = len(a)
    wok = pc(wit) == Z and all(pc(wit & f) >= t for f in F)
    smaller = any(all(pc(s & f) >= t for f in F) for s in (sum(1 << i for i in c) for c in combinations(range(N), Z - 1)))
    good = wok and not smaller
    print(f"PY k={k} ext={q} r={r} forts={len(F)} Z={Z} {'PASS' if good else 'FAIL'}"); ok &= good
tmp = tempfile.mkdtemp(); zk = os.path.join(tmp, 'zk'); fz = os.path.join(tmp, 'fzf')
subprocess.run(['clang', '-O3', '-o', zk, 'verification/zk.c'], check=True)
subprocess.run(['clang', '-O3', '-o', fz, 'verification/fzf.c'], check=True)
for k, q, E, want in ((3, 8, G3, (11, 12, 12)), (4, 10, G4, (15, 16, 16))):
    got = []
    for r in (2 * k, 2 * k + 1, 2 * k + 2):
        out = subprocess.run([zk, str(k + 1), str(r), str(q)] + [f"{u}-{v}" for u, v in E], capture_output=True, text=True, check=True).stdout
        got.append(int(out.split('Z=')[1].split()[0]))
    good = tuple(got) == want
    print(f"C k={k} ext={q} r=2k..2k+2 Z={got} {'PASS' if good else 'FAIL'}"); ok &= good
for n in range(2, 8):
    last = subprocess.run([fz, str(n), '4', '6', '7'], capture_output=True, text=True, check=True).stdout.splitlines()[-1]
    good = last.endswith('differences 0')
    print(f"C n={n} t=4 r=6 vs 7: {last.split(':')[1].strip()} {'PASS' if good else 'FAIL'}"); ok &= good
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
