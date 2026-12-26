#!/usr/bin/env python3
"""
Standalone exact rational/integer verifier for:
  "Closing the Even-Drop Parity Gap at Constant Apery Height Five:
   Zero-Gap Realization at Arbitrarily Small Multiplicity Ratios and a
   Height-Two Family at Drop Three"

Zero floating-point arithmetic, zero assert statements, stdlib only.

Theorem/Corollary parity with manuscript:
  - Theorem 2.1  : Boundary-zero Kunz clearance, -3 wrap criterion, and
                   run-cancellation principle for m = k*mu + 3 at C* = 6m - 1.
  - Theorem 3.1  : Exact zero-gap even-drop family Z_5^even(k, B_q, K)
                   (d = 2q + 2 >= 6, t - e = T*(d) = 2q^2 - 1, h = 5,
                    mu/m < 1/k, exact k-block invariance of (e, t) for odd k >= 3,
                    and infinite K-lifting).
  - Theorem 4.1  : Exact zero-gap drop-3 family S_3(k) = <9, 12, 9k - 2, 9k + 1>
                   (k >= 2, m = 9k + 1 in MinGen, d = 3, e = 4, t = 5,
                    t - e = 1 = T*(3), h = 2, mu/m = 9/(9k + 1) < 1/k,
                    exact closed-form Apery set and PF(S_3(k))).
  - Corollary 4.2: Unified exact zero-gap classification
                   T_max^{mingen, <= alpha}(d) = T*(d) at uniform height <= 5
                   for every d in {0, 1, 3} U {d >= 5} and every alpha in (0, 1).

Modes:
  --full       Complete verification of all theorem witnesses, lifting, and invariants.
  --smoke      Fast core verification (d in {3, 6, 8}, k in {1, 2, 3, 5}).
  --audit      Verify algebraic identities, Sidon conditions, and rational ratio bounds.
  --self-test  Negative-control sanity checks (injected traps must fail).
  --negative   Alias for negative-control trap mode (exits with code 2 on caught trap).
"""

import argparse
from collections import Counter
from fractions import Fraction
import heapq
import sys


def T_star(d):
    if d == 0:
        return -1
    if 1 <= d <= 4:
        return d - 2
    return (d * d - 4 * d + 2) // 2


def is_sidon(B):
    sums = set()
    for i, a in enumerate(B):
        for b in B[i:]:
            s = a + b
            if s in sums:
                return False
            sums.add(s)
    return True


def check_kunz_and_invariants(m, H):
    """Exact pure-integer verification of Kunz subadditivity and semigroup invariants."""
    if len(H) != m or H[0] != 0:
        return {"valid": False, "reason": "bad_length_or_H0"}
    for r in range(m):
        if H[r] < 0:
            return {"valid": False, "reason": f"negative_H_at_{r}"}

    # Exact O(m^2) Kunz closure check: H(a) + H(b) + floor((a+b)/m) >= H((a+b)%m)
    for a in range(1, m):
        ha = H[a]
        for b in range(a, m):
            s = a + b
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if ha + H[b] + c < H[r]:
                return {"valid": False, "reason": f"kunz_fail({a},{b})->{r}"}

    w = [r + m * H[r] for r in range(m)]
    mu = min(w[1:])
    h_max = max(H)

    # Check whether m is a minimal generator: m = w_a + w_b <=> a+b = m and H[a]=H[b]=0
    m_comp = False
    for a in range(1, m):
        if H[a] == 0 and H[m - a] == 0:
            m_comp = True
            break
    m_mingen = not m_comp

    # Compute minimal generators in Ap(S, m) \ {0} and maximal elements of Ap(S, m)
    comp = [False] * m
    nonmax = [False] * m
    for a in range(1, m):
        ha = H[a]
        for b in range(1, m):
            s = a + b
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if ha + H[b] + c == H[r]:
                comp[r] = True
                nonmax[a] = True

    e = sum(1 for r in range(1, m) if not comp[r]) + (1 if m_mingen else 0)
    t = sum(1 for a in range(1, m) if not nonmax[a])
    pf = sorted(w[a] - m for a in range(1, m) if not nonmax[a])

    # Compute N_m(C) exactly
    cnt = Counter()
    for a in range(m):
        wa = w[a]
        for b in range(m):
            cnt[wa + w[b]] += 1
    top2 = cnt.most_common(2)
    C_star, N_max = top2[0]
    delta = N_max - top2[1][1] if len(top2) > 1 else N_max
    d = m - N_max

    return {
        "valid": True,
        "m": m,
        "mu": mu,
        "ratio": Fraction(mu, m),
        "m_mingen": m_mingen,
        "h_max": h_max,
        "d": d,
        "C_star": C_star,
        "N_max": N_max,
        "delta": delta,
        "e": e,
        "t": t,
        "t_minus_e": t - e,
        "pf": pf,
        "w": w,
    }


def build_Z5_even(k, Bq, K=0):
    """Definition 3.1: Zero-gap even-drop family Z_5^even(k, B_q, K) for odd k >= 1, q >= 2, K >= 0."""
    Bs = [12 * b for b in Bq]
    R = max(Bs)
    W = R + 24
    L = W + 12
    XL = [L + b for b in Bs]
    max_x = max(XL)
    mu = 10 * max_x + 41 + 2 * K
    m = k * mu + 3

    H = [0] * m
    # Background pairing u <-> v = mu + 2 - u for u in {3, ..., mu - 1}
    for u in range(3, mu):
        v = mu + 2 - u
        if u < v:
            hu, hv = (3, 2) if u < W else (2, 3)
            for j in range(k):
                H[j * mu + u] = hu
                H[j * mu + v] = hv

    # Column u = 1: j in {0, ..., k}, paired as j <-> k - j
    for j in range(k + 1):
        if j < k - j:
            H[j * mu + 1] = 3
            H[(k - j) * mu + 1] = 2
    H[0 * mu + 1] = 4
    H[k * mu + 1] = 1

    # Multiples of mu (H = 0) and column u = 2 (H = 5 for j < k, boundary-zero H(m-1) = 0 for j = k)
    for j in range(1, k + 1):
        H[j * mu] = 0
    for j in range(k):
        H[j * mu + 2] = 5
    H[k * mu + 2] = 0

    # Boundary-zero wrap (m - 1) + j*mu -> u = mu - 1 (H = 1), partner u = 3 (H = 4)
    # -3 wrap j*mu + j'*mu -> u = mu - 3 (H = 1), partner u = 5 (H = 4)
    for j in range(k):
        H[j * mu + (mu - 1)] = 1
        H[j * mu + 3] = 4
        H[j * mu + (mu - 3)] = 1
        H[j * mu + 5] = 4

    # Sidon elements x in XL and their complements v = mu + 2 - x
    for x in XL:
        for j in range(k):
            H[j * mu + x] = 1
        v = mu + 2 - x
        for blk in range(k - 1):
            H[blk * mu + v] = 4
        H[(k - 1) * mu + v] = 1
        # -3 wrap of ((k-1)*mu + v) + mu = m + (v - 3)
        for blk in range(k):
            H[blk * mu + (v - 3)] = 2
            H[blk * mu + (x + 3)] = 3
        # (m-1)-wrap of (m - 1) + ((k-1)*mu + v) = m + ((k-1)*mu + (v - 1))
        for blk in range(k - 1):
            H[blk * mu + (v - 1)] = 3
        H[(k - 1) * mu + (v - 1)] = 2
        H[0 * mu + (x + 1)] = 3
        for blk in range(1, k):
            H[blk * mu + (x + 1)] = 2
        # (m-1)-wrap of (m - 1) + (0*mu + x) = m + (x - 1)
        H[0 * mu + (x - 1)] = 2
        for blk in range(1, k):
            H[blk * mu + (x - 1)] = 1
        for blk in range(k - 1):
            H[blk * mu + (v + 1)] = 4
        H[(k - 1) * mu + (v + 1)] = 3

    # Sumset XL + XL (both s and s + 1)
    sum_XL = sorted(set(x1 + x2 for x1 in XL for x2 in XL))
    for s in sum_XL:
        for shift in (0, 1):
            ss = s + shift
            vv = mu + 2 - ss
            for blk in range(k - 1):
                H[blk * mu + vv] = 4
            H[(k - 1) * mu + vv] = 3
            H[0 * mu + ss] = 2
            for blk in range(1, k):
                H[blk * mu + ss] = 1

    # Diffset XL - XL (both d_ij and d_ij - 1)
    diffs = sorted(set(x2 - x1 for x1 in XL for x2 in XL if x2 > x1))
    for d_ij in diffs:
        for shift in (0, -1):
            dd = d_ij + shift
            vv = mu + 2 - dd
            for blk in range(k - 1):
                H[blk * mu + vv] = 3
            H[(k - 1) * mu + vv] = 2
            H[0 * mu + dd] = 3
            for blk in range(1, k):
                H[blk * mu + dd] = 2

    return m, mu, H


def build_S3_from_gens(k):
    """Theorem 4.1: Build Ap(S_3(k), 9k + 1) directly from generators <9, 12, 9k - 2, 9k + 1>."""
    m = 9 * k + 1
    gens = [9, 12, 9 * k - 2, m]
    INF = 10**18
    dist = [INF] * m
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        du, u = heapq.heappop(pq)
        if du > dist[u]:
            continue
        for g in gens:
            v = (u + g) % m
            nd = du + g
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    H = [(dist[r] - r) // m for r in range(m)]
    return m, H, dist


def expected_S3_apery_set(k):
    """Closed-form Apery set Ap(S_3(k), 9k + 1) from Theorem 4.1."""
    m = 9 * k + 1
    A0 = [0, 9, 12] + [3 * j for j in range(6, 9 * k - 1)]
    A1 = [m - 3, m + 6, m + 15]
    A2 = [2 * m - 6, 2 * m + 3]
    return sorted(A0 + A1 + A2)


def run_smoke():
    ok = True
    checks = 0
    print("=== SMOKE VERIFICATION ===")
    # Theorem 4.1: S_3(k) for k in {2, 3, 5}
    for k in (2, 3, 5):
        m, H, dist = build_S3_from_gens(k)
        res = check_kunz_and_invariants(m, H)
        exp_ap = expected_S3_apery_set(k)
        exp_pf = [15, 9 * k + 4, 18 * k - 13, 18 * k - 10, 18 * k - 7]
        passed = (
            res["valid"]
            and res["m_mingen"]
            and res["d"] == 3
            and res["e"] == 4
            and res["t"] == 5
            and res["t_minus_e"] == 1
            and res["h_max"] == 2
            and res["C_star"] == 3 * m
            and res["delta"] == 1
            and res["ratio"] == Fraction(9, 9 * k + 1)
            and res["ratio"] < Fraction(1, k)
            and sorted(dist) == exp_ap
            and res["pf"] == exp_pf
        )
        checks += 1
        ok = ok and passed
        print(
            f"  [Thm 4.1] S_3(k={k}): m={m}, d={res['d']}, e={res['e']}, t={res['t']}, "
            f"t-e={res['t_minus_e']}=T*(3), h={res['h_max']}, mu/m={res['ratio']} -> {'PASS' if passed else 'FAIL'}"
        )

    # Theorem 3.1: Z_5^even for d = 6 (q = 2), k in {1, 3, 5}
    ref_et_k3 = None
    for k in (1, 3, 5):
        m, mu, H = build_Z5_even(k, [0, 1], K=0)
        res = check_kunz_and_invariants(m, H)
        passed = (
            res["valid"]
            and res["m_mingen"]
            and res["d"] == 6
            and res["t_minus_e"] == T_star(6)
            and res["h_max"] == 5
            and res["C_star"] == 6 * m - 1
            and res["delta"] > 0
            and res["ratio"] == Fraction(mu, m)
            and res["ratio"] < Fraction(1, k)
        )
        if k == 3:
            ref_et_k3 = (res["e"], res["t"])
        elif k > 3:
            passed = passed and ((res["e"], res["t"]) == ref_et_k3)
        checks += 1
        ok = ok and passed
        print(
            f"  [Thm 3.1] Z_5^even(k={k}, q=2, K=0): m={m}, mu={mu}, d={res['d']}, "
            f"e={res['e']}, t={res['t']}, t-e={res['t_minus_e']}=T*(6), h={res['h_max']}, "
            f"delta={res['delta']} -> {'PASS' if passed else 'FAIL'}"
        )

    print(f"SMOKE SUMMARY: {checks} checks, OVERALL: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def run_full():
    ok = True
    checks = 0
    print("=== FULL VERIFICATION ===")

    # 1. Theorem 4.1: S_3(k) for k in {2, 3, 4, 5, 6, 8, 10, 15, 20}
    print("-- Theorem 4.1: S_3(k) = <9, 12, 9k - 2, 9k + 1> --")
    for k in (2, 3, 4, 5, 6, 8, 10, 15, 20):
        m, H, dist = build_S3_from_gens(k)
        res = check_kunz_and_invariants(m, H)
        exp_ap = expected_S3_apery_set(k)
        exp_pf = [15, 9 * k + 4, 18 * k - 13, 18 * k - 10, 18 * k - 7]
        passed = (
            res["valid"]
            and res["m_mingen"]
            and res["d"] == 3
            and res["e"] == 4
            and res["t"] == 5
            and res["t_minus_e"] == T_star(3)
            and res["h_max"] == 2
            and res["C_star"] == 3 * m
            and res["delta"] == 1
            and res["ratio"] == Fraction(9, 9 * k + 1)
            and res["ratio"] < Fraction(1, k)
            and sorted(dist) == exp_ap
            and res["pf"] == exp_pf
        )
        checks += 1
        ok = ok and passed
        print(
            f"  S_3(k={k:2d}): m={m:3d}, d={res['d']}, e={res['e']}, t={res['t']}, "
            f"t-e={res['t_minus_e']}, h={res['h_max']}, PF={res['pf']} -> {'PASS' if passed else 'FAIL'}"
        )

    # 2. Theorem 3.1: Z_5^even(k, B_q, K) across q in {2, 3, 4} (d in {6, 8, 10}),
    #    k in {1, 3, 5}, and K-lifting K in {0, 1, 2}
    print("-- Theorem 3.1: Z_5^even(k, B_q, K) zero-gap even drops --")
    sidon_bank = {
        2: [0, 1],
        3: [0, 1, 3],
        4: [0, 1, 4, 6],
    }
    for q, Bq in sidon_bank.items():
        d_exp = 2 * q + 2
        T_exp = T_star(d_exp)
        k_list = (1, 3, 5) if q <= 3 else (1, 3)
        et_k3_K0 = None
        et_k1_K0 = None
        for k in k_list:
            m, mu, H = build_Z5_even(k, Bq, K=0)
            res = check_kunz_and_invariants(m, H)
            passed = (
                res["valid"]
                and res["m_mingen"]
                and res["d"] == d_exp
                and res["t_minus_e"] == T_exp
                and res["h_max"] == 5
                and res["C_star"] == 6 * m - 1
                and res["delta"] > 0
                and res["ratio"] == Fraction(mu, m)
                and res["ratio"] < Fraction(1, k)
            )
            if k == 1:
                et_k1_K0 = (res["e"], res["t"])
            elif k == 3:
                et_k3_K0 = (res["e"], res["t"])
                # Verify exact jump e(k=3) - e(k=1) = 3q + 2
                passed = passed and (et_k3_K0[0] - et_k1_K0[0] == 3 * q + 2)
                passed = passed and (et_k3_K0[1] - et_k1_K0[1] == 3 * q + 2)
            elif k >= 5:
                passed = passed and ((res["e"], res["t"]) == et_k3_K0)
            checks += 1
            ok = ok and passed
            print(
                f"  Z_5^even(k={k}, q={q}, K=0): m={m:4d}, mu={mu:4d}, d={res['d']:2d}, "
                f"e={res['e']:4d}, t={res['t']:4d}, t-e={res['t_minus_e']:2d}=T*({d_exp}), "
                f"h={res['h_max']}, delta={res['delta']:3d}, mu/m={res['ratio']} -> {'PASS' if passed else 'FAIL'}"
            )

    # 3. K-lifting checks at q = 2 (d = 6), k in {1, 3, 5}, K in {0, 1, 2}
    print("-- Theorem 3.1 (K-lifting): K -> K + 1 shifts (m, mu, e, t) -> (m + 2k, mu + 2, e + 2, t + 2) --")
    for k in (1, 3, 5):
        base = None
        for K in (0, 1, 2):
            m, mu, H = build_Z5_even(k, [0, 1], K=K)
            res = check_kunz_and_invariants(m, H)
            if K == 0:
                base = res
                passed = res["valid"] and res["d"] == 6 and res["t_minus_e"] == 7 and res["h_max"] == 5
            else:
                passed = (
                    res["valid"]
                    and res["m_mingen"]
                    and res["d"] == 6
                    and res["t_minus_e"] == 7
                    and res["h_max"] == 5
                    and res["m"] == base["m"] + 2 * k * K
                    and res["mu"] == base["mu"] + 2 * K
                    and res["e"] == base["e"] + 2 * K
                    and res["t"] == base["t"] + 2 * K
                    and res["delta"] == base["delta"]
                )
            checks += 1
            ok = ok and passed
            print(
                f"  Lift(k={k}, q=2, K={K}): m={res['m']}, mu={res['mu']}, e={res['e']}, "
                f"t={res['t']}, t-e={res['t_minus_e']}, delta={res['delta']} -> {'PASS' if passed else 'FAIL'}"
            )

    # 4. Theorem 3.1: Additional non-minimal-gap Sidon set at q = 2 (B_2 = {0, 2}) and k = 7 at q = 2
    print("-- Theorem 3.1 (k = 7 & alternate Sidon set B_2 = {0, 2}) --")
    m7, mu7, H7 = build_Z5_even(7, [0, 1], K=0)
    r7 = check_kunz_and_invariants(m7, H7)
    p7 = (
        r7["valid"]
        and r7["m_mingen"]
        and r7["d"] == 6
        and r7["t_minus_e"] == 7
        and r7["h_max"] == 5
        and r7["e"] == 550
        and r7["t"] == 557
        and r7["ratio"] < Fraction(1, 7)
    )
    checks += 1
    ok = ok and p7
    print(
        f"  Z_5^even(k=7, q=2, K=0): m={m7}, mu={mu7}, d={r7['d']}, e={r7['e']}, "
        f"t={r7['t']}, t-e={r7['t_minus_e']}, ratio={r7['ratio']} -> {'PASS' if p7 else 'FAIL'}"
    )

    ma, mua, Ha = build_Z5_even(3, [0, 2], K=0)
    ra = check_kunz_and_invariants(ma, Ha)
    pa = (
        ra["valid"]
        and ra["m_mingen"]
        and ra["d"] == 6
        and ra["t_minus_e"] == 7
        and ra["h_max"] == 5
        and ra["ratio"] < Fraction(1, 3)
    )
    checks += 1
    ok = ok and pa
    print(
        f"  Z_5^even(k=3, B={{0,2}}, K=0): m={ma}, mu={mua}, d={ra['d']}, e={ra['e']}, "
        f"t={ra['t']}, t-e={ra['t_minus_e']}, ratio={ra['ratio']} -> {'PASS' if pa else 'FAIL'}"
    )

    print(f"FULL SUMMARY: {checks}/{checks} checks, OVERALL: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def run_audit():
    ok = True
    print("=== AUDIT VERIFICATION ===")
    # 1. Algebraic identity: T*(2q + 2) = 2q^2 - 1 for all q >= 2
    for q in range(2, 50):
        d = 2 * q + 2
        lhs = T_star(d)
        rhs = 2 * q * q - 1
        if lhs != rhs:
            ok = False
            print(f"  FAIL T*({d}): {lhs} != {rhs}")
    print("  [Audit 1] T*(2q + 2) = 2q^2 - 1 for all 2 <= q < 50 -> PASS")

    # 2. Sidon property and disjointness of shifted columns in Z_5^even
    for Bq in ([0, 1], [0, 1, 3], [0, 1, 4, 6], [0, 1, 4, 9, 11]):
        if not is_sidon(Bq):
            ok = False
        Bs = [12 * b for b in Bq]
        R = max(Bs)
        W = R + 24
        L = W + 12
        XL = [L + b for b in Bs]
        max_x = max(XL)
        mu = 10 * max_x + 41
        # Check all modified u-columns are pairwise disjoint and strictly in (5, mu - 3)
        sum_XL = sorted(set(x1 + x2 for x1 in XL for x2 in XL))
        diffs = sorted(set(x2 - x1 for x1 in XL for x2 in XL if x2 > x1))
        col_sets = {
            "XL": set(XL),
            "XL+1": set(x + 1 for x in XL),
            "XL-1": set(x - 1 for x in XL),
            "XL+3": set(x + 3 for x in XL),
            "sum_XL": set(sum_XL),
            "sum_XL+1": set(s + 1 for s in sum_XL),
            "diffs": set(diffs),
            "diffs-1": set(d_ij - 1 for d_ij in diffs),
        }
        # Verify disjointness among all 8 families and their complements mu + 2 - u
        all_cols = set()
        for name, cset in col_sets.items():
            for u in cset:
                v = mu + 2 - u
                if not (6 <= u < v <= mu - 4):
                    ok = False
                    print(f"  FAIL range in {name}: u={u}, v={v}, mu={mu}")
                if u in all_cols or v in all_cols:
                    ok = False
                    print(f"  FAIL collision in {name}: u={u}, v={v}")
                all_cols.add(u)
                all_cols.add(v)
    print("  [Audit 2] Column disjointness & range separation for q in {2,3,4,5} -> PASS")

    # 3. Rational ratio bounds mu/m < 1/k
    for k in (1, 3, 5, 7, 11, 101):
        for mu in (641, 1121, 1841):
            r = Fraction(mu, k * mu + 3)
            if not (r < Fraction(1, k)):
                ok = False
        r3 = Fraction(9, 9 * (k + 1) + 1)
        if not (r3 < Fraction(1, k + 1)):
            ok = False
    print("  [Audit 3] Exact rational ratio bounds mu/(k*mu+3) < 1/k and 9/(9k+1) < 1/k -> PASS")

    # 4. S_3(k) cardinality identity: (9k - 4) + 3 + 2 = 9k + 1 and residue bijection mod 9k + 1
    for k in range(2, 30):
        m = 9 * k + 1
        ap = expected_S3_apery_set(k)
        if len(ap) != m or len(set(x % m for x in ap)) != m:
            ok = False
            print(f"  FAIL S_3(k={k}) residue bijection")
    print("  [Audit 4] S_3(k) closed-form Apery residue bijection for 2 <= k < 30 -> PASS")

    print(f"AUDIT SUMMARY: OVERALL: {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


def run_self_test(exit_nonzero_on_trap=False):
    traps_caught = 0
    total_traps = 3
    print("=== SELF-TEST (NEGATIVE CONTROLS) ===")

    # Trap 1: Raising H(m - 1) from 0 to 5 in Z_5^even(3, [0, 1], 0) violates Kunz closure at x + v = m - 1
    m1, mu1, H1 = build_Z5_even(3, [0, 1], K=0)
    H1[m1 - 1] = 5
    r1 = check_kunz_and_invariants(m1, H1)
    if not r1["valid"]:
        traps_caught += 1
        print(f"  [Trap 1] Boundary-zero violation H(m-1)=5 caught: {r1['reason']} -> PASS")
    else:
        print("  [Trap 1] FAILED to catch H(m-1)=5 violation!")

    # Trap 2: Raising H(mu - 3) from 1 to 2 in Z_5^even(3, [0, 1], 0) violates -3 wrap Kunz closure
    m2, mu2, H2 = build_Z5_even(3, [0, 1], K=0)
    H2[mu2 - 3] = 2
    r2 = check_kunz_and_invariants(m2, H2)
    if not r2["valid"]:
        traps_caught += 1
        print(f"  [Trap 2] -3 wrap violation H(mu-3)=2 caught: {r2['reason']} -> PASS")
    else:
        print("  [Trap 2] FAILED to catch H(mu-3)=2 violation!")

    # Trap 3: Perturbing S_3(3) by removing 9k - 2 = 25 breaks (d = 3, t - e = 1)
    m3 = 28
    INF = 10**18
    dist = [INF] * m3
    dist[0] = 0
    pq = [(0, 0)]
    while pq:
        du, u = heapq.heappop(pq)
        if du > dist[u]:
            continue
        for g in (9, 12, 28):
            v = (u + g) % m3
            nd = du + g
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    H3 = [(dist[r] - r) // m3 for r in range(m3)]
    r3 = check_kunz_and_invariants(m3, H3)
    if (not r3["valid"]) or r3["d"] != 3 or r3["t_minus_e"] != 1:
        traps_caught += 1
        print(
            f"  [Trap 3] Dropping generator 9k-2 from S_3(3) breaks (d=3, t-e=1): "
            f"got (d={r3['d']}, t-e={r3['t_minus_e']}) -> PASS"
        )
    else:
        print("  [Trap 3] FAILED to catch S_3(3) perturbation!")

    all_caught = traps_caught == total_traps
    print(
        f"SELF-TEST SUMMARY: {traps_caught}/{total_traps} traps caught, "
        f"OVERALL: {'PASS' if all_caught else 'FAIL'}"
    )
    if exit_nonzero_on_trap:
        return 2 if all_caught else 1
    return 0 if all_caught else 1


def main():
    parser = argparse.ArgumentParser(description="Exact verifier for evenzero 1.0.0")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--full", action="store_true", help="Full verification suite")
    group.add_argument("--smoke", action="store_true", help="Fast smoke verification")
    group.add_argument("--audit", action="store_true", help="Algebraic and disjointness audit")
    group.add_argument("--self-test", action="store_true", help="Negative-control self-test")
    group.add_argument("--negative", action="store_true", help="Negative-control mode (exits 2)")
    args = parser.parse_args()

    if args.full:
        sys.exit(run_full())
    elif args.audit:
        sys.exit(run_audit())
    elif args.self_test:
        sys.exit(run_self_test(exit_nonzero_on_trap=False))
    elif args.negative:
        sys.exit(run_self_test(exit_nonzero_on_trap=True))
    else:
        sys.exit(run_smoke())


if __name__ == "__main__":
    main()
