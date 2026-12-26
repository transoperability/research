#!/usr/bin/env python3
"""Standalone exhaustive verification for VITA_ASYNC_BN_SYMMETRY."""
import itertools, math

def hyperoctahedral_perms(N):
    states = list(range(1 << N))
    G = set()
    for perm in itertools.permutations(range(N)):
        for flip in range(1 << N):
            G.add(tuple(
                sum(((x >> old_i) & 1) << new_i for new_i, old_i in enumerate(perm)) ^ flip
                for x in states
            ))
    return G

def single_async_ssn(N, fn):
    return tuple(tuple(sorted(x ^ (1 << i) if fn(x)[i] != ((x >> i) & 1) else x for i in range(N))) for x in range(1 << N))

def sync_ssn(N, fn):
    return tuple(sum((1 << i) for i, b in enumerate(fn(x)) if b) for x in range(1 << N))

def general_async_ssn(N, fn):
    adj = []
    for x in range(1 << N):
        vals = fn(x)
        outs = set()
        for mask in range(1, 1 << N):
            y = x
            for i in range(N):
                if (mask >> i) & 1:
                    y = (y | (1 << i)) if vals[i] else (y & ~(1 << i))
            outs.add(y)
        adj.append(tuple(sorted(outs)))
    return tuple(adj)

def perm_ssn(ssn, g):
    if isinstance(ssn[0], int):
        res = [0] * len(ssn)
        for x in range(len(ssn)): res[g[x]] = g[ssn[x]]
        return tuple(res)
    res = [None] * len(ssn)
    for x in range(len(ssn)): res[g[x]] = tuple(sorted(g[y] for y in ssn[x]))
    return tuple(res)

def main():
    B2 = hyperoctahedral_perms(2)
    assert len(B2) == 8
    perms2 = list(itertools.permutations(range(4)))
    sync_viol = 0
    for P0 in [(), (0,), (1,), (0, 1)]:
        for P1 in [(), (0,), (1,), (0, 1)]:
            ss, a1s, gas = set(), set(), set()
            for t0 in range(1 << (1 << len(P0))):
                for t1 in range(1 << (1 << len(P1))):
                    def fn(x, t0=t0, t1=t1, P0=P0, P1=P1):
                        i0 = sum(((x >> v) & 1) << k for k, v in enumerate(P0))
                        i1 = sum(((x >> v) & 1) << k for k, v in enumerate(P1))
                        return [(t0 >> i0) & 1, (t1 >> i1) & 1]
                    ss.add(sync_ssn(2, fn)); a1s.add(single_async_ssn(2, fn)); gas.add(general_async_ssn(2, fn))
            adm_s = {g for g in perms2 if all(perm_ssn(s, g) in ss for s in ss)}
            adm_a1 = {g for g in perms2 if all(perm_ssn(s, g) in a1s for s in a1s)}
            adm_ga = {g for g in perms2 if all(perm_ssn(s, g) in gas for s in gas)}
            if not (adm_s <= B2): sync_viol += 1
            assert adm_a1 <= B2 and adm_ga <= B2
    assert sync_viol == 10

    B3 = hyperoctahedral_perms(3)
    assert len(B3) == 48
    perms3 = list(itertools.permutations(range(8)))
    q3_edges = frozenset((u, u ^ (1 << i)) for u in range(8) for i in range(3))
    aut_q3 = {g for g in perms3 if all((g[u], g[v]) in q3_edges for (u, v) in q3_edges)}
    assert aut_q3 == B3

    # N=3 repeated-input (0<-0, 1<-0, 2<-0): sync=1152 vs async1=16 <= B3
    sr, ar = set(), set()
    for b0, b1, b2 in itertools.product(range(4), repeat=3):
        def fn(x, b0=b0, b1=b1, b2=b2):
            v = x & 1
            return [0 if b==0 else (1 if b==1 else (v if b==2 else 1-v)) for b in (b0,b1,b2)]
        sr.add(sync_ssn(3, fn)); ar.add(single_async_ssn(3, fn))
    adm_sr = {g for g in perms3 if all(perm_ssn(s, g) in sr for s in sr)}
    adm_ar = {g for g in perms3 if all(perm_ssn(s, g) in ar for s in ar)}
    assert len(adm_sr) == 1152 and len(adm_ar) == 16 and adm_ar <= B3

    # N=3 Segre product-Bernoulli manifold preservation
    qs = []
    for p0, p1, p2 in [(0.11, 0.23, 0.41), (0.37, 0.61, 0.19)]:
        qs.append([(p0 if x&1 else 1-p0)*(p1 if x&2 else 1-p1)*(p2 if x&4 else 1-p2) for x in range(8)])
    segre = set()
    for g in perms3:
        ok = True
        for q in qs:
            qp = [0.0]*8
            for x in range(8): qp[g[x]] = q[x]
            m0 = sum(qp[x] for x in range(8) if x&1)
            m1 = sum(qp[x] for x in range(8) if x&2)
            m2 = sum(qp[x] for x in range(8) if x&4)
            for x in range(8):
                if abs(qp[x] - (m0 if x&1 else 1-m0)*(m1 if x&2 else 1-m1)*(m2 if x&4 else 1-m2)) > 1e-11:
                    ok = False; break
            if not ok: break
        if ok: segre.add(g)
    assert segre == B3
    print("VITA_ASYNC_BN_SYMMETRY_PASS n2_all16=ok n3_rep=1152->16 n3_segre=48")

if __name__ == "__main__":
    main()
