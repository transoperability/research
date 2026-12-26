"""Majority cascades on stars and rings, and the public-goods dilemma window."""
from fractions import Fraction as F
def run(nb, seed, strict):
    n, on, t = len(nb), set(seed), 0
    while True:
        new = {i for i in range(n) if i not in on and (2 * len(on & nb[i]) > len(nb[i]) or (not strict and 2 * len(on & nb[i]) == len(nb[i]) > 0))}
        if not new: return len(on), t
        on |= new; t += 1
star = lambda n: [set(range(1, n))] + [{0}] * (n - 1)
ring = lambda n: [{(i - 1) % n, (i + 1) % n} for i in range(n)]
for n in range(3, 41):
    if run(star(n), {0}, True) != (n, 1): raise ValueError('hub')
    if n >= 4 and run(star(n), {1}, True) != (1, 0): raise ValueError('leaf')
    if run(ring(n), {0}, True) != (1, 0): raise ValueError('ring strict')
    if run(ring(n), {0}, False) != (n, n // 2): raise ValueError('ring weak')
for N in (4, 10, 50):
    # marginal return r/N < 1 and full cooperation better than none (r > 1)
    if sum(1 for r in range(1, 2 * N) if F(r, N) < 1 and r > 1) != N - 2: raise ValueError('pgg')
print('L29 PASS n=3..40; ring weak majority time floor(n/2); n=8 ->', run(ring(8), {0}, False))
