#!/usr/bin/env python3
"""
Standalone exact rational and integer verifier for:
  "Reflection-Aligned Non-Multiplicity Apery Hybrids: Breaking the d >= 9
   Super-Linear and d >= 7 Positive Excess Barriers, Exact floor((d^2-6d+6)/3)
   Sharpness, and Runner-Up Gap Rigidity"

Zero external dependencies (Python 3 standard library only: fractions, sys).
Zero floating-point arithmetic. Zero assert statements.
Supports:
  default / -I -S -B : fast exact verification of all core theorems
  --full             : extended sweep across families, lifting, and ceiling bounds
  --negative         : runs 4 mathematical trap tests; exits with status 2
"""

import sys
from fractions import Fraction


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def next_odd_prime(n):
    p = n if n >= 5 else 5
    if p % 2 == 0:
        p += 1
    while not is_prime(p):
        p += 2
    return p


def build_odd_erdos_turan_sidon(q):
    if q == 0:
        return 5, []
    p = next_odd_prime(q + 1)
    B = [2 * (2 * p * j + ((j * j) % p)) + 1 for j in range(1, q + 1)]
    return p, B


def build_refaligned_nm(h, k, K=0, M_B_override=None, a_override=None, corrupt_mode=None):
    """Build reflection-aligned non-multiplicity hybrid R_{h,k}(K) for h >= 2, k >= 1, K >= 0.
    k = 2*q (even) or k = 2*q + 1 (odd, includes self-reflected midpoint sigma_nm / 2).
    sigma_nm = (h + 1) * M_B (even), m = sigma_nm - (h - 2), so sigma_nm = m + h - 2.
    Reflections of m-1 and m-2 land on h-1 and h (inside {1..h}), costing ZERO extra drop.
    """
    q = k // 2
    has_mid = (k % 2 == 1)
    p, B = build_odd_erdos_turan_sidon(q)
    if a_override is not None:
        # Compact hand-checkable witness with explicit m and A
        m, A = a_override
        sigma_nm = m + h - 2
        mid = sigma_nm // 2
        M_B = 0
        Asym = [sigma_nm - a for a in A]
    else:
        if M_B_override is not None:
            M_B = M_B_override
        elif q > 0:
            M_B = 4 * B[-1] + 6 + 2 * K
        else:
            M_B = 8 + 2 * K
        sigma_nm = (h + 1) * M_B
        mid = sigma_nm // 2
        m = sigma_nm - (h - 2)
        A = [(h + 1) * b for b in B]
        Asym = [sigma_nm - a for a in A]

    H = [2] * m
    H[0] = 0
    H[m - 1] = 0
    H[m - 2] = 1
    for r in range(1, h + 1):
        H[r] = 1
    for a in A:
        H[a] = 1
    for a in Asym:
        H[a] = 1
    if has_mid:
        H[mid] = 1

    if corrupt_mode == "break_closure":
        H[m - 2] = 2
    elif corrupt_mode == "misalign_mid":
        # Shift midpoint by +1 so it is no longer self-reflected about sigma_nm/2
        H[mid] = 2
        H[mid + 1] = 1
    elif corrupt_mode == "omit_mid":
        H[mid] = 2

    return p, B, M_B, sigma_nm, mid, m, A, Asym, H


def verify_apery_closure(m, H):
    h0 = [r for r in range(m) if H[r] == 0]
    h1 = [r for r in range(m) if H[r] == 1]
    for r1 in h0:
        for r2 in h0:
            carry = 1 if r1 + r2 >= m else 0
            rr = (r1 + r2) % m
            if H[rr] > carry:
                return False, (r1, r2, rr)
    for r1 in h0:
        for r2 in h1:
            if r1 + r2 < m and H[r1 + r2] > 1:
                return False, (r1, r2, r1 + r2)
    return True, None


def compute_e_t_exact(m, H):
    h0 = [r for r in range(m) if H[r] == 0]
    h1 = [r for r in range(m) if H[r] == 1]
    nz0 = [r for r in h0 if r > 0]
    mu = m
    for r in nz0:
        if r < mu:
            mu = r

    decomp = [False] * m
    for r1 in nz0:
        for r2 in nz0:
            carry = 1 if r1 + r2 >= m else 0
            rr = (r1 + r2) % m
            if rr > 0 and carry == H[rr]:
                decomp[rr] = True
    for r1 in nz0:
        for r2 in h1:
            carry = 1 if r1 + r2 >= m else 0
            rr = (r1 + r2) % m
            if rr > 0 and 1 + carry == H[rr]:
                decomp[rr] = True
    n1 = len(h1)
    for i in range(n1):
        r1 = h1[i]
        for j in range(i, n1):
            sm = r1 + h1[j]
            if sm < m and H[sm] == 2:
                decomp[sm] = True

    m_decomp = False
    for r1 in nz0:
        for r2 in nz0:
            if r1 + r2 == m:
                m_decomp = True
                break
        if m_decomp:
            break

    e = (0 if m_decomp else 1) + sum(1 for r in range(1, m) if not decomp[r])

    nonmax = [False] * m
    for r in range(m):
        hr = H[r]
        found = False
        for r2 in nz0:
            carry = 1 if r + r2 >= m else 0
            if hr + carry == H[(r + r2) % m]:
                found = True
                break
        if found:
            nonmax[r] = True
            continue
        if hr <= 1:
            for r2 in h1:
                carry = 1 if r + r2 >= m else 0
                if hr + 1 + carry == H[(r + r2) % m]:
                    found = True
                    break
            if found:
                nonmax[r] = True
    t = sum(1 for r in range(m) if not nonmax[r])
    return mu, e, t


def compute_exact_drop_and_gap(m, H):
    w = [H[r] * m + r for r in range(m)]
    max_c = 2 * max(w)
    counts = [0] * (max_c + 1)
    for i in range(m):
        wi = w[i]
        counts[wi + wi] += 1
        for j in range(i + 1, m):
            counts[wi + w[j]] += 2
    best_cnt = -1
    best_C = -1
    sec_cnt = -1
    sec_C = -1
    for c in range(max_c + 1):
        v = counts[c]
        if v > best_cnt:
            sec_cnt = best_cnt
            sec_C = best_C
            best_cnt = v
            best_C = c
        elif v > sec_cnt:
            sec_cnt = v
            sec_C = c
    return m - best_cnt, best_C, best_cnt, sec_C, sec_cnt, best_cnt - sec_cnt


def nm_aligned_ceiling(d):
    return (d * d - 6 * d + 6) // 3


def optimal_hk(d):
    best_val = -10**9
    best_pair = None
    for h in range(2, d - 3):
        k = d - 3 - h
        val = h * k + (k * k) // 4 - 1
        if val > best_val:
            best_val = val
            best_pair = (h, k)
    return best_pair, best_val


def run_negative_tests():
    traps = 0
    lines = []

    # Trap 1: Breaking closure on minimal d=6 witness (m=16, H[m-2]=2)
    _, _, _, _, _, m1, _, _, H1 = build_refaligned_nm(2, 1, a_override=(16, []), corrupt_mode="break_closure")
    ok1, wit1 = verify_apery_closure(m1, H1)
    if not ok1:
        traps += 1
        lines.append(f"TRAP-1 PASS (detected closure violation on m=16 d=6 witness): {wit1}")
    else:
        lines.append("TRAP-1 FAIL")

    # Trap 2: Misaligning midpoint on d=6 witness (mid -> mid+1) inflates drop from 6 to 7
    _, _, _, _, _, m2, _, _, H2 = build_refaligned_nm(2, 1, K=0, corrupt_mode="misalign_mid")
    d2, _, _, _, _, _ = compute_exact_drop_and_gap(m2, H2)
    if d2 == 7:
        traps += 1
        lines.append(f"TRAP-2 PASS (misaligned midpoint inflates drop): d_m={d2} > 6")
    else:
        lines.append(f"TRAP-2 FAIL (got d_m={d2})")

    # Trap 3: Omitting midpoint on compact d=8 super-linear witness (m=40, a=7) drops t-e below super-linear threshold
    _, _, _, _, _, m3, _, _, H3 = build_refaligned_nm(2, 3, a_override=(40, [7]), corrupt_mode="omit_mid")
    _, e3, t3 = compute_e_t_exact(m3, H3)
    d3, _, _, _, _, _ = compute_exact_drop_and_gap(m3, H3)
    if d3 == 7 and (t3 - e3) <= (d3 - 2):
        traps += 1
        lines.append(f"TRAP-3 PASS (omitting midpoint loses super-linear excess): d_m={d3}, t-e={t3-e3} <= d-2={d3-2}")
    else:
        lines.append("TRAP-3 FAIL")

    # Trap 4: Ceiling sharpness check — no (h, k) with h >= 2, k >= 1, h+k=d-3 can exceed floor((d^2-6d+6)/3)
    exceeded = False
    for d in range(6, 40):
        ceil_d = Fraction(d * d - 6 * d + 6, 3)
        for h in range(2, d - 3):
            k = d - 3 - h
            val = Fraction(h * k + (k * k) // 4 - 1, 1)
            if val > ceil_d:
                exceeded = True
    if not exceeded:
        traps += 1
        lines.append("TRAP-4 PASS (zero violations of exact aligned ceiling floor((d^2-6d+6)/3) for d=6..39)")
    else:
        lines.append("TRAP-4 FAIL")

    for ln in lines:
        print(ln)
    print(f"NEGATIVE SUMMARY: {traps}/4 traps triggered")
    return traps == 4


def run_verification(full_mode=False):
    defects = 0
    print("=== VERIFY REFALIGNNM (EXACT INTEGER + FRACTION) ===")

    # CHECK 1: Algebraic ceiling sharpness floor((d^2-6d+6)/3) for ALL d >= 7
    d_max = 120 if full_mode else 60
    for d in range(7, d_max + 1):
        (h, k), best_val = optimal_hk(d)
        ceil_d = nm_aligned_ceiling(d)
        if best_val != ceil_d:
            print(f"FAIL [CHECK 1] d={d}: best={best_val} != ceil={ceil_d}")
            defects += 1
        # Verify upper bound over all h >= 2, k >= 1, h+k = d-3 in exact Fraction arithmetic
        for hh in range(2, d - 3):
            kk = d - 3 - hh
            val_f = Fraction(hh * kk, 1) + Fraction(kk * kk, 4) - Fraction(1, 1)
            if val_f > Fraction(d * d - 6 * d + 6, 3):
                print(f"FAIL [CHECK 1] upper bound at d={d} h={hh} k={kk}")
                defects += 1
    if defects == 0:
        print(f"[CHECK 1] Exact aligned ceiling floor((d^2-6d+6)/3) sharpness d=7..{d_max}: PASS")

    # CHECK 2: Hand-checkable minimal d=6 positive witness (m=16, mu=15) & minimal d=8 super-linear witness (m=40, mu=39)
    _, _, _, _, mid6, m6, _, _, H6 = build_refaligned_nm(2, 1, a_override=(16, []))
    ok6, _ = verify_apery_closure(m6, H6)
    mu6, e6, t6 = compute_e_t_exact(m6, H6)
    d6, c6, _, _, _, g6 = compute_exact_drop_and_gap(m6, H6)
    if not (ok6 and m6 == 16 and mu6 == 15 and mid6 == 8 and d6 == 6 and e6 == 9 and t6 == 10 and (t6 - e6) == 1 and c6 == 80 and g6 == 1):
        print(f"FAIL [CHECK 2] minimal d=6 witness: ok={ok6} d={d6} e={e6} t={t6} C*={c6} gap={g6}")
        defects += 1
    else:
        print(f"  Minimal d=6 NM positive witness: m={m6} mu={mu6} mid={mid6} e={e6} t={t6} t-e={t6-e6}>0 d_m={d6} C*={c6} gap={g6}")

    _, _, _, _, mid8, m8, _, _, H8 = build_refaligned_nm(2, 3, a_override=(40, [7]))
    ok8, _ = verify_apery_closure(m8, H8)
    mu8, e8, t8 = compute_e_t_exact(m8, H8)
    d8, c8, _, _, _, g8 = compute_exact_drop_and_gap(m8, H8)
    if not (ok8 and m8 == 40 and mu8 == 39 and mid8 == 20 and d8 == 8 and e8 == 25 and t8 == 32 and (t8 - e8) == 7 and (t8 - e8) > (d8 - 2) and c8 == 200 and g8 == 4):
        print(f"FAIL [CHECK 2] minimal d=8 super-linear witness: ok={ok8} d={d8} e={e8} t={t8} C*={c8} gap={g8}")
        defects += 1
    else:
        print(f"  Minimal d=8 NM super-linear witness: m={m8} mu={mu8} mid={mid8} e={e8} t={t8} t-e={t8-e8}>d-2={d8-2} d_m={d8} C*={c8} gap={g8}")
    if defects == 0:
        print("[CHECK 2] Minimal d=6 positive & d=8 super-linear non-multiplicity witnesses: PASS")

    # CHECK 3: Unified family R_{h,k}(0) exact O(m^2) verification for d = 6..12 (and 6..14 in --full)
    d_end = 14 if full_mode else 11
    for d in range(6, d_end + 1):
        (h, k), pred = optimal_hk(d)
        p, B, M_B, sig, mid, m, A, Asym, H = build_refaligned_nm(h, k, K=0)
        ok, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        dm, cstar, _, _, _, gap = compute_exact_drop_and_gap(m, H)
        exp_e = m - (h + h * k + k + (k * k) // 4 + 2)
        exp_t = m - (3 + h + k)
        exp_c = 4 * m + sig
        exp_gap = k + 1
        if not (ok and mu == m - 1 and dm == d and e == exp_e and t == exp_t and (t - e) == pred and cstar == exp_c and gap == exp_gap):
            print(f"FAIL [CHECK 3] d={d} (h={h},k={k}): ok={ok} dm={dm} e={e}/{exp_e} t={t}/{exp_t} C*={cstar}/{exp_c} gap={gap}/{exp_gap}")
            defects += 1
        else:
            print(f"  R_{{{h},{k}}}(0) (d={d}): m={m} mu={mu} e={e} t={t} t-e={t-e} C*={cstar} gap={gap}")
    if defects == 0:
        print(f"[CHECK 3] Unified family R_{{h,k}}(0) exact O(m^2) drop & gap d=6..{d_end}: PASS")

    # CHECK 4: All-K fixed-drop lifting (K = 0, 1, 2) for (h, k) in [(2, 1), (2, 2), (2, 3)]
    for (h, k) in [(2, 1), (2, 2), (2, 3)]:
        base_m = None
        for K in [0, 1, 2]:
            _, _, _, sig, _, m, _, _, H = build_refaligned_nm(h, k, K=K)
            ok, _ = verify_apery_closure(m, H)
            mu, e, t = compute_e_t_exact(m, H)
            dm, cstar, _, _, _, gap = compute_exact_drop_and_gap(m, H)
            if base_m is None:
                base_m = m
            exp_m = base_m + 2 * (h + 1) * K
            exp_exc = h * k + (k * k) // 4 - 1
            if not (ok and mu == m - 1 and m == exp_m and dm == 3 + h + k and (t - e) == exp_exc and gap == k + 1):
                print(f"FAIL [CHECK 4] lifting ({h},{k}) K={K}")
                defects += 1
    if defects == 0:
        print("[CHECK 4] All-K fixed-drop lifting (K in [0, 1, 2]): PASS")

    
    # [CHECK 5] v1.0.1 regression: optimizer d=7..1000, Example 3.2 runner-up c=60, d in {3,4,5} & m=12 witnesses
    for d_test in range(7, 1001):
        n_val = d_test - 3
        k_opt = min(n_val - 2, (2 * n_val + 1) // 3)
        h_opt = n_val - k_opt
        val_opt = h_opt * k_opt + (k_opt * k_opt) // 4 - 1
        ceil_opt = (d_test * d_test - 6 * d_test + 6) // 3
        if not (h_opt >= 2 and k_opt >= 2 and val_opt == ceil_opt):
            print(f"FAIL [CHECK 5] optimizer d={d_test}")
            defects += 1
    # Verify Example 3.2 runner-up center is 60 (N=9), N(79)=N(81)=8
    H16 = [2] * 16
    H16[0] = H16[15] = 0
    for r in (1, 2, 8, 14):
        H16[r] = 1
    w16 = [H16[r] * 16 + r for r in range(16)]
    cnt16 = {}
    for x in w16:
        for y in w16:
            cnt16[x + y] = cnt16.get(x + y, 0) + 1
    if not (cnt16.get(80) == 10 and cnt16.get(60) == 9 and cnt16.get(79) == 8 and cnt16.get(81) == 8):
        print(f"FAIL [CHECK 5] Example 3.2 counts: {cnt16.get(80)}, {cnt16.get(60)}, {cnt16.get(79)}, {cnt16.get(81)}")
        defects += 1
    # Verify d=3, 4, 5 and m=12 (d=6) small witnesses from generators
    def check_gen_witness(gens, m_ref, exp_e, exp_t, exp_d, exp_maxN):
        # Compute Apery set mod m_ref via exact Dijkstra-free DP (all gens > 0)
        INF = 10**9
        ap = [INF] * m_ref
        ap[0] = 0
        changed = True
        while changed:
            changed = False
            for r in range(m_ref):
                if ap[r] < INF:
                    for g in gens:
                        nv = ap[r] + g
                        nr = nv % m_ref
                        if nv < ap[nr]:
                            ap[nr] = nv
                            changed = True
        H_loc = [(ap[r] - r) // m_ref for r in range(m_ref)]
        ok_c, _ = verify_apery_closure(m_ref, H_loc)
        mu_l, e_l, t_l = compute_e_t_exact(m_ref, H_loc)
        dm_l, _, maxN_l, _, _, _ = compute_exact_drop_and_gap(m_ref, H_loc)
        return ok_c and mu_l < m_ref and e_l == exp_e and t_l == exp_t and dm_l == exp_d and maxN_l == exp_maxN

    small_wits = [
        ((9, 10, 12, 13), 13, 4, 5, 3, 10),
        ((9, 10, 12, 13), 10, 4, 5, 4, 6),
        ((11, 12, 13, 15, 16), 12, 5, 6, 5, 7),
        ((11, 12, 13, 14, 18), 12, 5, 6, 6, 6),
    ]
    for gens, m_ref, ee, tt, dd, mn in small_wits:
        if not check_gen_witness(gens, m_ref, ee, tt, dd, mn):
            print(f"FAIL [CHECK 5] small witness {gens} m={m_ref}")
            defects += 1
    if defects == 0:
        print("[CHECK 5] v1.0.1 regression (optimizer d=7..1000, Ex 3.2 c=60, d in {3,4,5,6} witnesses): PASS")

    print(f"VERIFICATION COMPLETE: defects={defects}")
    return defects == 0


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        ok = run_negative_tests()
        sys.exit(2 if ok else 1)
    full_mode = "--full" in args
    ok = run_verification(full_mode=full_mode)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
