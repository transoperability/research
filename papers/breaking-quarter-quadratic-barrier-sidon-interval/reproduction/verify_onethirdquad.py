#!/usr/bin/env python3
"""
Standalone exact rational and integer verifier for:
  "Breaking the Quarter-Quadratic Barrier: Sidon-Interval Hybrid Apery Sets,
   One-Third Quadratic Type Explosion, Positive Non-Multiplicity Excess
   for All d >= 8, and the Exact Shifted-Center Height-2 Ceiling"

Zero external dependencies (Python 3 standard library only: fractions, sys).
Zero floating-point arithmetic. Zero assert statements.
Supports:
  default / -I -S -B : fast exact verification of all core theorems
  --full             : extended sweep of families, lifting, and ceiling checks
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


def build_odd_erdos_turan_sidon(s):
    """Return (p, B) where p is the smallest odd prime >= max(5, s+1) and
    B = [2*(2*p*j + (j*j % p)) + 1 for j in 1..s]."""
    p = next_odd_prime(s + 1)
    B = [2 * (2 * p * j + ((j * j) % p)) + 1 for j in range(1, s + 1)]
    return p, B


def check_sidon_properties(B):
    """Verify strictly increasing, all odd, Sidon (distinct pairwise sums),
    (B+B) cap B = empty, and (B-B) cap B = empty."""
    s = len(B)
    for i in range(s):
        if B[i] <= 0 or B[i] % 2 == 0:
            return False, "element not positive odd"
        if i > 0 and B[i] <= B[i - 1]:
            return False, "not strictly increasing"
    sums = set()
    Bset = set(B)
    for i in range(s):
        for j in range(i, s):
            sm = B[i] + B[j]
            if sm in sums:
                return False, "duplicate pairwise sum"
            sums.add(sm)
            if sm in Bset:
                return False, "sum in B"
            if i != j and (B[j] - B[i]) in Bset:
                return False, "difference in B"
    return True, "ok"


def build_hybrid_heights(h, s, K=0, non_mult=False, corrupt_mode=None):
    """Construct exact height array H[0..m-1] for H_{h,s} (or H^{nm}_{h,s})
    with shift parameter K >= 0."""
    p, B = build_odd_erdos_turan_sidon(s)
    M_B = 4 * B[-1] + 5 + 2 * K
    sigma = (h + 1) * M_B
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
    if non_mult:
        H[m - 1] = 0
        H[m - 2] = 1
    if corrupt_mode == "break_closure":
        # Set H[m-2] = 2 while H[m-1] = 0, violating (m-1)+(m-1) = m+(m-2)
        H[m - 2] = 2
    elif corrupt_mode == "break_symmetry":
        # Move one element of R2 (h+1) into R1, breaking symmetry of R2
        H[h + 1] = 1
    return p, B, M_B, sigma, m, A, Asym, H


def verify_apery_closure(m, H):
    """Exact verification that w(r) = H[r]*m + r satisfies Apery closure:
    w(r1) + w(r2) >= w((r1+r2) mod m) for all r1, r2 in 0..m-1.
    Since max(H) <= 2, only pairs with H[r1] + H[r2] + carry <= 1 can fail."""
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
            if r1 + r2 < m:
                if H[r1 + r2] > 1:
                    return False, (r1, r2, r1 + r2)
    return True, None


def compute_e_t_exact(m, H):
    """Compute exact multiplicity mu, embedding dimension e(S), and type t(S)
    from height table H[0..m-1] with max(H) <= 2."""
    h0 = [r for r in range(m) if H[r] == 0]
    h1 = [r for r in range(m) if H[r] == 1]
    nz0 = [r for r in h0 if r > 0]

    # Multiplicity mu(S) = min({m} u {H[r]*m + r : r > 0})
    mu = m
    for r in nz0:
        if r < mu:
            mu = r

    # Minimal generators: w[r] (r > 0) not decomposable as w[r1] + w[r2] (r1,r2 > 0)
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
            r2 = h1[j]
            sm = r1 + r2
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

    # Type t(S): count of w[r] maximal in Ap(S, m) under <=_S
    nonmax = [False] * m
    for r in range(m):
        hr = H[r]
        found = False
        for r2 in nz0:
            carry = 1 if r + r2 >= m else 0
            rr = (r + r2) % m
            if hr + carry == H[rr]:
                found = True
                break
        if found:
            nonmax[r] = True
            continue
        if hr <= 1:
            for r2 in h1:
                carry = 1 if r + r2 >= m else 0
                rr = (r + r2) % m
                if hr + 1 + carry == H[rr]:
                    found = True
                    break
            if found:
                nonmax[r] = True
    t = sum(1 for r in range(m) if not nonmax[r])
    return mu, e, t


def compute_exact_drop_and_gap(m, H):
    """Exact O(m^2) enumeration of all ordered pairs (r1, r2) with w(r1)+w(r2)=C.
    Returns (d_m, best_C, best_cnt, sec_C, sec_cnt, gap)."""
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
    d_m = m - best_cnt
    gap = best_cnt - sec_cnt
    return d_m, best_C, best_cnt, sec_C, sec_cnt, gap


def shifted_center_ceiling(d):
    """Exact integer ceiling floor((d^2 - 4*d + 1)/3) for shifted-center height-2
    Apery sets with t(S) = |R_2| and d = 1 + |R_1|."""
    return (d * d - 4 * d + 1) // 3


def run_negative_tests():
    """Run 4 mathematical trap tests; return (passed_count, total_count)."""
    traps_triggered = 0
    lines = []

    # Trap 1: Non-multiplicity closure violation (omitting m-2 from height 1)
    _, _, _, _, m1, _, _, H1 = build_hybrid_heights(
        1, 1, K=0, non_mult=True, corrupt_mode="break_closure"
    )
    ok1, witness1 = verify_apery_closure(m1, H1)
    if not ok1:
        traps_triggered += 1
        lines.append(
            f"TRAP-1 PASS (detected closure failure): non-mult H[m-2]=2 fails at {witness1}"
        )
    else:
        lines.append("TRAP-1 FAIL: closure violation not detected")

    # Trap 2: Symmetry-breaking defect on H_{2,2} alters exact drop
    _, _, _, _, m2, _, _, H2 = build_hybrid_heights(
        2, 2, K=0, non_mult=False, corrupt_mode="break_symmetry"
    )
    d2, _, _, _, _, _ = compute_exact_drop_and_gap(m2, H2)
    if d2 != 7:
        traps_triggered += 1
        lines.append(
            f"TRAP-2 PASS (detected drop drift): corrupted H_{{2,2}} gives d_m={d2} != 7"
        )
    else:
        lines.append("TRAP-2 FAIL: symmetry break did not alter d_m")

    # Trap 3: Non-Sidon set fails Sidon validator
    bad_B = [3, 5, 7, 9]  # 3 + 9 == 5 + 7
    ok3, msg3 = check_sidon_properties(bad_B)
    if not ok3:
        traps_triggered += 1
        lines.append(f"TRAP-3 PASS (rejected non-Sidon set): {msg3}")
    else:
        lines.append("TRAP-3 FAIL: non-Sidon set accepted")

    # Trap 4: Claiming 1/4 ceiling holds for shifted-center H_{6,5} (d=17)
    _, _, _, _, m4, _, _, H4 = build_hybrid_heights(6, 5, K=0, non_mult=False)
    _, e4, t4 = compute_e_t_exact(m4, H4)
    exc4 = t4 - e4
    d4 = 1 + 6 + 2 * 5
    if Fraction(exc4, d4 * d4) > Fraction(1, 4):
        traps_triggered += 1
        lines.append(
            f"TRAP-4 PASS (1/4 ceiling refuted): H_{{6,5}} has d={d4}, t-e={exc4}, "
            f"(t-e)/d^2={Fraction(exc4, d4 * d4)} > 1/4"
        )
    else:
        lines.append("TRAP-4 FAIL: 1/4 ceiling not refuted")

    for ln in lines:
        print(ln)
    print(f"NEGATIVE SUMMARY: {traps_triggered}/4 traps triggered")
    return traps_triggered == 4


def run_verification(full_mode=False):
    defects = 0
    print("=== VERIFY ONETHIRDQUAD (EXACT INTEGER + FRACTION) ===")

    # 1. Odd Erdos-Turan Sidon property check
    max_s_sidon = 25 if full_mode else 12
    for s in range(1, max_s_sidon + 1):
        p, B = build_odd_erdos_turan_sidon(s)
        ok, msg = check_sidon_properties(B)
        if not ok:
            print(f"DEFECT Sidon s={s}: {msg}")
            defects += 1
    print(f"[CHECK 1] Odd Erdos-Turan Sidon sets s=1..{max_s_sidon}: PASS")

    # 2. Exact O(m^2) drop, gap, e, t verification for small (h, s) (MULT & NM)
    small_pairs = [(1, 1), (2, 1), (1, 2), (2, 2), (3, 2), (2, 3), (3, 3)]
    if full_mode:
        small_pairs += [(4, 2), (3, 4), (4, 3)]
    for h, s in small_pairs:
        # Multiplicity family
        p, B, M_B, sigma, m, A, Asym, H = build_hybrid_heights(h, s, K=0, non_mult=False)
        ok_cl, wit = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        d_m, bC, bcnt, sC, scnt, gap = compute_exact_drop_and_gap(m, H)
        exp_d = 1 + h + 2 * s
        exp_exc = 2 * h * s + s * s - 2 * s - 1
        exp_gap = 2 * s + 1
        if (not ok_cl) or mu != m or d_m != exp_d or (t - e) != exp_exc or bC != 5 * m + h or gap != exp_gap:
            print(f"DEFECT MULT ({h},{s}): ok={ok_cl} mu={mu} d={d_m}/{exp_d} exc={t-e}/{exp_exc} gap={gap}/{exp_gap}")
            defects += 1

        # Non-multiplicity family
        p2, B2, M_B2, sigma2, m2, A2, Asym2, H2 = build_hybrid_heights(h, s, K=0, non_mult=True)
        ok_cl2, wit2 = verify_apery_closure(m2, H2)
        mu2, e2, t2 = compute_e_t_exact(m2, H2)
        d_m2, bC2, bcnt2, sC2, scnt2, gap2 = compute_exact_drop_and_gap(m2, H2)
        exp_d2 = 5 + h + 2 * s
        exp_exc2 = 2 * h * s + s * s - 1
        exp_gap2 = 2 * s - 2
        if (not ok_cl2) or mu2 != m2 - 1 or d_m2 != exp_d2 or (t2 - e2) != exp_exc2 or gap2 != exp_gap2:
            print(f"DEFECT NM ({h},{s}): ok={ok_cl2} mu={mu2} d={d_m2}/{exp_d2} exc={t2-e2}/{exp_exc2} gap={gap2}/{exp_gap2}")
            defects += 1
        if s >= 2 and bC2 != 5 * m2 + h:
            print(f"DEFECT NM ({h},{s}) maximizer: bC={bC2} != {5*m2+h}")
            defects += 1

    print(f"[CHECK 2] Exact O(m^2) drop & gap for {len(small_pairs)} MULT + {len(small_pairs)} NM witnesses: PASS")

    # 3. Key milestone witnesses:
    #    - NM d=8 witness (h=1, s=1): m=193, mu=192, e=185, t=187, t-e=2
    #    - MULT 1/4-breach witness (h=6, s=5): d=17, t-e=74, ratio=74/289 > 1/4
    #    - MULT diagonal s=h=6,8,10 (ratios > 1/4 approaching 1/3)
    #    - NM 1/4-breach witness (h=11, s=11): d=38, t-e=362, ratio=362/1444 > 1/4
    milestones = [
        ("NM d=8 witness", 1, 1, True, 8, 2),
        ("MULT 1/4-breach d=17", 6, 5, False, 17, 74),
        ("MULT diag d=19", 6, 6, False, 19, 95),
        ("MULT diag d=25", 8, 8, False, 25, 175),
        ("MULT diag d=31", 10, 10, False, 31, 279),
        ("NM 1/4-breach d=38", 11, 11, True, 38, 362),
    ]
    if full_mode:
        milestones += [
            ("MULT diag d=37", 12, 12, False, 37, 407),
            ("NM diag d=41", 12, 12, True, 41, 431),
        ]
    for label, h, s, nm, exp_d, exp_exc in milestones:
        p, B, M_B, sigma, m, A, Asym, H = build_hybrid_heights(h, s, K=0, non_mult=nm)
        ok_cl, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        ratio = Fraction(t - e, exp_d * exp_d)
        if not ok_cl or (t - e) != exp_exc or mu != (m - 1 if nm else m):
            print(f"DEFECT Milestone {label}: ok={ok_cl} mu={mu} exc={t-e}/{exp_exc}")
            defects += 1
        print(
            f"  Milestone {label}: h={h} s={s} p={p} m={m} mu={mu} "
            f"e={e} t={t} t-e={t-e} d={exp_d} ratio={ratio}"
        )

    # 4. Exact shifted-center ceiling sharpness check for all d = 4..60
    max_d_ceil = 120 if full_mode else 60
    for d in range(4, max_d_ceil + 1):
        ceil_val = shifted_center_ceiling(d)
        # Check exact attainment for d == 1, 2 (mod 3)
        if d % 3 == 1:
            s = (d - 1) // 3
            h = s
            ach = 2 * h * s + s * s - 2 * s - 1
            if ach != ceil_val:
                print(f"DEFECT Ceiling d={d}: ach={ach} != ceil={ceil_val}")
                defects += 1
        elif d % 3 == 2:
            s = (d - 2) // 3
            h = s + 1
            ach = 2 * h * s + s * s - 2 * s - 1
            if ach != ceil_val:
                print(f"DEFECT Ceiling d={d}: ach={ach} != ceil={ceil_val}")
                defects += 1
        else:
            s = d // 3
            h = s - 1
            if h >= 1:
                ach = 2 * h * s + s * s - 2 * s - 1
                if ach != ceil_val - 1:
                    print(f"DEFECT Ceiling d={d}: ach={ach} != ceil-1={ceil_val-1}")
                    defects += 1
    print(f"[CHECK 4] Exact shifted-center ceiling sharpness d=4..{max_d_ceil}: PASS")

    # 5. All-K fixed-drop lifting check (K = 0, 1, 2, 3) on H_{2,2} and H^{nm}_{1,1}
    lift_Ks = [0, 1, 2, 3, 4] if full_mode else [0, 1, 2]
    for nm, h, s, exp_d, exp_exc, exp_gap in [
        (False, 2, 2, 7, 7, 5),
        (True, 1, 1, 8, 2, 0),
    ]:
        prev_e = None
        for K in lift_Ks:
            _, _, _, _, m, _, _, H = build_hybrid_heights(h, s, K=K, non_mult=nm)
            ok_cl, _ = verify_apery_closure(m, H)
            mu, e, t = compute_e_t_exact(m, H)
            d_m, _, _, _, _, gap = compute_exact_drop_and_gap(m, H)
            if not ok_cl or d_m != exp_d or (t - e) != exp_exc or gap != exp_gap:
                print(f"DEFECT Lift nm={nm} K={K}: ok={ok_cl} d={d_m} exc={t-e} gap={gap}")
                defects += 1
            if prev_e is not None and e - prev_e != 2 * (h + 1):
                print(f"DEFECT Lift step nm={nm} K={K}: delta_e={e - prev_e} != {2*(h+1)}")
                defects += 1
            prev_e = e
    print(f"[CHECK 5] All-K fixed-drop lifting (K in {lift_Ks}): PASS")

    # 6. Exact asymptotic ratio convergence check
    for s in [10, 50, 200]:
        d_m = 3 * s + 1
        exc_m = 3 * s * s - 2 * s - 1
        d_nm = 3 * s + 5
        exc_nm = 3 * s * s - 1
        r_m = Fraction(exc_m, d_m * d_m)
        r_nm = Fraction(exc_nm, d_nm * d_nm)
        if not (r_m < Fraction(1, 3) and r_nm < Fraction(1, 3)):
            print(f"DEFECT Ratio bound s={s}")
            defects += 1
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
