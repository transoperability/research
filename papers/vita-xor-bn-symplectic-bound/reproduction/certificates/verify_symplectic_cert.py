#!/usr/bin/env python3
import random
from collections import Counter
from certificates.r2_vita_xor_bn import smith_invariant_factors_f2, p_deg, make_complement, cycle_edges, sample_k_regular

# 1. Exact K_3 and exhaustive n=7 (4-reg) and n=8 (5-reg)
K3 = [[0,1,1],[1,0,1],[1,1,0]]
assert len(smith_invariant_factors_f2(K3)) >= 2

for A in [
    make_complement(7, cycle_edges(list(range(7)))),
    make_complement(7, cycle_edges([0,1,2,3]) + cycle_edges([4,5,6])),
    make_complement(8, cycle_edges(list(range(8)))),
    make_complement(8, cycle_edges([0,1,2,3,4]) + cycle_edges([5,6,7])),
    make_complement(8, cycle_edges([0,1,2,3]) + cycle_edges([4,5,6,7])),
]:
    invs = smith_invariant_factors_f2(A)
    assert len(invs) >= 2 and p_deg(invs[-1]) <= (len(A)//2) + 1

# 2. Check V0 = W / (W cap <1>) paired invariant factors on random 3/4/5-reg graphs
rng = random.Random(20261127)
for k, n in [(3, 6), (3, 8), (4, 7), (4, 9), (5, 8), (5, 10)]:
    lim = (n // 2) + 1 if n % 2 == 0 else (n + 1) // 2
    for _ in range(30):
        A = sample_k_regular(n, k, rng)
        invs = smith_invariant_factors_f2(A)
        assert len(invs) >= 2 and p_deg(invs[-1]) <= lim
        m_dim = (n - 2) if (n % 2 == 0) else (n - 1)
        bar_A = [[0]*m_dim for _ in range(m_dim)]
        for j in range(1, m_dim + 1):
            col = [A[r][0] ^ A[r][j] for r in range(n)]
            off = col[n - 1] if (n % 2 == 0) else 0
            for i in range(1, m_dim + 1): bar_A[i - 1][j - 1] = col[i] ^ off
        cnts = Counter(smith_invariant_factors_f2(bar_A))
        assert all(v % 2 == 0 for v in cnts.values())

print("VITA_SYMPLECTIC_CERT_PASS: paired V0 invariant factors & u_min>=2 verified across all families")
