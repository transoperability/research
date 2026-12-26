#!/usr/bin/env python3
"""Standalone exact verifier for MATHEMATICA_L_EXTENDABLE_FREUDENTHAL."""
import argparse, itertools, json, pathlib
from fractions import Fraction

def r_half(u_num):
    r = u_num % 4
    if r == 0 or r == 2:
        return u_num
    return u_num + 1 if r == 1 else u_num - 1

def r_one(u_num):
    r = u_num % 4
    if r == 0 or r == 2:
        return u_num
    return u_num - 1 if r == 1 else u_num + 1

def parse_pts(d):
    return {tuple(int(c) for c in k.split(",")): int(v) for k, v in d.items()}

def reflected_simplices(n, T_mask, z):
    simps = set()
    for perm in itertools.permutations(range(n)):
        verts = []
        r = [0] * n
        for step in range(n + 1):
            u = tuple(z[i] + ((1 - r[i]) if ((T_mask >> i) & 1) else r[i]) for i in range(n))
            verts.append(u)
            if step < n:
                r[perm[step]] = 1
        simps.add(frozenset(verts))
    return simps

def induced_face(simps, fixed):
    dim_pts = len(next(iter(simps))) - len(fixed)
    return {
        frozenset(v for v in s if all(v[ax] == val for ax, val in fixed.items()))
        for s in simps
    } - {frozenset()}

def check_freudenthal():
    # Exact trace check for n=3 (64 pairs) and n=4 (256 pairs across 3-face and 2-face)
    for n, w, fixed in [
        (3, (1, 0, 0), {0: 1}),
        (4, (1, 0, 0, 0), {0: 1}),
        (4, (1, 1, 0, 0), {0: 1, 1: 1}),
    ]:
        free = [i for i in range(n) if i not in fixed]
        target_pts = (n + 1) - len(fixed)
        cnt = 0
        for t1 in range(1 << n):
            tr1 = {sub for sub in induced_face(reflected_simplices(n, t1, (0,)*n), fixed) if len(sub) == target_pts}
            for t2 in range(1 << n):
                tr2 = {sub for sub in induced_face(reflected_simplices(n, t2, w), fixed) if len(sub) == target_pts}
                xor_ok = all((((t1 >> i) & 1) ^ ((t1 >> j) & 1)) == (((t2 >> i) & 1) ^ ((t2 >> j) & 1))
                             for i in free for j in free if i < j)
                assert (tr1 == tr2) == xor_ok, f"XOR law mismatch at n={n}, t1={t1}, t2={t2}"
                if xor_ok:
                    cnt += 1
        assert cnt > 0
    # Verify exact compatible 8-tuple count on {0,1,2}^3 (8192 = 2^13; 32 equivalence classes)
    p_of = [(0,0,0), (0,1,1), (1,0,1), (1,1,0)]
    cls_cnt = 0
    for tup in itertools.product(range(4), repeat=8):
        ok = True
        for a, b, c in itertools.product([0, 1], repeat=3):
            ci = 4*a + 2*b + c
            if a == 0 and p_of[tup[ci]][0] != p_of[tup[4 + 2*b + c]][0]: ok = False; break
            if b == 0 and p_of[tup[ci]][1] != p_of[tup[4*a + 2 + c]][1]: ok = False; break
            if c == 0 and p_of[tup[ci]][2] != p_of[tup[4*a + 2*b + 1]][2]: ok = False; break
        if ok:
            cls_cnt += 1
    assert cls_cnt == 32
    compat_families = cls_cnt * (1 << 8)
    print(f"FREUDENTHAL_XOR_N3_N4_PASS compat_classes={cls_cnt} compat_families={compat_families}")

def is_integrally_convex_exact(f):
    pts = sorted(f.keys())
    for i, x in enumerate(pts):
        for y in pts[i+1:]:
            rhs = f[x] + f[y]
            odd = [k for k in range(3) if (x[k] + y[k]) % 2 == 1]
            if not odd:
                mp = tuple((x[k] + y[k]) // 2 for k in range(3))
                if mp not in f or 2 * f[mp] > rhs:
                    return False
            elif len(odd) == 1:
                k = odd[0]
                v0 = tuple(((x[j] + y[j]) // 2 if j != k else (x[j] + y[j] - 1) // 2) for j in range(3))
                v1 = tuple(((x[j] + y[j]) // 2 if j != k else (x[j] + y[j] + 1) // 2) for j in range(3))
                if v0 not in f or v1 not in f or f[v0] + f[v1] > rhs:
                    return False
            elif len(odd) == 2:
                k1, k2 = odd
                base = [(x[j] + y[j]) // 2 for j in range(3)]
                sq = []
                for d1 in (0, 1):
                    for d2 in (0, 1):
                        v = list(base); v[k1] += d1; v[k2] += d2
                        sq.append(tuple(v))
                if any(v not in f for v in sq):
                    return False
                if min(f[sq[0]] + f[sq[3]], f[sq[1]] + f[sq[2]]) > rhs:
                    return False
            else:
                z = tuple((x[k] + y[k] - 1) // 2 for k in range(3))
                if any(tuple(z[k]+b[k] for k in range(3)) not in f for b in itertools.product([0, 1], repeat=3)):
                    return False
                best = min(
                    min(f[tuple(z[k]+b[k] for k in range(3))] + f[tuple(z[k]+(1-b[k]) for k in range(3))]
                        for b in [(0,0,0),(0,0,1),(0,1,0),(1,0,0)]),
                    Fraction(sum(f[tuple(z[k]+b[k] for k in range(3))] for b in [(0,0,0),(0,1,1),(1,0,1),(1,1,0)]), 2),
                    Fraction(sum(f[tuple(z[k]+b[k] for k in range(3))] for b in [(1,1,1),(1,0,0),(0,1,0),(0,0,1)]), 2),
                )
                if best > rhs:
                    return False
    return True

def valid_d_convex_masks(f, cube_z):
    pts = list(itertools.product([0, 1], repeat=3))
    inter = [x for x in pts if tuple(cube_z[k]+x[k] for k in range(3)) in f]
    if not inter:
        return None
    ok = []
    for t in range(8):
        good = True
        for x in inter:
            gx = tuple(cube_z[k]+x[k] for k in range(3))
            for y in inter:
                gy = tuple(cube_z[k]+y[k] for k in range(3))
                m1 = tuple(max(x[k],y[k]) if ((t>>k)&1) else min(x[k],y[k]) for k in range(3))
                m2 = tuple(min(x[k],y[k]) if ((t>>k)&1) else max(x[k],y[k]) for k in range(3))
                gm1 = tuple(cube_z[k]+m1[k] for k in range(3))
                gm2 = tuple(cube_z[k]+m2[k] for k in range(3))
                if gm1 not in f or gm2 not in f or f[gx] + f[gy] < f[gm1] + f[gm2]:
                    good = False
                    break
            if not good:
                break
        if good:
            ok.append(t)
    return ok

def check_witnesses():
    w = json.loads(pathlib.Path("witnesses/l_extendable_witnesses.json").read_text())
    # 1. Verify f12 (Separation 2B: 12-pt 2-cube finite box)
    f12 = parse_pts(w["f12_2cube_box_separation_2B"]["values"])
    assert len(f12) == 12
    assert is_integrally_convex_exact(f12), "f12 failed integral convexity"
    for z in itertools.product([-1, 0, 1], [-1, 0, 1], [-1, 0, 1, 2]):
        vm = valid_d_convex_masks(f12, z)
        if vm is not None:
            assert len(vm) > 0, f"f12 cube {z} is not D-convex"
    m0 = valid_d_convex_masks(f12, (0, 0, 0))
    m1 = valid_d_convex_masks(f12, (0, 0, 1))
    assert m0 == [1, 6] and m1 == [0, 7], f"Unexpected masks {m0}, {m1}"
    # Verify face incompatibility across x_2 = 1 (parity p2 = b0 ^ b1)
    p2_0 = {((t >> 0) & 1) ^ ((t >> 1) & 1) for t in m0}
    p2_1 = {((t >> 0) & 1) ^ ((t >> 1) & 1) for t in m1}
    assert p2_0 == {1} and p2_1 == {0}

    # 2. Verify g125 (Separation 2A: L-extendable on [0,2]^3 yet NOT locally D-convex on cube (0,0,0))
    g = parse_pts(w["g125_halfgrid_separation_2A"]["values"])
    H = sorted(g.keys())
    assert len(H) == 125 and min(g.values()) == -1 and max(g.values()) == 18
    for i, p in enumerate(H):
        for q in H[i+1:]:
            mh = tuple(r_half(p[k] + q[k]) // 2 for k in range(3))
            m1_pt = tuple(r_one(p[k] + q[k]) // 2 for k in range(3))
            assert g[p] + g[q] >= g[mh] + g[m1_pt], f"1/2 UJ failed at {p}, {q}"
    f27 = {tuple(c // 2 for c in p): v for p, v in g.items() if all(c % 2 == 0 for c in p)}
    assert len(f27) == 27 and is_integrally_convex_exact(f27), "f27 failed integral convexity"
    assert valid_d_convex_masks(f27, (0, 0, 0)) == [], "f27 cube (0,0,0) unexpectedly D-convex!"
    print("MATHEMATICA_L_EXTENDABLE_WITNESSES_PASS")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    check_freudenthal()
    check_witnesses()
    print("MATHEMATICA_L_EXTENDABLE_FREUDENTHAL_PASS")
