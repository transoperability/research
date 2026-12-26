# Independent replay (no import of the search code): every table is keyed only by (last question, its answer).
import json, glob, itertools
def fb(x, y, n):
    b = sum(a == c for a, c in zip(x, y)); m = sum(min(x.count(k), y.count(k)) for k in range(n)); return (b, m - b)
for f in sorted(glob.glob('strategy_size1_avg_2_*.json'), key=lambda f: int(f.split('_')[-1][:-5])):
    d = json.load(open(f)); n = d['n']; T = {(tuple(q), tuple(a)): tuple(v) for q, a, v in d['table']}
    assert len(T) == len(d['table'])
    tot = worst = 0
    for s in itertools.product(range(n), repeat=2):
        q = tuple(d['first']); t = 1
        while q != s:
            q = T[(q, fb(q, s, n))]; t += 1
            assert t <= 4 * n + 10
        tot += t; worst = max(worst, t)
    F = (8*n**3+51*n**2-74*n+48) if n % 2 == 0 else (8*n**3+51*n**2-80*n+69)
    print(f"n={n}: total={tot} formula={F/24:g} {'PASS' if 24*tot==F and tot==d['total'] else 'FAIL'} worst={worst}")
