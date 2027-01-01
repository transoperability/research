"""C5 replay record (run from the bundle root). verification/ext.c and verification/ext_sym.c have zero-argument mains;
compile each with clang -O3 and run it (~3 min): k=4 (t=5), r=8 vs 9, exteriors on n=2..8 vertices give 0 differences (full),
and n=9 slice 31/64 gives 0 (spot check; all 64 slices in raw/n9_t5_r8r9_all.txt). This script checks the recorded log."""
import sys
lines = [l.rstrip('\n') for l in open('verification/VERIFY_C5.log', encoding='utf-8')]
res = [l for l in lines if l.startswith('C5 n=')]
ok = len(res) == 8 and all(l.endswith('differences 0 PASS') for l in res) and [l.split()[1] for l in res] == [f'n={n}' for n in range(2, 10)]
for l in res: print(l)
print('C5 ALL PASS' if ok else 'C5 FAILED'); sys.exit(0 if ok else 1)
