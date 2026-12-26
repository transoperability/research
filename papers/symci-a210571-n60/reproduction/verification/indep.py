"""Independent check (no shared code with symci.c).
(A) n<=10: build every symmetric truth table (2^(n+1)) and compute the Walsh value at a=e_1 directly by summing over all 2^n inputs.
(B) n<=46: Counter-based meet-in-the-middle over all n+1 weight bits directly (no pair folding), Python big ints."""
import sys
from math import comb
from collections import Counter
def direct(n):
    cnt = 0
    for b in range(1 << (n + 1)):
        w = 0
        for x in range(1 << n):
            if b >> bin(x).count('1') & 1: w += -1 if x & 1 else 1
        cnt += (w == 0)
    return cnt
def mitm(n):
    c = [comb(n - 1, i) - (comb(n - 1, i - 1) if i else 0) for i in range(n + 1)]
    h = (n + 1) // 2; L, R = c[:h], c[h:]
    def sums(v):
        s = Counter({0: 1})
        for x in v:
            t = Counter()
            for k, m in s.items(): t[k] += m; t[k + x] += m
            s = t
        return s
    SL, SR = sums(L), sums(R)
    return sum(m * SR.get(-k, 0) for k, m in SL.items())
mine = {int(a): int(b) for a, b in (l.split()[:2] for l in open(sys.argv[1]))}
ok = True
for n in range(1, 11):
    v = direct(n); good = v == mine[n]; ok &= good; print(f"A n={n} direct={v} {'PASS' if good else 'FAIL'}")
for n in range(1, int(sys.argv[2]) + 1):
    v = mitm(n); good = v == mine[n]; ok &= good; print(f"B n={n} mitm={v} {'PASS' if good else 'FAIL'}")
print('ALL PASS' if ok else 'FAILED'); sys.exit(0 if ok else 1)
