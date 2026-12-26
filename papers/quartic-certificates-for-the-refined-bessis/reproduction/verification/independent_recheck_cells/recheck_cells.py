"""Independent re-run: load the bundled checker read-only (sha pinned) and certify the 20 new quartic Bernstein cells."""
import os, sys, hashlib, importlib.util
P = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'inputs', 'verify_refined_bmv_20261201.py')
h = hashlib.sha256(open(P, 'rb').read()).hexdigest(); print('checker sha256', h)
if not h.startswith('4a4c9f58ba77'): raise SystemExit('checker changed')
spec = importlib.util.spec_from_file_location('v', P); v = importlib.util.module_from_spec(spec); spec.loader.exec_module(v)
pt = v.build_ptilde_poly(30); v.chart_polynomials_and_check(pt, 30)
try:
    v.chart_polynomials_and_check({k: -c for k, c in pt.items()}, 30); print('NEGATIVE_CONTROL FAIL')
except ValueError: print('NEGATIVE_CONTROL PASS -P~_30 rejected')
ok = 0
for n in list(range(31, 40)) + list(range(42, 73, 3)):
    pt = v.build_ptilde_poly(n)
    try:
        w0, w1, *_ = v.chart_polynomials_and_check(pt, n); ok += 1
        print(f'n={n}: CERTIFIED w0={w0} w1={w1}', flush=True)
    except ValueError as e:
        print(f'n={n}: NOT CERTIFIED {e}', flush=True)
print('CELL_RECHECK certified', ok, 'of 20')
