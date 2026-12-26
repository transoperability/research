#!/usr/bin/env python3
"""
Standalone exact integer and rational verifier for:
  "Exact All-Height Quadratic Asymptotic Constant lim_{d->infty} T_max(d)/d^2 = 1/2
   via Height-4 Sidon-Reflection Apery Sets, Strict Dominance over Height-2 for
   All d >= 9, and All-K Fixed-Drop Lifting"

Uses only Python standard library modules (fractions.Fraction, sys).
Zero floating-point arithmetic, zero assert statements, zero file writes.

Usage:
  python3 -I -S -B verify_exacthalf.py           # default verification (exit 0)
  python3 -O -I -S -B verify_exacthalf.py        # byte-identical optimized mode (exit 0)
  python3 -I -S -B verify_exacthalf.py --full    # extended sweep (exit 0)
  python3 -I -S -B verify_exacthalf.py --negative # negative trap checks (exit 2)
"""

from fractions import Fraction
import sys


def is_sidon(B):
    sums = set()
    n = len(B)
    for i in range(n):
        for j in range(i, n):
            s = B[i] + B[j]
            if s in sums:
                return False
            sums.add(s)
    return True


def build_h4_even(B, K=0):
    """Build multiplicity height-4 family H_4^even(B, K) with d = 2q + 2."""
    R = max(B)
    L = R + 2
    X_L = [L + x for x in B]
    sigma = 6 * L + 6 * R + 5
    if sigma % 2 == 0:
        sigma += 1
    m = 3 * sigma + 11 + 2 * K
    if m % 2 == 1:
        m += 1
    X_R = [sigma - a for a in X_L]
    X = sorted(set(X_L) | set(X_R))
    XX = sorted({a + b for a in X for b in X})
    S_lo = {s for s in XX if s < sigma}
    S_hi = {s for s in XX if s > sigma}
    P4 = {sigma - s for s in S_lo}
    P3 = {m + sigma - s for s in S_hi}
    H = [None] * m
    H[0] = 0
    for r in X:
        H[r] = 1
    for s in XX:
        H[s] = 2
    for z in P4:
        H[z] = 4
    for z in P3:
        H[z] = 3
    for r in range(1, sigma):
        if H[r] is None:
            H[r] = 3
            H[sigma - r] = 3
    for r in range(sigma + 1, m):
        if H[r] is None:
            p = m + sigma - r
            if r > p:
                H[r] = 2
                H[p] = 3
            else:
                H[p] = 2
                H[r] = 3
    return H, sigma


def build_h4_odd(B, K=0):
    """Build midpoint-augmented multiplicity height-4 family H_4^odd(B, K) with d = 2q + 3."""
    R = max(B)
    L = R + 2
    X_L = [L + x for x in B]
    sigma = 10 * L + 10 * R + 6
    if sigma % 2 == 1:
        sigma += 1
    m = 3 * sigma + 11 + 2 * K
    if m % 2 == 0:
        m += 1
    mid = sigma // 2
    X_R = [sigma - a for a in X_L]
    X = sorted(set(X_L) | set(X_R) | {mid})
    XX = sorted({a + b for a in X for b in X})
    S_lo = {s for s in XX if s < sigma}
    S_hi = {s for s in XX if s > sigma}
    P4 = {sigma - s for s in S_lo}
    P3 = {m + sigma - s for s in S_hi}
    H = [None] * m
    H[0] = 0
    for r in X:
        H[r] = 1
    for s in XX:
        H[s] = 2
    for z in P4:
        H[z] = 4
    for z in P3:
        H[z] = 3
    for r in range(1, sigma):
        if H[r] is None:
            H[r] = 3
            H[sigma - r] = 3
    for r in range(sigma + 1, m):
        if H[r] is None:
            p = m + sigma - r
            if r > p:
                H[r] = 2
                H[p] = 3
            else:
                H[p] = 2
                H[r] = 3
    return H, sigma


def build_h4_nm(B, K=0, scale=5):
    """Build even-d non-multiplicity height-4 family H_4^nm(B, K) with mu = m - 1 < m and d = 2q + 6."""
    R = max(B) * scale
    L = R + 2 * scale
    X_L = [L + scale * x for x in B]
    sigma = 6 * L + 6 * R + 3 * scale
    while sigma % (2 * scale) != scale:
        sigma += 1
    m = 3 * sigma + 4 * scale + 2 + 2 * K
    if m % 2 == 1:
        m += 1
    X_R = [sigma - a for a in X_L]
    X = sorted(set(X_L) | set(X_R))
    XX = sorted({a + b for a in X for b in X})
    S_lo = {s for s in XX if s < sigma}
    S_hi = {s for s in XX if s > sigma}
    P4 = {sigma - s for s in S_lo}
    P3 = {m + sigma - s for s in S_hi}
    H = [None] * m
    H[0] = 0
    H[m - 1] = 0
    H[m - 2] = 1
    H[m - 3] = 2
    for r in X:
        H[r] = 1
    for s in XX:
        H[s] = 2
    for z in P4:
        H[z] = 4
    for z in P3:
        H[z] = 3
    for r in X:
        H[r - 1] = 2
        H[sigma - (r - 1)] = 4
    for r in (sigma + 1, sigma + 2, sigma + 3):
        if H[r] is None:
            H[r] = 3
    for r in range(1, sigma):
        if H[r] is None:
            H[r] = 3
            H[sigma - r] = 3
    for r in range(sigma + 1, m):
        if H[r] is None:
            p = m + sigma - r
            if H[p] is not None or p == r:
                H[r] = 3
            elif r > p:
                H[r] = 2
                H[p] = 3
            else:
                H[p] = 2
                H[r] = 3
    return H, sigma


def build_h4_nm_odd(B, K=0, scale=5):
    """Build odd-d midpoint-augmented non-multiplicity height-4 family H_4^{nm,odd}(B, K) with mu = m - 1 < m and d = 2q + 7."""
    R = max(B) * scale
    L = R + 2 * scale
    X_L = [L + scale * x for x in B]
    M_X = L + R
    sigma = 10 * M_X + 6
    while sigma % (2 * scale) != 0:
        sigma += 1
    m = 3 * sigma + 23 + 2 * K
    if m % 2 == 0:
        m += 1
    mid = sigma // 2
    X_R = [sigma - a for a in X_L]
    X = sorted(set(X_L) | set(X_R) | {mid})
    XX = sorted({a + b for a in X for b in X})
    S_lo = {s for s in XX if s < sigma}
    S_hi = {s for s in XX if s > sigma}
    P4 = {sigma - s for s in S_lo}
    P3 = {m + sigma - s for s in S_hi}
    H = [None] * m
    H[0] = 0
    H[m - 1] = 0
    H[m - 2] = 1
    H[m - 3] = 2
    for r in X:
        H[r] = 1
    for s in XX:
        H[s] = 2
    for z in P4:
        H[z] = 4
    for z in P3:
        H[z] = 3
    for r in X:
        H[r - 1] = 2
        H[sigma - (r - 1)] = 4
    for r in (sigma + 1, sigma + 2, sigma + 3):
        if H[r] is None:
            H[r] = 3
    for r in range(1, sigma):
        if H[r] is None:
            H[r] = 3
            H[sigma - r] = 3
    for r in range(sigma + 1, m):
        if H[r] is None:
            p = m + sigma - r
            if H[p] is not None or p == r:
                H[r] = 3
            elif r > p:
                H[r] = 2
                H[p] = 3
            else:
                H[p] = 2
                H[r] = 3
    return H, sigma


def check_apery_closure(H):
    m = len(H)
    if H[0] != 0:
        return (False, 0, 0)
    for r in range(1, m):
        if H[r] is None or H[r] < 0:
            return (False, r, r)
    for r in range(1, m):
        hr = H[r]
        for s in range(r, m):
            carry = 1 if r + s >= m else 0
            if hr + H[s] + carry < H[(r + s) % m]:
                return (False, r, s)
    return (True, -1, -1)


def compute_invariants(H):
    """Exact O(m^2) integer computation of (m, mu, m_is_mingen, e, t, d, C*, gap)."""
    m = len(H)
    ap = [H[r] * m + r for r in range(m)]
    ap_set = set(ap)
    decomp = set()
    for i in range(1, m):
        ai = ap[i]
        for j in range(i, m):
            v = ai + ap[j]
            if v in ap_set:
                decomp.add(v)
    E = [w for w in ap if w != 0 and w not in decomp]
    # Check whether m itself is a minimal generator
    small = [w for w in ap if 0 < w < m]
    m_is_mingen = True
    for a in small:
        if (m - a) in small:
            m_is_mingen = False
            break
    e = len(E) + (1 if m_is_mingen else 0)
    P = [w for w in ap if all((w + g) not in ap_set for g in E)]
    t = len(P)
    mu = m
    for w in ap:
        if 0 < w < mu:
            mu = w
    # Exact pair-sum counts
    counts = {}
    for i in range(m):
        ai = ap[i]
        counts[ai + ai] = counts.get(ai + ai, 0) + 1
        for j in range(i + 1, m):
            s = ai + ap[j]
            counts[s] = counts.get(s, 0) + 2
    best_N = -1
    second_N = -1
    best_C = -1
    for C, N in counts.items():
        if N > best_N or (N == best_N and C < best_C):
            second_N = best_N
            best_N = N
            best_C = C
        elif N > second_N:
            second_N = N
    d = m - best_N
    gap = best_N - second_N
    return {
        "m": m,
        "mu": mu,
        "m_is_mingen": m_is_mingen,
        "e": e,
        "t": t,
        "excess": t - e,
        "d": d,
        "C_star": best_C,
        "gap": gap,
    }


def run_negative():
    traps_caught = 0
    total_traps = 4

    # Trap 1: Claiming height-2 ceiling floor((d^2 - 4d + 1)/3) holds at d = 9 across all heights
    H_odd3, _ = build_h4_odd([0, 1, 3], K=0)
    inv1 = compute_invariants(H_odd3)
    h2_ceil_9 = (9 * 9 - 4 * 9 + 1) // 3
    if inv1["d"] == 9 and inv1["excess"] > h2_ceil_9:
        traps_caught += 1
        print(f"TRAP 1 CAUGHT: d=9 height-4 excess {inv1['excess']} > height-2 ceiling {h2_ceil_9}")

    # Trap 2: Claiming height-2 ceiling holds at d = 10 across all heights
    H_even4, _ = build_h4_even([0, 1, 4, 6], K=0)
    inv2 = compute_invariants(H_even4)
    h2_ceil_10 = (10 * 10 - 4 * 10 + 1) // 3
    if inv2["d"] == 10 and inv2["excess"] > h2_ceil_10:
        traps_caught += 1
        print(f"TRAP 2 CAUGHT: d=10 height-4 excess {inv2['excess']} > height-2 ceiling {h2_ceil_10}")

    # Trap 3: Non-Sidon base B = [0, 1, 2] loses sumset cardinality and drops below 2q^2 - 2q - 1 = 11
    H_nonsid, _ = build_h4_even([0, 1, 2], K=0)
    inv3 = compute_invariants(H_nonsid)
    if (not is_sidon([0, 1, 2])) and inv3["excess"] < 2 * 3 * 3 - 2 * 3 - 1:
        traps_caught += 1
        print(f"TRAP 3 CAUGHT: non-Sidon [0,1,2] gives excess {inv3['excess']} < 11")

    # Trap 4: Non-multiplicity scale=3 (insufficient separation mod 3) violates Apery closure
    H_bad_nm, _ = build_h4_nm([0, 1, 3], K=0, scale=3)
    ok_nm, r_bad, s_bad = check_apery_closure(H_bad_nm)
    if not ok_nm:
        traps_caught += 1
        print(f"TRAP 4 CAUGHT: scale=3 non-multiplicity fails closure at ({r_bad}, {s_bad})")

    print(f"NEGATIVE_TRAPS_CAUGHT={traps_caught}/{total_traps}")
    return 2 if traps_caught == total_traps else 1


def run_suite(full_mode=False):
    defects = 0

    # [1] Exact Fraction algebraic dominance & [1/2, 1/2] squeeze
    max_d = 500 if full_mode else 100
    alg_checks = 0
    for d in range(9, max_d + 1):
        h4_lb = (d * d - 6 * d + 6) // 2
        h2_ub = (d * d - 4 * d + 1) // 3
        univ_ub = (d - 1) * (d - 2) // 2 - 1
        if not (h2_ub < h4_lb <= univ_ub):
            defects += 1
        r_lb = Fraction(h4_lb, d * d)
        r_ub = Fraction(univ_ub, d * d)
        if not (Fraction(1, 2) - Fraction(3, d) <= r_lb <= r_ub < Fraction(1, 2)):
            defects += 1
        alg_checks += 1
    # Check even non-multiplicity beats height-2 ceiling for all even d >= 24
    for d in range(24, max_d + 1, 2):
        nm_lb = (d * d - 12 * d + 34) // 2
        h2_ub = (d * d - 4 * d + 1) // 3
        if not (nm_lb > h2_ub):
            defects += 1
        alg_checks += 1
    # Check odd non-multiplicity beats height-2 ceiling for all odd d >= 25
    for d in range(25, max_d + 1, 2):
        nm_odd_lb = (d * d - 12 * d + 33) // 2
        h2_ub = (d * d - 4 * d + 1) // 3
        if not (nm_odd_lb > h2_ub):
            defects += 1
        alg_checks += 1
    print(f"[1] Exact Fraction dominance & 1/2 squeeze (d=9..{max_d}, {alg_checks} checks): defects={defects}")

    # [2] Multiplicity even-d height-4 family H_4^even(B_q, K)
    even_cases = [
        ("Golomb q=3 K=0", [0, 1, 3], 0),
        ("Golomb q=3 K=1", [0, 1, 3], 1),
        ("Golomb q=4 K=0", [0, 1, 4, 6], 0),
        ("Golomb q=4 K=1", [0, 1, 4, 6], 1),
        ("Binary q=4 K=0", [0, 1, 3, 7], 0),
        ("Golomb q=5 K=0", [0, 1, 4, 9, 11], 0),
    ]
    if full_mode:
        even_cases.extend([
            ("Golomb q=4 K=2", [0, 1, 4, 6], 2),
            ("Golomb q=4 K=3", [0, 1, 4, 6], 3),
            ("Golomb q=6 K=0", [0, 1, 4, 10, 12, 17], 0),
        ])
    d2_before = defects
    for label, B, K in even_cases:
        q = len(B)
        H, sigma = build_h4_even(B, K=K)
        ok, _, _ = check_apery_closure(H)
        if not ok:
            defects += 1
            continue
        inv = compute_invariants(H)
        exp_d = 2 * q + 2
        exp_ex = 2 * q * q - 2 * q - 1
        exp_C = 6 * inv["m"] + sigma
        if (
            inv["mu"] != inv["m"]
            or not inv["m_is_mingen"]
            or inv["d"] != exp_d
            or inv["excess"] != exp_ex
            or inv["C_star"] != exp_C
            or inv["gap"] <= 0
            or (exp_d >= 10 and inv["excess"] <= (exp_d * exp_d - 4 * exp_d + 1) // 3)
        ):
            defects += 1
    print(f"[2] Multiplicity even-d H_4^even ({len(even_cases)} instances): defects={defects - d2_before}")

    # [3] Multiplicity odd-d midpoint-augmented family H_4^odd(B_q, K)
    odd_cases = [
        ("Golomb q=2 K=0", [0, 1], 0),
        ("Golomb q=3 K=0", [0, 1, 3], 0),
        ("Golomb q=3 K=1", [0, 1, 3], 1),
        ("Golomb q=4 K=0", [0, 1, 4, 6], 0),
    ]
    if full_mode:
        odd_cases.extend([
            ("Golomb q=3 K=2", [0, 1, 3], 2),
            ("Golomb q=3 K=3", [0, 1, 3], 3),
            ("Golomb q=5 K=0", [0, 1, 4, 9, 11], 0),
        ])
    d3_before = defects
    for label, B, K in odd_cases:
        q = len(B)
        H, sigma = build_h4_odd(B, K=K)
        ok, _, _ = check_apery_closure(H)
        if not ok:
            defects += 1
            continue
        inv = compute_invariants(H)
        exp_d = 2 * q + 3
        exp_ex = 2 * q * q - 2
        exp_C = 6 * inv["m"] + sigma
        if (
            inv["mu"] != inv["m"]
            or not inv["m_is_mingen"]
            or inv["d"] != exp_d
            or inv["excess"] != exp_ex
            or inv["C_star"] != exp_C
            or inv["gap"] <= 0
            or (exp_d >= 9 and inv["excess"] <= (exp_d * exp_d - 4 * exp_d + 1) // 3)
        ):
            defects += 1
    print(f"[3] Multiplicity odd-d H_4^odd ({len(odd_cases)} instances): defects={defects - d3_before}")

    # [4] Non-multiplicity even-d H_4^nm and odd-d H_4^{nm,odd} (m > mu = m - 1, m in MinGen(S))
    nm_even_cases = [
        ("NM-even Golomb q=3 K=0", [0, 1, 3], 0),
        ("NM-even Golomb q=3 K=1", [0, 1, 3], 1),
    ]
    nm_odd_cases = [
        ("NM-odd Golomb q=2 K=0", [0, 1], 0),
        ("NM-odd Golomb q=3 K=0", [0, 1, 3], 0),
        ("NM-odd Golomb q=3 K=1", [0, 1, 3], 1),
    ]
    if full_mode:
        nm_even_cases.extend([
            ("NM-even Golomb q=3 K=2", [0, 1, 3], 2),
            ("NM-even Golomb q=4 K=0", [0, 1, 4, 6], 0),
        ])
        nm_odd_cases.extend([
            ("NM-odd Golomb q=3 K=2", [0, 1, 3], 2),
            ("NM-odd Golomb q=4 K=0", [0, 1, 4, 6], 0),
        ])
    d4_before = defects
    for label, B, K in nm_even_cases:
        q = len(B)
        H, sigma = build_h4_nm(B, K=K, scale=5)
        ok, _, _ = check_apery_closure(H)
        if not ok:
            defects += 1
            continue
        inv = compute_invariants(H)
        exp_d = 2 * q + 6
        exp_ex = 2 * q * q - 1
        exp_C = 6 * inv["m"] + sigma
        if (
            inv["mu"] != inv["m"] - 1
            or not inv["m_is_mingen"]
            or inv["d"] != exp_d
            or inv["excess"] != exp_ex
            or inv["C_star"] != exp_C
            or inv["gap"] <= 0
        ):
            defects += 1
    for label, B, K in nm_odd_cases:
        q = len(B)
        H, sigma = build_h4_nm_odd(B, K=K, scale=5)
        ok, _, _ = check_apery_closure(H)
        if not ok:
            defects += 1
            continue
        inv = compute_invariants(H)
        exp_d = 2 * q + 7
        exp_ex = 2 * q * q + 2 * q - 1
        exp_C = 6 * inv["m"] + sigma
        if (
            inv["mu"] != inv["m"] - 1
            or not inv["m_is_mingen"]
            or inv["d"] != exp_d
            or inv["excess"] != exp_ex
            or inv["C_star"] != exp_C
            or inv["gap"] <= 0
        ):
            defects += 1
    print(f"[4] Non-multiplicity H_4^nm ({len(nm_even_cases)} even) & H_4^{{nm,odd}} ({len(nm_odd_cases)} odd): defects={defects - d4_before}")

    # [5] Uniqueness bounds (N_0 identities, mult & non-mult k=6 V_c bounds) and scale-3 dichotomy
    d5_before = defects
    for H_u, sig_u in (build_h4_even([0, 1, 3], K=0), build_h4_odd([0, 1], K=0)):
        m_u = len(H_u)
        M_u = (m_u + sig_u - 1) // 2
        H0_u = [3 if r <= M_u else 2 for r in range(m_u)]
        cnt0 = {}
        for r1 in range(m_u):
            h1 = H0_u[r1]
            for r2 in range(m_u):
                C0 = (h1 + H0_u[r2]) * m_u + r1 + r2
                cnt0[C0] = cnt0.get(C0, 0) + 1
        for k0 in range(9):
            for c0 in range(m_u):
                got0 = cnt0.get(k0 * m_u + c0, 0)
                if k0 == 5:
                    exp0 = c0 - sig_u if c0 > sig_u else 0
                elif k0 == 6:
                    exp0 = m_u - abs(c0 - sig_u)
                elif k0 == 7:
                    exp0 = sig_u - c0 if sig_u > c0 else 0
                else:
                    exp0 = 0
                if got0 != exp0:
                    defects += 1
        X_u = {r for r in range(1, m_u) if H_u[r] == 1}
        for c0 in range(m_u):
            if c0 == sig_u:
                continue
            Vc = {0, c0} | X_u | {(c0 - x) % m_u for x in X_u}
            if len(Vc) <= len(X_u) + 2:
                defects += 1
            for r in Vc:
                rp = (c0 - r) % m_u
                w = 1 if r + rp >= m_u else 0
                if H_u[r] + H_u[rp] + w == 6:
                    defects += 1
    # Non-multiplicity k=6 unmatched-set bound |Vc| >= 2|X| + 2 > |X| + 6
    for H_u, sig_u in (build_h4_nm([0, 1, 3], K=0, scale=5), build_h4_nm_odd([0, 1], K=0, scale=5)):
        m_u = len(H_u)
        X_u = {r for r in range(1, sig_u) if H_u[r] == 1}
        for c0 in range(m_u):
            if c0 == sig_u:
                continue
            Vc = {0, c0, m_u - 1, (c0 + 1) % m_u} | X_u | {(c0 - x) % m_u for x in X_u}
            if len(Vc) < 2 * len(X_u) + 2 or len(Vc) <= len(X_u) + 6:
                defects += 1
            for r in Vc:
                rp = (c0 - r) % m_u
                w = 1 if r + rp >= m_u else 0
                if H_u[r] + H_u[rp] + w == 6:
                    defects += 1
    # Remark 4.2: scale=3 passes when 1 not in B - B (e.g. [0, 2, 5])
    H_s3_ok, sig_s3_ok = build_h4_nm([0, 2, 5], K=0, scale=3)
    ok_s3, _, _ = check_apery_closure(H_s3_ok)
    if not ok_s3:
        defects += 1
    else:
        inv_s3 = compute_invariants(H_s3_ok)
        if inv_s3["d"] != 12 or inv_s3["excess"] != 17 or not inv_s3["m_is_mingen"]:
            defects += 1
    print(f"[5] Uniqueness bounds (mult & non-mult) & scale-3 dichotomy: defects={defects - d5_before}")

    print(f"TOTAL_DEFECTS={defects}")
    return 0 if defects == 0 else 1


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        sys.exit(run_negative())
    full_mode = "--full" in args
    sys.exit(run_suite(full_mode=full_mode))


if __name__ == "__main__":
    main()
