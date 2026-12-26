#!/usr/bin/env python3
# Independent implementation of the finite exclusion test (90) of
# Wang-Zhao-Liu-Sun, arXiv:2612.03031, Section VII + Appendix A (their eqs. (70)-(102)),
# written from the paper text only. Parameters: s = D-1 (D = binary branch number threshold), n = size.
# usage: python3 classwise.py s n c        -> prints Delta_{s,n}(c) (fourfold scale) and an argmin tuple
#        python3 classwise.py calib        -> reproduces the paper's Table II endpoint values
import sys
from functools import lru_cache
INF = float('inf')

def make(s):
    def g4(l):  # 4*gamma_s(l), integer
        if l == 0: return 0
        return 2*s if l % 2 else 2*(s-1)
    def gainF(l):
        return max(0, 4*(s+1)*(l-1) - 4*(l*l//4) - 2*s*l, g4(l))
    def gainP(a, rho, eps):
        if a == 0: return (s+3)*rho
        tau = 8*a - 4*s + 4 + (3*s+1)*rho
        pos = lambda x: x if x > 0 else 0
        if eps == 0:
            if rho == 0: return max(0, 2*a*(s+1-a), g4(a)) + pos(tau)
            return pos(tau + g4(a))
        gm = g4(a) if a <= 2 else 0
        if rho == 0: return gm + pos(tau)
        return pos(tau + gm)
    @lru_cache(maxsize=None)
    def UF(N, M, b):
        if N < 0 or M < 0 or b < 0: return INF
        if M == 0: return 0 if N == 0 else INF
        if N < (s+1)*M: return INF
        best = INF
        for l in range(s+1, N-(s+1)*(M-1)+1):
            for eps in (0, 1):
                if eps > b: continue
                v = (1-eps)*gainF(l) + UF(N-l, M-1, b-eps)
                if v < best: best = v
        return best
    @lru_cache(maxsize=None)
    def UP(N, R, b):
        if N < 0 or R < 0 or b < 0: return INF
        if N == 0: return (s+3)*R
        best = INF
        for a in range(1, N+1):
            for rho in range(0, R+1):
                for eps in (0, 1):
                    if eps > b: continue
                    if eps == 1 and a+rho < 2: continue
                    v = gainP(a, rho, eps) + UP(N-a, R-rho, b-eps)
                    if v < best: best = v
        return best
    def G(dI, dII, dC, dIII, t, nF, m, NP0):
        best = INF
        for b in range(0, dI+1):
            v = UF(nF, m, b) + UP(NP0, dC, dI-b)
            if v < best: best = v
        return 4*dII + best
    return G

def delta(s, n, c, want_arg=False):
    G = make(s)
    dlo = max(0, c-2*n)
    dhi = min(c-n, c-2*n + (2*n)//(s+1), ((s+1)*c - (2*s+1)*n)//s)
    best = INF; arg = None
    for d in range(dlo, dhi+1):
        m = 2*n - c + d
        if m < 0: continue
        for dI in range(d+1):
            for dII in range(d-dI+1):
                for dC in range(d-dI-dII+1):
                    dIII = d-dI-dII-dC
                    for t in range(0, c-n+1):
                        E = n + t - dIII - dII
                        if E - dC < 0 or E < 0: continue
                        lo = (s+1)*m
                        hi = min(2*n - E, c - n - t + m)
                        if m == 0: lo, hi = 0, min(0, hi)
                        for nF in range(lo, hi+1):
                            if m == 0 and nF != 0: continue
                            NP0 = 2*n - nF - E
                            if NP0 < 0: continue
                            g = G(dI, dII, dC, dIII, t, nF, m, NP0)
                            if g == INF: continue
                            v = 2*(s+2)*t + 8*nF + g - 2*(8-s)*n - (4*s+6)*dIII - (6*s+4)*dII - (7*s-3)*dC
                            if v < best:
                                best = v; arg = (dI, dII, dC, dIII, t, m, nF)
    return (best, arg) if want_arg else best

if __name__ == '__main__':
    if sys.argv[1] == 'calib':
        tab = [(5,4,40,16,41),(5,8,81,4,82),(6,4,50,4,51),(6,8,100,4,101),(7,4,59,20,60),(7,8,118,36,119),(8,4,68,40,69),(8,8,137,36,138)]
        ok = True
        for s, k, cmax, want, first in tab:
            n = s*k
            got, arg = delta(s, n, cmax, True)
            nxt = delta(s, n, cmax+1)
            print("s=%d k=%d n=%d c_max=%d Delta=%s (paper %d) %s | Delta(c_max+1)=%s (paper: not excluded -> <=0) arg=%s"
                  % (s, k, n, cmax, got, want, "MATCH" if got == want else "DIFF", nxt, arg), flush=True)
            ok = ok and got == want and nxt <= 0
        print("CALIBRATION", "ALL MATCH" if ok else "MISMATCH")
    else:
        s, n, c = map(int, sys.argv[1:4])
        print(delta(s, n, c, True))
