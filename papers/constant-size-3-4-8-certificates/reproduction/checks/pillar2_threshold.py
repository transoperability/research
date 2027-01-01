"""For each fixed V_a, minimise the Pillar II gap w_min - RHS over (d, q, delta): grid plus
random refinement (fixed seed). Numerical evidence for the threshold near V_a = 0.105."""
import random
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from pillar_scan import gap2
random.seed(7)

def minV(V, n=90):
    best = (1e9, None)
    dmax = min(0.25, V * (1 - V))
    for i in range(n + 1):
        d = dmax * i / n
        A = 1 - d
        for j in range(n + 1):
            q = 1 + 2 * j / n * 0.999
            for k in range(n + 1):
                dl = (A - 0.75) * k / n * 0.999
                g = gap2(A, V, q, dl)
                if g is not None and g < best[0]: best = (g, (A, V, q, dl))
    g0, x0 = best
    for it in range(20000):
        sc = 0.9995 ** it
        A, _, q, dl = x0
        xn = (min(1.0, A + random.gauss(0, 0.003 * sc)), V, q + random.gauss(0, 0.01 * sc), max(0.0, dl + random.gauss(0, 0.003 * sc)))
        g = gap2(*xn)
        if g is not None and g < g0: g0, x0 = g, xn
    return g0, x0

for V in (0.02, 0.05, 0.08, 0.095, 0.10, 0.102, 0.104, 0.106, 0.108, 0.11):
    g, x = minV(V)
    print("V=%.3f min gap=% .4e  at d=%.5f q=%.5f delta=%.5f" % (V, g, 1 - x[0], x[2], x[3]))
