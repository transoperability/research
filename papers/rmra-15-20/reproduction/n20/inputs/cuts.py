"""Necessary boundary conditions for robust arrays with 20 sensors.
Boundary of width h: left positions 0..h (mask a, bit i = sensor at i), right positions L-h..L (mask b, bit j = sensor at L-j).
Necessary conditions for an RMRA with N sensors, aperture L > 2h:
 (1) a, b contain bits 0 and 1 (sensors 0,1,L-1,L; lag L-1 needs both of its two pairs);
 (2) boundary convolution: for r = 1..h, w(L-r) = #{i : a_i and b_{r-i}} >= 2 (all pairs at lag L-r use one left and one right position);
 (3) surplus: with q_m = pair counts among the fixed boundary sensors, e_m = max(0, q_m - need_m) (need = 2 for m<L, 1 for m=L),
     sum e_m <= C(N,2) - 2L + 1;
 (4) conditional Fourier: B(N,L,t) - 2 sum e_m (1 - c_m) >= 0, c_m >= cos(m t) (Taylor degree 12 capped at 1), t = 9/(2L).
Reflection keeps a <= b (as integers): (a,b) and (b,a) are mirror images."""
from fractions import Fraction as F
from math import factorial, comb
from itertools import combinations
import sys

def cosub(x):
    return min(F(1), sum((-1)**k * x**(2*k) / factorial(2*k) for k in range(7)))

def boundary(a, b, L, h):
    return [i for i in range(h + 1) if a >> i & 1] + [L - j for j in range(h + 1) if b >> j & 1]

def survivors(N, L, h=8, use_fourier=True, break_mirror=True):
    assert L > 2 * h
    t = F(9, 2 * L)
    c = [cosub(m * t) for m in range(L + 1)]
    B = N * N - 4 * L + 2 + 4 * sum(c[1:L]) + 2 * c[L]
    masks = [a for a in range(1 << (h + 1)) if a & 3 == 3]
    out = []
    for a in masks:
        for b in masks:
            if break_mirror and a > b:
                continue
            if any(sum(1 for i in range(r + 1) if a >> i & 1 and b >> (r - i) & 1) < 2 for r in range(1, h + 1)):
                continue
            S = boundary(a, b, L, h)
            if len(S) > N:
                continue
            q = {}
            for x, y in combinations(S, 2):
                q[abs(y - x)] = q.get(abs(y - x), 0) + 1
            e = {m: max(0, v - (1 if m == L else 2)) for m, v in q.items()}
            if sum(e.values()) > comb(N, 2) - 2 * L + 1:
                continue
            if use_fourier and B - 2 * sum(v * (1 - c[m]) for m, v in e.items()) < 0:
                continue
            out.append((a, b))
    return out

def mask_of(S, L, h=8):
    a = sum(1 << i for i in S if i <= h); b = sum(1 << (L - s) for s in S if s >= L - h)
    return a, b

if __name__ == "__main__":
    N = int(sys.argv[1])
    for L in map(int, sys.argv[2:]):
        print(N, L, len(survivors(N, L)), flush=True)
