"""Exhaustively replay dimensions 2 through 14 and check recorded lists at 15 and 16."""
import os, subprocess, sys, tempfile
def mul(a, b):
    p = 0
    while b:
        if b & 1: p ^= a
        a <<= 1; b >>= 1
    return p
def rem(a, m):
    dm = m.bit_length() - 1
    while a and a.bit_length() - 1 >= dm: a ^= m << (a.bit_length() - 1 - dm)
    return a
def irreducibles(d):
    return {f for f in range(1 << d, 2 << d) if all(rem(f, g) for g in range(2, 1 << (d // 2 + 1)))}
def enum_py(d):
    forb = {mul(a, b) for a in range(1, 1 << d) for b in range(a, 1 << d)}
    out = []
    def red(p, basis):
        for j in range(len(basis) - 1, -1, -1):
            if p >> (d + j) & 1: p ^= basis[j]
        return p
    def ext(basis, span):
        k = len(basis)
        if k == d - 1:
            f = basis[0]; out.append((f, any(red(f << j, basis) for j in range(d - 1)))); return
        lead = 1 << (d + k)
        for low in range(1 << d):
            c = lead ^ low
            new = [v ^ c for v in span]
            if forb.isdisjoint(new): ext(basis + [c], span + new)
    ext([], [0]); return out
ok = True
for d in range(2, 10):
    rows = enum_py(d); gens = [f for f, _ in rows]
    good = sorted(gens) == sorted(irreducibles(d)) and not any(n for _, n in rows)
    print(f"PY d={d} found={len(rows)} {'PASS' if good else 'FAIL'}"); ok &= good
def check_rows(d, lines):
    rows = [l.split() for l in lines if l.startswith('W ')]
    gens = [int(r[1], 16) for r in rows]
    return len(gens) == len(set(gens)) and set(gens) == irreducibles(d) and all(r[2] == '0' for r in rows), len(rows)
with tempfile.TemporaryDirectory() as tmp:
    exe = os.path.join(tmp, 'hs2')
    subprocess.run(['clang', '-O3', '-o', exe, 'verification/hankel_spread2.c'], check=True)
    for d in range(10, 15):
        r = subprocess.run([exe, str(d), '0', '1'], capture_output=True, text=True, check=True)
        good, n = check_rows(d, r.stdout.splitlines())
        print(f"C d={d} found={n} {'PASS' if good else 'FAIL'}")
        ok &= good
for d in (15, 16):
    with open(f'raw/d{d}_W.txt') as recorded:
        good, n = check_rows(d, recorded.read().splitlines())
    print(f"REC d={d} found={n} {'PASS' if good else 'FAIL'}"); ok &= good
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
