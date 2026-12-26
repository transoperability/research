#!/usr/bin/env python3
"""
Standalone exact integer and rational verifier for:
  "Comb-Generator Non-Multiplicity Apery Sets: Exact d >= 3 Positive Excess
   Threshold, Super-Linear Excess for All d >= 6, and All-K Drop-3 Lifting"

Zero external dependencies (Python 3 standard library only: fractions, sys).
Zero floating-point arithmetic. Zero assert statements.
Supports:
  default / -I -S -B : fast exact verification of all core theorems
  --full             : extended sweep (G_b for b = 1..25, D_3(K) for K = 0..20)
  --negative         : runs 4 mathematical trap tests; exits with status 2
"""

import sys
from fractions import Fraction


def build_comb_family(b, corrupt_mode=None):
    """Build comb-generator semigroup S_b at m = 6b + 7, mu = 4b + 5 (b >= 1)."""
    mu = 4 * b + 5
    m = 6 * b + 7
    H = [1] * m
    H[0] = 0
    H[mu] = 0
    H[mu + 1] = 0
    for j in range(1, b + 1):
        H[mu + 2 * j + 1] = 0
    for r in range(1, 2 * b + 3):
        H[r] = 2

    if corrupt_mode == "break_closure":
        # Raising a height-0 generator sum 2*mu mod m = 2b+3 to height 2 violates closure
        H[2 * b + 3] = 2
    elif corrupt_mode == "fill_comb_gap":
        # Filling the comb gap mu + 2 into height 0 destroys the odd-gap PF element and excess
        H[mu + 2] = 0
    elif corrupt_mode == "shift_m_down":
        # Evaluating S_1 at m = 10 instead of m = 13 gives d = 4 instead of d = 3
        m = 10
        H = [2] * m
        H[0] = 0
        H[9] = 0
        H[8] = 1
        H[2] = 1
        H[3] = 1
    return mu, m, H


def build_drop3_lift(K, corrupt_mode=None):
    """Build all-K fixed-drop-3 family D_3(K):
    S_{1,K} = <9+2K, 10+2K, 12+2K, ..., 13+3K> at m = 13 + 3K, mu = 9 + 2K.
    Height partition:
      H^{-1}(0) = {0, mu, mu+1} U [mu+3, m-1]
      H^{-1}(2) = [1, 4+K]
      H^{-1}(1) = [5+K, mu-1] U {mu+2}
    """
    mu = 9 + 2 * K
    m = 13 + 3 * K
    H = [1] * m
    H[0] = 0
    H[mu] = 0
    H[mu + 1] = 0
    for r in range(mu + 3, m):
        H[r] = 0
    for r in range(1, 5 + K):
        H[r] = 2
    if corrupt_mode == "fill_gap":
        H[mu + 2] = 0
    return mu, m, H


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
    mu = min(nz0) if nz0 else m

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


def run_negative_tests():
    traps = 0
    lines = []

    # Trap 1: Breaking Apery closure on G_3 (b=3, m=25)
    _, m1, H1 = build_comb_family(3, corrupt_mode="break_closure")
    ok1, wit1 = verify_apery_closure(m1, H1)
    if not ok1:
        traps += 1
        lines.append(f"TRAP-1 PASS (detected closure violation on G_3, m=25): {wit1}")
    else:
        lines.append("TRAP-1 FAIL")

    # Trap 2: Filling the comb gap mu+2 in D_3(0) (m=13) destroys positive excess
    _, m2, H2 = build_drop3_lift(0, corrupt_mode="fill_gap")
    _, e2, t2 = compute_e_t_exact(m2, H2)
    if (t2 - e2) <= 0:
        traps += 1
        lines.append(f"TRAP-2 PASS (filling comb gap in D_3(0) kills positive excess): e={e2}, t={t2}, t-e={t2-e2}")
    else:
        lines.append("TRAP-2 FAIL")

    # Trap 3: Evaluating S_1 = <9,10,12,13> at m=10 instead of m=13 raises drop from 3 to 4
    _, m3, H3 = build_comb_family(1, corrupt_mode="shift_m_down")
    d3, _, _, _, _, _ = compute_exact_drop_and_gap(m3, H3)
    if d3 == 4:
        traps += 1
        lines.append(f"TRAP-3 PASS (evaluating S_1 at m=10 yields d_10={d3} > 3, confirming m=13 is essential)")
    else:
        lines.append("TRAP-3 FAIL")

    # Trap 4: Filling comb gap mu+2 in G_3 (b=3, d=6) destroys super-linear excess (t-e <= d-2)
    _, m4, H4 = build_comb_family(3, corrupt_mode="fill_comb_gap")
    _, e4, t4 = compute_e_t_exact(m4, H4)
    d4, _, _, _, _, _ = compute_exact_drop_and_gap(m4, H4)
    if (t4 - e4) <= (d4 - 2):
        traps += 1
        lines.append(f"TRAP-4 PASS (filling comb gap in G_3 kills super-linear excess): d={d4}, t-e={t4-e4} <= d-2={d4-2}")
    else:
        lines.append("TRAP-4 FAIL")

    for ln in lines:
        print(ln)
    print(f"NEGATIVE SUMMARY: {traps}/4 traps triggered")
    return traps == 4


def run_verification(full_mode=False):
    defects = 0
    print("=== VERIFY EXACTDROP3 (EXACT INTEGER + FRACTION) ===")

    # CHECK 1: All-K fixed-drop-3 lifting D_3(K) for K = 0..10 (0..20 in --full)
    K_max = 20 if full_mode else 10
    for K in range(0, K_max + 1):
        exp_mu, m, H = build_drop3_lift(K)
        ok, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        dm, cstar, _, sec_c, _, gap = compute_exact_drop_and_gap(m, H)
        exp_gap = 1 if K == 0 else 3
        if not (
            ok
            and mu == exp_mu
            and m == 13 + 3 * K
            and e == 4 + K
            and t == 5 + K
            and (t - e) == 1
            and dm == 3
            and cstar == 3 * m
            and gap == exp_gap
        ):
            print(f"FAIL [CHECK 1] D_3({K}): ok={ok} mu={mu} m={m} e={e} t={t} dm={dm} C*={cstar} gap={gap}")
            defects += 1
    if defects == 0:
        print(f"[CHECK 1] All-K fixed-drop-3 family D_3(K) (K=0..{K_max}, d=3, t-e=1, C*=3m): PASS")

    # CHECK 2: Comb-generator family G_b for b = 1..12 (1..25 in --full)
    b_max = 25 if full_mode else 12
    for b in range(1, b_max + 1):
        exp_mu, m, H = build_comb_family(b)
        ok, _ = verify_apery_closure(m, H)
        mu, e, t = compute_e_t_exact(m, H)
        dm, cstar, _, sec_c, _, gap = compute_exact_drop_and_gap(m, H)
        exp_e = b + 3
        exp_t = 3 * b + 2
        exp_exc = 2 * b - 1
        if b == 1:
            exp_dm, exp_cstar, exp_gap = 3, 3 * m, 1
        elif b == 2:
            exp_dm, exp_cstar, exp_gap = 5, 3 * m, 0
        else:
            exp_dm = b + 3
            exp_cstar = 3 * m + mu
            exp_gap = min(b - 2, 5)
        if not (
            ok
            and mu == exp_mu
            and m == 6 * b + 7
            and e == exp_e
            and t == exp_t
            and (t - e) == exp_exc
            and dm == exp_dm
            and cstar == exp_cstar
            and gap == exp_gap
        ):
            print(f"FAIL [CHECK 2] G_{b}: ok={ok} mu={mu} m={m} e={e} t={t} dm={dm} C*={cstar} gap={gap}")
            defects += 1
        elif b <= 6:
            sl_ratio = Fraction(t - e, dm - 2)
            print(f"  G_{b} (d={dm}): mu={mu} m={m} e={e} t={t} t-e={t-e} (ratio (t-e)/(d-2)={sl_ratio}), C*={cstar}, gap={gap}")
    if defects == 0:
        print(f"[CHECK 2] Comb-generator family G_b (b=1..{b_max}, exact phase transition & super-linear d>=6): PASS")

    # CHECK 3: Exact Fraction verification of super-linear inequality (2d-7) - (d-2) = d - 5 > 0 for d = 6..120
    d_max = 200 if full_mode else 120
    for d in range(6, d_max + 1):
        margin = Fraction(2 * d - 7, 1) - Fraction(d - 2, 1)
        if margin != Fraction(d - 5, 1) or margin <= 0:
            defects += 1
    if defects == 0:
        print(f"[CHECK 3] Exact Fraction super-linear margin 2d-7 > d-2 for d=6..{d_max}: PASS")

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
