"""C5 replay (run from the bundle root, ~3 min): compile ext.c/ext_sym.c; k=4 (t=5), r=8 vs 9:
exteriors on n=2..8 vertices give 0 differences (full), and n=9 slice 31/64 gives 0 (spot check; all 64 slices in raw/n9_t5_r8r9_all.txt)."""
import os, subprocess, sys, tempfile
tmp = tempfile.mkdtemp(); ok = True
for src in ('ext', 'ext_sym'):
    subprocess.run(['clang', '-O3', '-o', os.path.join(tmp, src), f'verification/{src}.c'], check=True)
runs = [('ext', n, []) for n in range(2, 9)] + [('ext_sym', 9, ['31', '64'])]
for exe, n, extra in runs:
    last = subprocess.run([os.path.join(tmp, exe), str(n), '5', '8', '9'] + extra, capture_output=True, text=True, check=True).stdout.splitlines()[-1]
    good = last.endswith('differences 0')
    print(f"C5 n={n} {exe} {last.split(': ')[1]} {'PASS' if good else 'FAIL'}"); ok &= good
print('C5 ALL PASS' if ok else 'C5 FAILED'); sys.exit(0 if ok else 1)
