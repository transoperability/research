#!/usr/bin/env python3
"""Exact rational certificates for loopless graph targets."""

import sys
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, gcd


def fail(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def charpoly_n(M):
    n = len(M)
    c = [Fraction(1)] + [Fraction(0)] * n
    B = [[Fraction(1 if i == j else 0) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        MB = [[sum(M[i][t] * B[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        tr = sum(MB[i][i] for i in range(n))
        ck = -tr / Fraction(k)
        c[k] = ck
        B = [[MB[i][j] + (ck if i == j else Fraction(0)) for j in range(n)] for i in range(n)]
    return c


def num_pos_eigs(M):
    c = charpoly_n(M)
    nz = [x for x in c if x != 0]
    return sum(1 for i in range(len(nz) - 1) if (nz[i] > 0) != (nz[i + 1] > 0))


def hom_K_loopless(k, M):
    n = len(M)
    if k > n:
        return 0
    if k == 1:
        return n
    cnt = sum(
        1
        for comb_v in combinations(range(n), k)
        if all(M[a][b] for a, b in combinations(comb_v, 2))
    )
    return factorial(k) * cnt


def weighted_clique_loopless_sub(subM, weights, t):
    n = len(subM)
    tot = Fraction(0)
    for comb_v in combinations(range(n), t):
        if all(subM[u][v] == 1 for u, v in combinations(comb_v, 2)):
            prod = Fraction(1)
            for u in comb_v:
                prod *= Fraction(weights[u])
            tot += Fraction(factorial(t)) * prod
    return tot


def weighted_clique_WA(t, W, A, fugs):
    k = len(W)
    wf = [Fraction(W[i]) * Fraction(fugs[i]) for i in range(k)]
    tot = Fraction(0)

    def rec(i, rem, ways, prod_val, cs):
        nonlocal tot
        if i == k:
            if rem == 0:
                edge_p = Fraction(1)
                for u in range(k):
                    if cs[u] >= 2:
                        edge_p *= Fraction(A[u][u]) ** (cs[u] * (cs[u] - 1) // 2)
                    for v in range(u + 1, k):
                        if cs[u] and cs[v]:
                            edge_p *= Fraction(A[u][v]) ** (cs[u] * cs[v])
                tot += ways * prod_val * edge_p
            return
        max_c = rem if A[i][i] > 0 else min(1, rem)
        for c in range(max_c + 1):
            if c > 0 and wf[i] == 0:
                continue
            cs[i] = c
            rec(i + 1, rem - c, ways * comb(rem, c), prod_val * (wf[i] ** c), cs)
            cs[i] = 0

    rec(0, t, 1, Fraction(1), [0] * k)
    return tot


def check_ratio(ds, hG, M, kc):
    for d1 in set(ds):
        if d1 not in kc:
            kc[d1] = hom_K_loopless(d1, M)
        if kc[d1] == 0:
            return True
    L = 1
    for d1 in ds:
        L = L * d1 // gcd(L, d1)
    rhs = 1
    for d1 in ds:
        rhs *= kc[d1] ** (L // d1)
    return (hG ** L) >= rhs


def check_p3_holds(M):
    dm = [sum(row) for row in M]
    h_p3 = sum(d * d for d in dm)
    return check_ratio([2, 3, 2], h_p3, M, {})


def check_k4free_spectral_yes(M):
    if not check_p3_holds(M):
        return False
    hk3 = hom_K_loopless(3, M)
    if hk3 == 0:
        return True
    lo = Fraction(0)
    hi = Fraction(hk3)
    for _ in range(40):
        mid = (lo + hi) / Fraction(2)
        if mid * mid * mid <= hk3:
            lo = mid
        else:
            hi = mid
    c = charpoly_n(M)
    n = 6
    shifted = [Fraction(0)] * (n + 1)
    for k in range(n + 1):
        deg = n - k
        ck = c[k]
        if ck == 0:
            continue
        hp = Fraction(1)
        for j in range(deg + 1):
            shifted[n - (deg - j)] += ck * comb(deg, j) * hp
            hp *= hi
    nz = [x for x in shifted if x != 0]
    roots_gt_hi = sum(1 for i in range(len(nz) - 1) if (nz[i] > 0) != (nz[i + 1] > 0))
    if roots_gt_hi < 1:
        return False
    Mpow = [row[:] for row in M]
    hk2 = hom_K_loopless(2, M)
    for k in range(2, 36):
        Mpow = [[sum(Mpow[i][t] * M[t][j] for t in range(6)) for j in range(6)] for i in range(6)]
        h_path = sum(Mpow[i][j] for i in range(6) for j in range(6))
        if (h_path ** 3) < (hk2 ** 3) * (hk3 ** (k - 1)):
            return False
        if k >= 3:
            tr_k = sum(Mpow[i][i] for i in range(6))
            if (tr_k ** 3) < (hk3 ** k):
                return False
    return True


def check_core_join_2spin(M):
    apex = [i for i in range(6) if sum(M[i]) == 5]
    if not apex:
        return None
    rest = [i for i in range(6) if i not in apex]
    r = len(apex)
    H = [[M[a][b] for b in rest] for a in rest]
    h1 = len(rest)
    if any(H[a][b] and H[b][c] and H[a][c] for a in range(h1) for b in range(a + 1, h1) for c in range(b + 1, h1)):
        return None
    h2 = sum(H[a][b] for a in range(h1) for b in range(h1))
    if h2 == 0:
        return None
    c_val = Fraction(2 * h2, h1 * h1)
    if c_val > 1:
        return None
    sz = r + 2
    w = [Fraction(1)] * r + [Fraction(h1, 2), Fraction(h1, 2)]
    WA = [[Fraction(0)] * sz for _ in range(sz)]
    for i in range(sz):
        for j in range(sz):
            if i == j:
                continue
            WA[i][j] = w[i] * c_val if (i >= r and j >= r) else w[i]
    if num_pos_eigs(WA) > 1:
        return None
    if h2 <= h1:
        return "ClassA"
    if h1 == 4 and h2 == 6 and sorted(sum(row) for row in H) == [1, 1, 2, 2]:
        return "ClassB"
    return None


def exact_lu_stars_ok(degs_M, hk2, clq_M, omega):
    for l in range(2, omega):
        hs = sum(d ** l for d in degs_M)
        if (hs ** (2 * (l + 1))) < (hk2 ** (l * (l + 1))) * (clq_M[l + 1] ** 2):
            return False
    return True


def exact_lu_peel_gap_ok(z_frac, d_int, l, hk2, clq_full, d_full):
    L = d_int * d_full // gcd(d_int, d_full)
    if (l * L) % 2 != 0:
        L *= 2
    lhs = z_frac ** (L // d_int)
    rhs = (Fraction(hk2) ** ((l * L) // 2)) * (Fraction(clq_full) ** (L // d_full))
    return lhs >= rhs


def check_classD_gen(M):
    degs_M = [sum(r) for r in M]
    clq_M = {k: hom_K_loopless(k, M) for k in range(1, 7)}
    omega = max(k for k in range(1, 7) if clq_M[k] > 0)
    hk2 = clq_M[2]
    if not exact_lu_stars_ok(degs_M, hk2, clq_M, omega):
        return False
    for s_sz in (5, 4):
        for S in combinations(range(6), s_sz):
            subM = [[M[i][j] for j in S] for i in S]
            if num_pos_eigs(subM) > 1:
                continue
            if any(hom_K_loopless(k, subM) < clq_M[k] for k in range(3, omega + 1)):
                continue
            ok = True
            for l in range(1, omega):
                weights = [degs_M[i] ** l for i in S]
                for dp in range(1, omega - l):
                    d_int, d_full = dp + 1, dp + l + 1
                    z = weighted_clique_loopless_sub(subM, weights, d_int)
                    if z == 0 or not exact_lu_peel_gap_ok(z, d_int, l, hk2, clq_M[d_full], d_full):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                return True
    return False


def is_k2_disjoint_k1(MH):
    return len(MH) == 3 and sum(MH[a][b] for a in range(3) for b in range(a + 1, 3)) == 1


def is_p3_graph(MH):
    return len(MH) == 3 and sorted(sum(row) for row in MH) == [1, 1, 2]


def check_classA2_double_surrogate(M):
    clq_M = {k: hom_K_loopless(k, M) for k in range(1, 7)}
    omega = max(k for k in range(1, 7) if clq_M[k] > 0)
    for S1 in combinations(range(6), 3):
        S2 = [x for x in range(6) if x not in S1]
        if not all(M[u][v] == 1 for u in S1 for v in S2):
            continue
        M1 = [[M[u][v] for v in S1] for u in S1]
        M2 = [[M[u][v] for v in S2] for u in S2]
        types = []
        for MH in (M1, M2):
            if is_k2_disjoint_k1(MH):
                types.append(Fraction(4, 9))
            elif is_p3_graph(MH):
                types.append(Fraction(8, 9))
            else:
                types.append(None)
        if None in types:
            continue
        c1, c2 = types
        W = [Fraction(3, 2)] * 4
        A = [
            [Fraction(0), c1, Fraction(1), Fraction(1)],
            [c1, Fraction(0), Fraction(1), Fraction(1)],
            [Fraction(1), Fraction(1), Fraction(0), c2],
            [Fraction(1), Fraction(1), c2, Fraction(0)],
        ]
        WA = [[W[i] * A[i][j] for j in range(4)] for i in range(4)]
        if num_pos_eigs(WA) > 1:
            continue
        if any(weighted_clique_WA(k, W, A, [1, 1, 1, 1]) < clq_M[k] for k in range(1, omega + 1)):
            continue
        return True
    return False


def check_classE_6(M):
    degs_M = [sum(r) for r in M]
    clq_M = {k: hom_K_loopless(k, M) for k in range(1, 7)}
    omega = max(k for k in range(1, 7) if clq_M[k] > 0)
    hk2 = clq_M[2]
    if not exact_lu_stars_ok(degs_M, hk2, clq_M, omega):
        return False
    for s_sz in (5, 4):
        for S in combinations(range(6), s_sz):
            for r in range(1, s_sz):
                for C in combinations(S, r):
                    H = [x for x in S if x not in C]
                    if not all(M[c][h] == 1 for c in C for h in H):
                        continue
                    MH = [[M[i][j] for j in H] for i in H]
                    h1 = len(H)
                    h2 = hom_K_loopless(2, MH)
                    h3 = hom_K_loopless(3, MH)
                    if h3 > 0 or h2 == 0:
                        continue
                    is_p4 = (h1 == 4 and h2 == 6 and sorted(sum(row) for row in MH) == [1, 1, 2, 2])
                    is_p3 = (h1 == 3 and h2 == 4 and sorted(sum(row) for row in MH) == [1, 1, 2])
                    if h2 > h1 and not is_p4 and not is_p3:
                        continue
                    c_val = Fraction(h2, 2) / (Fraction(h1, 2) ** 2)
                    if c_val > 1:
                        continue
                    sz = len(C) + 2
                    W = [Fraction(1)] * len(C) + [Fraction(h1, 2), Fraction(h1, 2)]
                    A = [[Fraction(0)] * sz for _ in range(sz)]
                    for i in range(len(C)):
                        for j in range(len(C)):
                            A[i][j] = Fraction(M[C[i]][C[j]])
                        A[i][len(C)] = A[len(C)][i] = Fraction(1)
                        A[i][len(C) + 1] = A[len(C) + 1][i] = Fraction(1)
                    A[len(C)][len(C) + 1] = A[len(C) + 1][len(C)] = c_val
                    WA = [[W[i] * A[i][j] for j in range(sz)] for i in range(sz)]
                    if num_pos_eigs(WA) > 1:
                        continue
                    if any(weighted_clique_WA(k, W, A, [1] * sz) < clq_M[k] for k in range(3, omega + 1)):
                        continue
                    d_h = min(degs_M[h] for h in H)
                    ok = True
                    for l in range(1, omega):
                        fugs = [Fraction(degs_M[c] ** l) for c in C] + [Fraction(d_h ** l), Fraction(d_h ** l)]
                        for dp in range(1, omega - l):
                            d_int, d_full = dp + 1, dp + l + 1
                            z = weighted_clique_WA(d_int, W, A, fugs)
                            if z == 0 or not exact_lu_peel_gap_ok(z, d_int, l, hk2, clq_M[d_full], d_full):
                                ok = False
                                break
                        if not ok:
                            break
                    if ok:
                        return True
    return False


def check_classE_6_AMGM(M):
    degs_M = [sum(r) for r in M]
    clq_M = {k: hom_K_loopless(k, M) for k in range(1, 7)}
    omega = max(k for k in range(1, 7) if clq_M[k] > 0)
    hk2 = clq_M[2]
    if not exact_lu_stars_ok(degs_M, hk2, clq_M, omega):
        return False
    for s_sz in (5, 4):
        for S in combinations(range(6), s_sz):
            for r in range(1, s_sz):
                for C in combinations(S, r):
                    H = [x for x in S if x not in C]
                    if len(H) != 3 or not all(M[c][h] == 1 for c in C for h in H):
                        continue
                    MH = [[M[i][j] for j in H] for i in H]
                    hedges = [(H[i], H[j]) for i in range(3) for j in range(i + 1, 3) if MH[i][j]]
                    if len(hedges) != 1:
                        continue
                    u_e, v_e = hedges[0]
                    ok = True
                    sz = len(C) + 2
                    for l in range(0, omega):
                        wH = Fraction(sum(degs_M[h] ** l for h in H), 2)
                        a_sq = Fraction((degs_M[u_e] ** l) * (degs_M[v_e] ** l))
                        c_val = a_sq / (wH * wH)
                        if c_val > 1:
                            ok = False
                            break
                        W = [Fraction(degs_M[c] ** l) for c in C] + [wH, wH]
                        A = [[Fraction(0)] * sz for _ in range(sz)]
                        for i in range(len(C)):
                            for j in range(len(C)):
                                A[i][j] = Fraction(M[C[i]][C[j]])
                            A[i][len(C)] = A[len(C)][i] = Fraction(1)
                            A[i][len(C) + 1] = A[len(C) + 1][i] = Fraction(1)
                        A[len(C)][len(C) + 1] = A[len(C) + 1][len(C)] = c_val
                        WA = [[W[i] * A[i][j] for j in range(sz)] for i in range(sz)]
                        if num_pos_eigs(WA) > 1:
                            ok = False
                            break
                        if l == 0:
                            if any(weighted_clique_WA(k, W, A, [1] * sz) < clq_M[k] for k in range(3, omega + 1)):
                                ok = False
                                break
                        else:
                            for dp in range(1, omega - l):
                                d_int, d_full = dp + 1, dp + l + 1
                                z = weighted_clique_WA(d_int, W, A, [1] * sz)
                                if z == 0 or not exact_lu_peel_gap_ok(z, d_int, l, hk2, clq_M[d_full], d_full):
                                    ok = False
                                    break
                            if not ok:
                                break
                    if ok:
                        return True
    return False


def verify_class_T2_certificate(M, y, S, m_S):
    """
    Exact Q-verification of Two-Level Tarski Tree-Vector 2-Core Peeling (Class T2)
    for a simple loopless 6-vertex graph M with omega(M) = 4.

    Certificate:
      - y: 6-tuple of nonnegative Fractions (depth >= 2 rooted-subtree lower bound).
      - S: induced AF core vertex subset (|S| in {4, 5}, n_+(M[S]) <= 1).
      - m_S: |S|-tuple of nonnegative Fractions satisfying m_S[k] <= min(w1[S[k]], y[S[k]]).
    """
    hk2 = hom_K_loopless(2, M)
    hk3 = hom_K_loopless(3, M)
    hk4 = hom_K_loopless(4, M)
    hk5 = hom_K_loopless(5, M)
    if hk4 == 0 or hk5 > 0:
        return False
    degs = [sum(r) for r in M]
    if any(yi < 0 for yi in y) or any(mi < 0 for mi in m_S):
        return False

    # 1. Five Tarski sub-invariance inequalities for all i in 0..5 (exact integer powers, 0 roots):
    for i in range(6):
        Md_i = sum(M[i][j] * degs[j] for j in range(6))
        if (Fraction(Md_i) ** 6) < (Fraction(hk2) ** 3) * (Fraction(hk3) ** 2) * (y[i] ** 6):
            return False
        My_i = sum(M[i][j] * y[j] for j in range(6))
        if (My_i ** 3) < Fraction(hk3) * (y[i] ** 3):
            return False
        Md2_i = sum(M[i][j] * degs[j] * degs[j] for j in range(6))
        if (Fraction(Md2_i) ** 4) < (Fraction(hk2) ** 4) * Fraction(hk4) * (y[i] ** 4):
            return False
        Mdy_i = sum(M[i][j] * degs[j] * y[j] for j in range(6))
        if (Mdy_i ** 4) < (Fraction(hk2) ** 2) * Fraction(hk4) * (y[i] ** 4):
            return False
        My2_i = sum(M[i][j] * y[j] * y[j] for j in range(6))
        if (My2_i ** 4) < Fraction(hk4) * (y[i] ** 4):
            return False

    # 2. Small stars P_3 and K_{1,3}:
    if not check_p3_holds(M):
        return False
    if (Fraction(sum(d ** 3 for d in degs)) ** 4) < (Fraction(hk2) ** 6) * Fraction(hk4):
        return False

    # 3. Five root-closure inequalities for all trees of diameter >= 3:
    if (sum(degs[i] * y[i] for i in range(6)) ** 6) < (Fraction(hk2) ** 3) * (Fraction(hk3) ** 2):
        return False
    if (sum(y[i] ** 2 for i in range(6)) ** 3) < Fraction(hk3):
        return False
    if (sum((degs[i] ** 2) * y[i] for i in range(6)) ** 4) < (Fraction(hk2) ** 4) * Fraction(hk4):
        return False
    if (sum(degs[i] * (y[i] ** 2) for i in range(6)) ** 4) < (Fraction(hk2) ** 2) * Fraction(hk4):
        return False
    if (sum(y[i] ** 3 for i in range(6)) ** 4) < Fraction(hk4):
        return False

    # 4. 2-core AF submatrix M[S] & weighted triangle domination:
    subM = [[M[i][j] for j in S] for i in S]
    if num_pos_eigs(subM) > 1:
        return False
    if hom_K_loopless(3, subM) < hk3 or hom_K_loopless(4, subM) < hk4:
        return False
    for k, u in enumerate(S):
        if (m_S[k] ** 2) * Fraction(hk2) > Fraction(degs[u] ** 2):
            return False
        if m_S[k] > y[u]:
            return False
    z3 = weighted_clique_loopless_sub(subM, m_S, 3)
    if (z3 ** 4) < (Fraction(hk4) ** 3):
        return False
    return True


T2_CERTIFICATES = {
    # mask=5873 (mult=120): K_4 ({1,2,3,4}) + pendant path P_2 (0-5 attached at 1)
    5873: (
        (
            Fraction(31, 100),
            Fraction(87, 100),
            Fraction(86, 100),
            Fraction(86, 100),
            Fraction(86, 100),
            Fraction(4, 100),
        ),
        (1, 2, 3, 4),
        (Fraction(87, 100), Fraction(3, 4), Fraction(3, 4), Fraction(3, 4)),
    ),
    # mask=5950 (mult=180): K_4 ({0,2,3,4}) + chordless ear 0-5-1-2
    5950: (
        (
            Fraction(95, 100),
            Fraction(49, 100),
            Fraction(95, 100),
            Fraction(89, 100),
            Fraction(89, 100),
            Fraction(49, 100),
        ),
        (0, 2, 3, 4),
        (Fraction(94, 100), Fraction(94, 100), Fraction(70, 100), Fraction(70, 100)),
    ),
}


def build_orbits_6():
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    pair_idx = {e: idx for idx, e in enumerate(pairs)}
    perm_maps = []
    for p in permutations(range(6)):
        mp = [0] * 15
        for idx, (i, j) in enumerate(pairs):
            a, b = p[i], p[j]
            if a > b:
                a, b = b, a
            mp[idx] = pair_idx[(a, b)]
        perm_maps.append(mp)
    k4_masks = [
        sum(1 << pair_idx[(c[i], c[j])] for i in range(4) for j in range(i + 1, 4))
        for c in combinations(range(6), 4)
    ]
    visited = bytearray(1 << 15)
    orbits = []
    for mask in range(1 << 15):
        if visited[mask]:
            continue
        orb = set()
        for mp in perm_maps:
            nm = 0
            m = mask
            while m:
                lsb = m & -m
                nm |= 1 << mp[lsb.bit_length() - 1]
                m ^= lsb
            orb.add(nm)
        for nm in orb:
            visited[nm] = 1
        orbits.append((mask, len(orb), any((mask & km) == km for km in k4_masks)))
    return pairs, orbits


def mask_to_M(mask, pairs):
    M = [[0] * 6 for _ in range(6)]
    for b, (i, j) in enumerate(pairs):
        if (mask >> b) & 1:
            M[i][j] = M[j][i] = 1
    return M


def run_negative_controls(pairs):
    neg_ok = 0

    # NC1: K_4 + K_2 fails P_3 and is rejected by Class T2
    M_nc1 = [[0] * 6 for _ in range(6)]
    for i, j in combinations(range(4), 2):
        M_nc1[i][j] = M_nc1[j][i] = 1
    M_nc1[4][5] = M_nc1[5][4] = 1
    y_dummy = (Fraction(1, 2),) * 6
    if (not check_p3_holds(M_nc1)) and (not verify_class_T2_certificate(M_nc1, y_dummy, (0, 1, 2, 3), (Fraction(1, 2),) * 4)):
        neg_ok += 1
    else:
        fail("NC1 failed")

    # NC2: Corrupting y[1] of mask=5873 from 87/100 to 95/100 must violate Tarski inequality (5)
    M_5873 = mask_to_M(5873, pairs)
    y_bad = (
        Fraction(31, 100),
        Fraction(95, 100),
        Fraction(86, 100),
        Fraction(86, 100),
        Fraction(86, 100),
        Fraction(4, 100),
    )
    if not verify_class_T2_certificate(M_5873, y_bad, (1, 2, 3, 4), (Fraction(87, 100), Fraction(3, 4), Fraction(3, 4), Fraction(3, 4))):
        neg_ok += 1
    else:
        fail("NC2 failed to reject corrupted y[1]=95/100")

    # NC3: K_1 v (K_2 U K_3) (mask=5919) must be rejected by Class T2 on every 4-subset S
    M_5919 = mask_to_M(5919, pairs)
    if all(not verify_class_T2_certificate(M_5919, y_dummy, S, (Fraction(1, 2),) * 4) for S in combinations(range(6), 4)):
        neg_ok += 1
    else:
        fail("NC3 failed to reject mask=5919")

    if neg_ok != 3:
        fail(f"negative_control={neg_ok}/3 != 3/3")
    return neg_ok


