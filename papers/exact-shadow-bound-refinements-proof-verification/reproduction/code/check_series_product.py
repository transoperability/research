"""Independent direct series-product check (Ning-Shi-Zhang-Ling 2612.31922v1).
C_l(n,i,q) = [y^l] (1+(q-1)y)^{-(n+1-2i)} (1-y)^{-i}, computed by direct series product
(not the Eq. (50) recurrence used by the submitted code).
(a) Lemma V.2 / V.6, q=4: list n in [2,NMAX] with i=i(n,4)<=floor(n/2) and C_{i-1}(n,i,4)<=0.
(b) Lemma V.7 step: for even i, all C_l(n,i,q)>0 on [0,i], check C_{i+1}(n,i+2,q) >= 3q C_i(n,i,q).
Integers only."""
import sys
from math import comb

def coeffs(n, i, q, L):
    N = n + 1 - 2 * i
    a = [comb(N + l - 1, l) * (-(q - 1)) ** l if N > 0 else (1 if l == 0 else 0) for l in range(L + 1)]
    b = [comb(i + l - 1, l) if i > 0 else (1 if l == 0 else 0) for l in range(L + 1)]
    return [sum(a[j] * b[l - j] for j in range(l + 1)) for l in range(L + 1)]

def i4(n):
    # Eq. (17): n = 17m + s
    for m in range(0, n // 17 + 3):
        if 17 * m - 12 <= n <= 17 * m - 9: return 8 * m - 4
        if 17 * m - 8 <= n <= 17 * m - 5: return 8 * m - 2
        if 17 * m - 4 <= n <= 17 * m - 1: return 8 * m
        if 17 * m <= n <= 17 * m + 4: return 8 * m + 2
    return None

try:
    NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
except ValueError:
    print("ERROR: NMAX must be an integer >= 2", file=sys.stderr)
    sys.exit(2)
if NMAX < 2:
    print("ERROR: NMAX must be >= 2", file=sys.stderr)
    sys.exit(2)
bad = []
for n in range(2, NMAX + 1):
    i = i4(n)
    if i is None or i < 1 or i > n // 2:
        continue
    c = coeffs(n, i, 4, i)
    if c[i - 1] <= 0:
        bad.append((n, i, c[i - 1]))
print("q=4 Lemma V.2 exceptions n<=%d:" % NMAX, [(n, i) for n, i, _ in bad])
print("values:", [v for _, _, v in bad])

worst = None; tested = 0; printed_neg = 0; fails = 0
for q in range(2, 7):
    for n in range(4, 81):
        for i in range(2, n // 2 - 1, 2):
            if i + 2 > n // 2: break
            c = coeffs(n, i, q, i + 1)
            if any(x <= 0 for x in c[:i + 1]):
                continue
            c2 = coeffs(n, i + 2, q, i + 1)
            tested += 1
            lhs = c2[i + 1]; rhs = 3 * q * c[i]
            if lhs < rhs:
                fails += 1
                print("V.7 FAIL", q, n, i)
            r = (lhs * 10**6) // c[i]
            if worst is None or r < worst[0]:
                worst = (r, q, n, i)
            if 4 * q - 2 - (q - 2) * i < 0:
                printed_neg += 1
print("Lemma V.7 cases tested:", tested, " min C_{i+1}(n,i+2,q)/C_i(n,i,q) *1e6 =", worst,
      " cases where printed factor 4q-2-(q-2)i < 0:", printed_neg)

expected_q4 = [(4, 2), (8, 4), (21, 10), (38, 18)]
expected_q4_in_range = [pair for pair in expected_q4 if pair[0] <= NMAX]
if [(n, i) for n, i, _ in bad] != expected_q4_in_range:
    print("ERROR: q=4 exception mismatch", file=sys.stderr)
    sys.exit(1)
if fails:
    sys.exit(1)
