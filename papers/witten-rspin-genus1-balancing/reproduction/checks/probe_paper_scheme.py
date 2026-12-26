#!/usr/bin/env python3
"""Probes with the paper's own finite scheme (8.14)-(8.17) (factor 3/2, matrix S with v_1).
  r=4, m=17: tests (8.14), (8.15), (8.17) against the paper's table (7576, 4374, -, 4860).
  r=5, t=2, m=16: test (8.17) with the factor 3/2.
(8.16) needs degrees up to 3m-2 and is skipped here except where stated.
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from independent_check import Setup, count, mmul, madd, mT, mscale, diag_entries, F

def e124(su, t, m):
    N = su.N; Ent = diag_entries(N, t)
    D, Z, J = su.series(t, m)
    e1 = [count(D[k]) for k in range(m)]
    Qs = [su.Q(t, m, J[m], su.P[u]) for u in range(N)]
    e2 = [count(q) for q in Qs]
    Amrho = mmul(su.Apow(m), su.rho); e4 = []
    for u in range(N):
        for v in range(N):
            lhs = mmul(mmul(Qs[u], mT(su.P[v])), mT(su.S))
            rhs = mmul(mmul(su.P[u], Amrho), mT(su.P[v]))
            e4.append(count(madd(lhs, rhs, F(-3, 2) * t), Ent))
    s = lambda L: (sum(x[0] for x in L), sum(x[1] for x in L))
    return s(e1), s(e2), s(e4)

su4 = Setup(4); tot = [0, 0, 0]
for t in (1, 2):
    res = e124(su4, t, 17); print(f"r=4 m=17 t={t} (pos,neg) E1,E2,E4 = {res}", flush=True)
    for i in range(3): tot[i] += res[i][0]
print(f"r=4 positive counts E1,E2,E4 = {tot} (paper table 7576, 4374, 4860)", flush=True)
su5 = Setup(5)
print("r=5 t=2 m=16 paper-scheme (pos,neg) E1,E2,E4 =", e124(su5, 2, 16), flush=True)
