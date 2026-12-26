"""Finite Fourier bound using the method of Liu and Vaidyanathan (2018, Theorem 1).
If an RMRA with N sensors and aperture L exists then, for every real t,
  0 <= N^2 - 4L + 2 + 4*sum_{m=1}^{L-1} cos(m t) + 2 cos(L t),
because |sum_s e^{ist}|^2 = N + 2 sum_m w_m cos(mt) >= 0 with w_m >= 2 (m < L, LV Lemma 1), w_L = 1,
sum w_m = C(N,2), and sum (w_m - 2) cos(mt) <= sum (w_m - 2).  We use t = 9/(2L) and replace cos by its
Taylor polynomial of degree 12, which is >= cos on all of R; exact rationals.  A negative value excludes L."""
from fractions import Fraction as F
from math import factorial, comb
import sys
def T12(x): return sum((-1)**k * x**(2*k) / factorial(2*k) for k in range(7))
def cut(N, L):
    t = F(9, 2*L)
    return N*N - 4*L + 2 + 4*sum(T12(m*t) for m in range(1, L)) + 2*T12(L*t)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 19
pb = (comb(N, 2) + 1) // 2
dead = [L for L in range(N - 1, pb + 1) if cut(N, L) < 0]
alive = [L for L in range(N - 1, pb + 1) if cut(N, L) >= 0]
assert alive == list(range(N - 1, max(alive) + 1)) and dead == list(range(max(alive) + 1, pb + 1))
print(f"FOURIER_CUT_OK N={N} excluded L={dead[0]}..{dead[-1]} (pair bound {pb})")
