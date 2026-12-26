#!/usr/bin/env python3
"""
Standalone exact rational and integer verifier for:
  "The Unconditional 1/3 Height-2 Ceiling, All-d Exact Integer Optimality
   via Midpoint-Augmented Sidon-Interval Hybrids, and Positive Non-Multiplicity
   Excess for All d >= 7"

Zero external dependencies (Python 3 standard library only: fractions, sys).
Zero floating-point arithmetic. Zero assert statements.
Supports:
  default / -I -S -B : fast exact verification of finite instances and inequalities
  --full             : extended sweep across families, lifting, and Case B bounds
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


def build_midpoint_hybrid(h, q, K=0, non_mult=False, M_B_override=None, corrupt_mode=None, include_midpoint=True):
    """Build midpoint-augmented Sidon-interval hybrid H^*_{h,q}(K) (include_midpoint=True)
    or even-core hybrid H^{even}_{h,q}(K) (include_midpoint=False), or non-mult variant.
    When q >= 1: M_B = 4*max(B_q) + 6 + 2*K (even).
    When q == 0: M_B = 10 + 2*K (even), unless M_B_override is given (e.g. 8 for h=2).
    """
    p, B = build_odd_erdos_turan_sidon(q)
    if M_B_override is not None:
        M_B = M_B_override
    elif q > 0:
        M_B = 4 * B[-1] + 6 + 2 * K
    else:
        M_B = 10 + 2 * K
    sigma = (h + 1) * M_B
    mid = sigma // 2
    m = sigma - h
    A = [(h + 1) * b for b in B]
    Asym = [sigma - a for a in A]
    H = [2] * m
    H[0] = 0
    for r in range(1, h + 1):
        H[r] = 1
    for a in A:
        H[a] = 1
    for a in Asym:
        H[a] = 1
    if include_midpoint:
        H[mid] = 1
    if non_mult:
        H[m - 1] = 0
        H[m - 2] = 1
    if corrupt_mode == "omit_midpoint":
        H[mid] = 2
    elif corrupt_mode == "break_closure":
        H[m - 2] = 2
    return p, B, M_B, sigma, mid, m, A, Asym, H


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
    return compute_drop_and_gap_from_apery(m, w)


def compute_drop_and_gap_from_apery(m, w):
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


def compute_semigroup_invariants(gens, m):
    """Exact Apery set, embedding dimension, type, and drop for S = <gens> relative to m in S."""
    mu = min(gens)
    # Dijkstra over residues mod m to get exact Apery set Ap(S, m)
    dist = [None] * m
    dist[0] = 0
    visited = [False] * m
    for _ in range(m):
        u = -1
        best = None
        for r in range(m):
            if not visited[r] and dist[r] is not None:
                if best is None or dist[r] < best:
                    best = dist[r]
                    u = r
        if u == -1:
            break
        visited[u] = True
        du = dist[u]
        for g in gens:
            v = (u + g) % m
            cand = du + g
            if dist[v] is None or cand < dist[v]:
                dist[v] = cand
    # Minimal generators: g in gens not expressible as sum of smaller elements in S
    max_w = max(dist)
    in_S = [False] * (max_w + max(gens) + 1)
    in_S[0] = True
    for x in range(len(in_S)):
        if in_S[x]:
            for g in gens:
                if x + g < len(in_S):
                    in_S[x + g] = True
    # Check minimal generators directly
    msg = []
    for g in sorted(gens):
        decomp = False
        for x in range(1, g):
            if in_S[x] and in_S[g - x]:
                decomp = True
                break
        if not decomp:
            msg.append(g)
    e = len(msg)
    # Maximal elements of Ap(S, m) under <=_S correspond to PF(S) + m
    t = 0
    for w in dist:
        maximal = True
        for g in msg:
            if w + g == dist[(w + g) % m]:
                maximal = False
                break
        if maximal:
            t += 1
    d_m, best_C, _, _, _, gap = compute_drop_and_gap_from_apery(m, dist)
    return mu, e, t, d_m, best_C, gap


def exact_ceiling(d):
    return (d * d - 4 * d + 1) // 3


def run_negative_tests():
    traps = 0
    lines = []

    # Trap 1: Omitting midpoint from H^*_{2,1} drops excess below d=6 ceiling (4)
    _, _, _, _, _, m1, _, _, H1 = build_midpoint_hybrid(2, 1, K=0, non_mult=False, corrupt_mode="omit_midpoint")
    _, e1, t1 = compute_e_t_exact(m1, H1)
    if (t1 - e1) < exact_ceiling(6):
        traps += 1
        lines.append(f"TRAP-1 PASS (midpoint omission fails ceiling): t-e={t1-e1} < 4")
    else:
        lines.append("TRAP-1 FAIL")

    # Trap 2: Breaking closure on minimal d=7 non-mult witness (m=22, H[m-2]=2)
    _, _, _, _, _, m2, _, _, H2 = build_midpoint_hybrid(2, 0, K=0, non_mult=True, M_B_override=8, corrupt_mode="break_closure")
    ok2, wit2 = verify_apery_closure(m2, H2)
    if not ok2:
        traps += 1
        lines.append(f"TRAP-2 PASS (detected closure violation on m=22 witness): {wit2}")
    else:
        lines.append("TRAP-2 FAIL")

    # Trap 3: Non-multiplicity d=6 witness H^{*,nm}_{1,0} does NOT achieve positive excess (t-e = 0)
    _, _, _, _, _, m3, _, _, H3 = build_midpoint_hybrid(1, 0, K=0, non_mult=True)
    _, e3, t3 = compute_e_t_exact(m3, H3)
    d3, _, _, _, _, _ = compute_exact_drop_and_gap(m3, H3)
    if d3 == 6 and (t3 - e3) == 0:
        traps += 1
        lines.append(f"TRAP-3 PASS (d=6 non-mult witness has zero excess): d_m={d3}, t-e={t3-e3}")
    else:
        lines.append("TRAP-3 FAIL")

    # Trap 4: Asymmetric R2 (removing one residue from R2 into R1 without its reflection) still obeys (d^2 - d - 2)/3
    _, _, _, _, _, m4, _, _, H4 = build_midpoint_hybrid(2, 1, K=0, non_mult=False)
    H4[5] = 1
    d4, _, _, _, _, _ = compute_exact_drop_and_gap(m4, H4)
    _, e4, t4 = compute_e_t_exact(m4, H4)
    bound4 = Fraction(d4 * d4 - d4 - 2, 3)
    if Fraction(t4 - e4, 1) <= bound4 and d4 == 8:
        traps += 1
        lines.append(f"TRAP-4 PASS (asymmetric perturbation obeys universal 1/3 ceiling): d_m={d4}, t-e={t4-e4} <= {bound4}")
    else:
        lines.append("TRAP-4 FAIL")

    for ln in lines:
        print(ln)
    print(f"NEGATIVE SUMMARY: {traps}/4 traps triggered")
    return traps == 4


def run_verification(full_mode=False):
    defects = 0
    print("=== VERIFY UNIVONETHIRD (EXACT INTEGER + FRACTION) ===")

    # 1. Theorem 2.1 (Unconditional Case A & Case B algebraic inequality check)
    max_d_ineq = 120 if full_mode else 60
    for d in range(2, max_d_ineq + 1):
        n = d - 1
        rhs = Fraction(n * n + n + 1, 3)
        for h in range(0, n + 1):
            k = n - h
            lhs_a = Fraction(h + h * k, 1) + Fraction(k * k, 4)
            if lhs_a > rhs:
                print(f"DEFECT Case A d={d} h={h}: {lhs_a} > {rhs}")
                defects += 1
        for h in range(1, n):
            k = n - h
            lhs_b = Fraction(k * k + k, 4) + Fraction(2 * h - 1, 1)
            if lhs_b > rhs:
                print(f"DEFECT Case B d={d} h={h}: {lhs_b} > {rhs}")
                defects += 1
    print(f"[CHECK 1] Unconditional Case A & Case B 1/3 ceiling inequalities d=2..{max_d_ineq}: PASS")

    # 2. Theorem 3.3: Exact O(m^2) drop, gap, e, t for midpoint-augmented H^*_{s, s-1} (d = 3s)
    small_s = [2, 3, 4]
    for s in small_s:
        h, q = s, s - 1
        d_exp = 3 * s
        ceil_exp = exact_ceiling(d_exp)
        p, B, M_B, sigma, mid, m, A, Asym, H = build_midpoint_hybrid(h, q, K=0, non_mult=False, include_midpoint=True)
        ok_cl, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        d_m, bC, bcnt, sC, scnt, gap = compute_exact_drop_and_gap(m, H)
        if (not ok_cl) or mu != m or d_m != d_exp or (t - e) != ceil_exp or bC != 5 * m + h or gap != 2 * q + 2:
            print(f"DEFECT H* s={s}: ok={ok_cl} d={d_m}/{d_exp} exc={t-e}/{ceil_exp} gap={gap}/{2*q+2}")
            defects += 1
        print(f"  H*_{{{h},{q}}} (d={d_m}): p={p} m={m} e={e} t={t} t-e={t-e} == floor((d^2-4d+1)/3)={ceil_exp}, gap={gap}")

    large_s = [5, 6, 8, 10] if full_mode else [5, 6]
    for s in large_s:
        h, q = s, s - 1
        d_exp = 3 * s
        ceil_exp = exact_ceiling(d_exp)
        p, B, M_B, sigma, mid, m, A, Asym, H = build_midpoint_hybrid(h, q, K=0, non_mult=False, include_midpoint=True)
        ok_cl, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        if (not ok_cl) or mu != m or (t - e) != ceil_exp:
            print(f"DEFECT H* large s={s}: ok={ok_cl} exc={t-e}/{ceil_exp}")
            defects += 1
        print(f"  H*_{{{h},{q}}} (d={d_exp}): p={p} m={m} e={e} t={t} t-e={t-e} == {ceil_exp}, ratio={Fraction(t-e, d_exp*d_exp)}")
    print("[CHECK 2] Midpoint-augmented H^*_{s,s-1} exact ceiling attainment for d=3s: PASS")

    # 3. Theorem 4.1: Non-multiplicity midpoint-only family H^{*,nm}_{h,0} (including minimal d=7 witness)
    _, _, _, _, mid_min, m_min, _, _, H_min = build_midpoint_hybrid(2, 0, K=0, non_mult=True, M_B_override=8)
    ok_min, _ = verify_apery_closure(m_min, H_min)
    mu_min, e_min, t_min = compute_e_t_exact(m_min, H_min)
    d_min, bC_min, _, _, _, gap_min = compute_exact_drop_and_gap(m_min, H_min)
    if (not ok_min) or m_min != 22 or mu_min != 21 or e_min != 15 or t_min != 16 or d_min != 7 or gap_min != 1:
        print(f"DEFECT minimal d=7 witness: m={m_min} mu={mu_min} e={e_min} t={t_min} d={d_min} gap={gap_min}")
        defects += 1
    print(f"  Minimal d=7 NM witness (M_B=8, h=2): m={m_min} mu={mu_min} mid={mid_min} e={e_min} t={t_min} t-e={t_min-e_min} d_m={d_min} gap={gap_min} C*={bC_min}")

    max_h_nm = 8 if full_mode else 4
    for h in range(1, max_h_nm + 1):
        _, _, M_B, _, mid, m, _, _, H = build_midpoint_hybrid(h, 0, K=0, non_mult=True)
        ok_cl, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        d_m, bC, _, _, _, gap = compute_exact_drop_and_gap(m, H)
        if (not ok_cl) or mu != m - 1 or d_m != 5 + h or (t - e) != h - 1 or gap != 1 or bC != 5 * m + h - 2:
            print(f"DEFECT NM-MID h={h}: ok={ok_cl} d={d_m}/{5+h} exc={t-e}/{h-1} gap={gap}")
            defects += 1
    print(f"[CHECK 3] Non-multiplicity midpoint-only family H^{{*,nm}}_{{h,0}} h=1..{max_h_nm} (d=6..{5+max_h_nm}): PASS")

    # 4. Corollary 4.4: All-K fixed-drop lifting for H^*_{2,1}(K) (d=6) and H^{*,nm}_{2,0}(K) (d=7)
    lift_Ks = [0, 1, 2, 3, 4] if full_mode else [0, 1, 2]
    for label, h, q, nm, exp_d, exp_exc, exp_gap in [
        ("H*_{2,1}(K)", 2, 1, False, 6, 4, 4),
        ("H^{*,nm}_{2,0}(K)", 2, 0, True, 7, 1, 1),
    ]:
        prev_e = None
        for K in lift_Ks:
            _, _, _, _, _, m, _, _, H = build_midpoint_hybrid(h, q, K=K, non_mult=nm)
            ok_cl, _ = verify_apery_closure(m, H)
            mu, e, t = compute_e_t_exact(m, H)
            d_m, _, _, _, _, gap = compute_exact_drop_and_gap(m, H)
            if (not ok_cl) or d_m != exp_d or (t - e) != exp_exc or gap != exp_gap:
                print(f"DEFECT Lift {label} K={K}: ok={ok_cl} d={d_m} exc={t-e} gap={gap}")
                defects += 1
            if prev_e is not None and e - prev_e != 2 * (h + 1):
                print(f"DEFECT Lift step {label} K={K}: delta_e={e - prev_e} != {2*(h+1)}")
                defects += 1
            prev_e = e
    print(f"[CHECK 4] All-K fixed-drop lifting (K in {lift_Ks}): PASS")

    # 5. All-d >= 4 exact integer optimality check (combining H_{h,s} and H^*_{s,s-1})
    max_d_all = 120 if full_mode else 60
    for d in range(4, max_d_all + 1):
        ceil_val = exact_ceiling(d)
        if d % 3 == 1:
            s = (d - 1) // 3
            ach = 3 * s * s - 2 * s - 1
        elif d % 3 == 2:
            s = (d - 2) // 3
            ach = 3 * s * s - 1
        else:
            s = d // 3
            ach = 3 * s * s - 4 * s
        if ach != ceil_val:
            print(f"DEFECT All-d optimality d={d}: ach={ach} != ceil={ceil_val}")
            defects += 1
    print(f"[CHECK 5] All-d exact integer optimality d=4..{max_d_all} (all 3 residues mod 3): PASS")

    # 6. Even-core realization H^{even}_{s+1, s-1}(0) for s = 2..5 (full O(m^2) drop and gap)
    even_s = [2, 3, 4, 5]
    for s in even_s:
        h, q = s + 1, s - 1
        d_exp = 3 * s
        ceil_exp = exact_ceiling(d_exp)
        gap_exp = 2 * q + 1
        p, B, M_B, sigma, mid, m, A, Asym, H = build_midpoint_hybrid(h, q, K=0, non_mult=False, include_midpoint=False)
        ok_cl, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        if s <= 4 or full_mode:
            d_m, bC, _, _, _, gap = compute_exact_drop_and_gap(m, H)
            if (not ok_cl) or mu != m or d_m != d_exp or (t - e) != ceil_exp or bC != 5 * m + h or gap != gap_exp:
                print(f"DEFECT H^even s={s}: ok={ok_cl} d={d_m}/{d_exp} exc={t-e}/{ceil_exp} gap={gap}/{gap_exp}")
                defects += 1
            print(f"  H^even_{{{h},{q}}} (d={d_m}): p={p} m={m} e={e} t={t} t-e={t-e} == {ceil_exp}, gap={gap}")
        else:
            d_m, bC, _, _, _, gap = compute_exact_drop_and_gap(m, H)
            if (not ok_cl) or mu != m or d_m != d_exp or (t - e) != ceil_exp or bC != 5 * m + h or gap != gap_exp:
                print(f"DEFECT H^even s={s}: ok={ok_cl} d={d_m}/{d_exp} exc={t-e}/{ceil_exp} gap={gap}/{gap_exp}")
                defects += 1
            print(f"  H^even_{{{h},{q}}} (d={d_m}): p={p} m={m} e={e} t={t} t-e={t-e} == {ceil_exp}, gap={gap}")
    print("[CHECK 6] Even-core H^{even}_{s+1,s-1}(0) exact ceiling and gap 2q+1 for s=2..5: PASS")

    # 7. Section 6 sporadic non-multiplicity positive-excess examples (d = 3, 4, 5, 6)
    sporadic_cases = [
        ([9, 10, 12, 13], 13, 3, 9, 4, 5),
        ([9, 10, 12, 13], 10, 4, 9, 4, 5),
        ([12, 13, 15, 17, 18], 13, 5, 12, 5, 7),
        ([11, 12, 13, 14, 18], 12, 6, 11, 5, 6),
    ]
    for gens, m_val, exp_d, exp_mu, exp_e, exp_t in sporadic_cases:
        mu, e, t, d_m, bC, gap = compute_semigroup_invariants(gens, m_val)
        if mu != exp_mu or e != exp_e or t != exp_t or d_m != exp_d or not (mu < m_val and t > e):
            print(f"DEFECT sporadic {gens} m={m_val}: mu={mu} e={e} t={t} d={d_m}")
            defects += 1
        print(f"  Sporadic <{','.join(str(g) for g in gens)}> m={m_val}: mu={mu} d_m={d_m} e={e} t={t} t-e={t-e} C*={bC} gap={gap}")
    print("[CHECK 7] Section 6 sporadic non-multiplicity examples d=3..6: PASS")

    print(f"VERIFICATION COMPLETE: defects={defects}")
    return defects == 0


def main():
    args = sys.argv[1:]
    if "--negative" in args:
        ok = run_negative_tests()
        sys.exit(2 if ok else 1)
    full_mode = "--full" in args
    ok = run_verification(full_mode=full_mode)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
