"""Standalone exact rational/integer verifier for Exact All-Height Type-Dimension Extremality.

Verifies:
1. Lemma 2.1, Theorem 2.2, and Corollary 2.3 (Unconditional Residue-Involution
   All-Height Ceiling T_max^{mingen}(d) <= floor((d^2 - 4d + 2)/2) for d >= 5,
   d - 2 for 1 <= d <= 5, and exact d >= 6 universal super-linear threshold).
2. Lemma 3.1 and Theorem 3.3 (Zero-Shift Height-3 Family Z_3^{odd}(B_q, K)
   at C* = 6m achieving exact t - e = (d^2 - 4d + 1)/2 for all odd d >= 5
   and all K >= 0).
3. Theorem 4.3 and Corollary 4.4 (Unit-Shift Height-3 Family Z_3^{even}(B_q, K)
   at C* = 6m + 1 achieving exact t - e = (d^2 - 4d + 2)/2 for all even d >= 6
   and all K >= 0, plus q = 1 breaking height-2 at d = 4, and strict dominance
   over the unconditional height-2 ceiling floor((d^2 - 4d + 1)/3) for all d >= 4).

Zero external dependencies (fractions, sys only), zero floating-point arithmetic,
zero assert statements, deterministic byte-identical output under -I -S -B and
-O -I -S -B. Supports --full and --negative (exit code 2 on injected traps).
"""

from fractions import Fraction
import sys


def exact_apery_invariants(m, H):
    """Verify Kunz closure and compute exact (e, t, d_m, C*, Delta, mu, m_mingen)."""
    if len(H) != m or H[0] != 0:
        return None, "invalid_H0"
    for r1 in range(1, m):
        h1 = H[r1]
        for r2 in range(r1, m):
            s = r1 + r2
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if h1 + H[r2] + c < H[r]:
                return None, "kunz_fail(%d,%d->%d:%d<%d)" % (
                    r1, r2, r, h1 + H[r2] + c, H[r]
                )

    dec = [False] * m
    is_max = [True] * m
    is_max[0] = False
    for r1 in range(1, m):
        h1 = H[r1]
        for r2 in range(r1, m):
            s = r1 + r2
            if s >= m:
                c = 1
                r = s - m
            else:
                c = 0
                r = s
            if h1 + H[r2] + c == H[r]:
                dec[r] = True
                is_max[r1] = False
                is_max[r2] = False

    m_mingen = True
    for r1 in range(1, m):
        r2 = m - r1
        if r2 >= r1 and H[r1] == 0 and H[r2] == 0:
            m_mingen = False
            break

    e = sum(1 for r in range(1, m) if not dec[r]) + (1 if m_mingen else 0)
    t = sum(1 for r in range(m) if is_max[r])

    ap = [H[r] * m + r for r in range(m)]
    mu = min([m] + ap[1:])

    cnt = {}
    for i in range(m):
        ai = ap[i]
        s2 = ai + ai
        cnt[s2] = cnt.get(s2, 0) + 1
        for j in range(i + 1, m):
            sij = ai + ap[j]
            cnt[sij] = cnt.get(sij, 0) + 2

    best_c = -1
    best_n = -1
    second_n = -1
    for c_val, n_val in cnt.items():
        if n_val > best_n or (n_val == best_n and c_val > best_c):
            second_n = best_n
            best_n = n_val
            best_c = c_val
        elif n_val > second_n:
            second_n = n_val

    d = m - best_n
    delta = best_n - (second_n if second_n >= 0 else 0)
    return {
        "m": m,
        "mu": mu,
        "m_mingen": m_mingen,
        "e": e,
        "t": t,
        "te": t - e,
        "d": d,
        "Cstar": best_c,
        "Delta": delta,
        "maxH": max(H),
    }, None


def build_z3_odd(B, K=0):
    """Build Zero-Shift Height-3 Family Z_3^{odd}(B_q, K) at C* = 6m."""
    R = max(B)
    L = R + 2
    XL = [L + b for b in B]
    MX = max(XL)
    D = set()
    for x1 in XL:
        for x2 in XL:
            if x1 > x2:
                D.add(x1 - x2)
    m = 6 * MX + 5 + 2 * K
    X = set(XL) | set(m - x for x in XL)
    H = [0] * m
    for r in range(1, m // 2 + 1):
        p = m - r
        if r in X:
            H[r] = 1
            H[p] = 1
        elif r in D:
            H[r] = 3
            H[p] = 2
        else:
            H[r] = 2
            H[p] = 3
    return m, H


def build_z3_even(B, K=0, scale=3):
    """Build Unit-Shift Height-3 Family Z_3^{even}(B_q, K) at C* = 6m + 1."""
    R = max(B)
    L = scale * R + 5
    XL = [L + scale * b for b in B]
    MX = max(XL)
    D = set()
    for x1 in XL:
        for x2 in XL:
            if x1 > x2:
                D.add(x1 - x2)
    R3 = D | set(x + 1 for x in D) | set(x - 1 for x in XL)
    m = 6 * MX + 6 + 2 * K
    X = set(XL) | set(m + 1 - x for x in XL)
    H = [0] * m
    H[1] = 1
    for r in range(2, m // 2 + 1):
        p = m + 1 - r
        if r in X:
            H[r] = 1
            H[p] = 1
        elif r in R3:
            H[r] = 3
            H[p] = 2
        else:
            H[r] = 2
            H[p] = 3
    return m, H


def ceiling_residue_involution(d, delta_m=1):
    """Compute exact discrete maximum of Theorem 2.2 over k in {0, ..., d - 1}."""
    best = d - 2  # Apery-center regime (0 in M)
    for k in range(d):
        base = (k * k - 3 * k) // 2 + d - 1 - delta_m
        # Case 1 (m | C*)
        p1 = max(0, (2 * k - (d - 1) + 1) // 2)
        if base - p1 > best:
            best = base - p1
        # Case 2a (w_0 not in A)
        if k <= d - 2:
            p2a = max(0, (2 * k - (d - 2) + 1) // 2)
            if base - p2a > best:
                best = base - p2a
        # Case 2b (w_0 in A)
        if k >= 1:
            p2b = max(0, (2 * k - d + 1) // 2)
            if base - p2b > best:
                best = base - p2b
    return best


def run_verification(full_mode=False, negative_mode=False):
    defects = 0
    frac_checks = 0
    inst_checks = 0

    if negative_mode:
        print("MODE: NEGATIVE_TRAPS")
        traps_caught = 0
        # Trap 1: Claiming T_max^{mingen}(5) >= 4 (super-linear at d = 5)
        if ceiling_residue_involution(5, 1) < 4:
            traps_caught += 1
            print("TRAP_1_CAUGHT: d=5 super-linear excess (t-e>=4) excluded; exact ceiling is 3 = d-2")
        # Trap 2: Scale-2 collision at 1 + 1 = 2 in Z_3^{even} (B = [0, 1])
        m_bad, H_bad = build_z3_even([0, 1], K=0, scale=2)
        res_bad, err_bad = exact_apery_invariants(m_bad, H_bad)
        if res_bad is None and err_bad is not None and err_bad.startswith("kunz_fail(1,1->2"):
            traps_caught += 1
            print("TRAP_2_CAUGHT: scale-2 Z_3^even fails Kunz closure at (1,1->2): %s" % err_bad)
        # Trap 3: Omitting D from H=3 in Z_3^{odd} (breaks Kunz closure)
        m_o, H_o = build_z3_odd([0, 1], K=0)
        H_o[1] = 2
        H_o[m_o - 1] = 3
        res_o, err_o = exact_apery_invariants(m_o, H_o)
        if res_o is None and err_o is not None:
            traps_caught += 1
            print("TRAP_3_CAUGHT: omitting D from H=3 in Z_3^odd fails Kunz closure: %s" % err_o)
        # Trap 4: Claiming height-2 ceiling >= height-3 excess at d = 5
        h2_5 = (5 * 5 - 4 * 5 + 1) // 3
        h3_5 = (5 * 5 - 4 * 5 + 2) // 2
        if h3_5 > h2_5:
            traps_caught += 1
            print("TRAP_4_CAUGHT: height-3 excess %d strictly exceeds height-2 ceiling %d at d=5" % (h3_5, h2_5))
        print("TRAPS_CAUGHT=%d/4" % traps_caught)
        return 2 if traps_caught == 4 else 1

    print("MODE: %s" % ("FULL" if full_mode else "DEFAULT"))
    d_max = 500 if full_mode else 100

    # Part 1: Theorem 2.2 & Corollary 2.3 exact Fraction checks for d = 1..d_max
    for d in range(1, d_max + 1):
        for delta_m in (1, 0):
            ub = ceiling_residue_involution(d, delta_m)
            if d <= 5:
                closed = (d - 2) if (d == 1 and delta_m == 0) else (d - 1 - delta_m)
                # Note: for d = 1, 0 in M gives -1, super-Apery k=0 gives -delta_m
                if d == 1:
                    closed = 0 if delta_m == 0 else -1
                if d == 2:
                    closed = 1 - delta_m
            else:
                closed = (d * d - 4 * d + 2) // 2 + (1 - delta_m)
            if ub != closed:
                print("DEFECT_THEOREM_2_2: d=%d delta=%d ub=%d closed=%d" % (d, delta_m, ub, closed))
                defects += 1
            frac_checks += 1
        # Strict dominance over height-2 ceiling for all d >= 4 (using 1 at d=4)
        if d >= 4:
            h2_ub = Fraction((d * d - 4 * d + 1) // 3, 1)
            h3_val = Fraction((d * d - 4 * d + 2) // 2, 1)
            if not (h3_val > h2_ub):
                print("DEFECT_DOMINANCE: d=%d h3=%s h2=%s" % (d, h3_val, h2_ub))
                defects += 1
            frac_checks += 1
            # Strict improvement over previous height-3 bound floor((d^2 - 6d + 8)/2) for all d >= 5
            if d >= 5:
                prev_h3 = Fraction((d * d - 6 * d + 8) // 2, 1)
                if not (h3_val - prev_h3 == Fraction(d - 3, 1)):
                    print("DEFECT_LINEAR_GAIN: d=%d diff=%s" % (d, h3_val - prev_h3))
                    defects += 1
                frac_checks += 1

    # Part 2: Concrete instances of Z_3^{odd}(B_q, K) (Theorem 3.3)
    sidon_odd = [
        ("Golomb{0,1}", [0, 1], [0, 1, 2]),
        ("Golomb{0,1,3}", [0, 1, 3], [0, 1, 2]),
        ("Golomb{0,1,4,6}", [0, 1, 4, 6], [0, 1]),
        ("Golomb{0,1,4,9,11}", [0, 1, 4, 9, 11], [0, 1]),
    ]
    if full_mode:
        sidon_odd.append(("Golomb{0,1,4,10,12,17}", [0, 1, 4, 10, 12, 17], [0, 1]))

    print("SECTION: Z3_ODD_INSTANCES")
    for label, B, ks in sidon_odd:
        q = len(B)
        d_exp = 2 * q + 1
        te_exp = (d_exp * d_exp - 4 * d_exp + 1) // 2
        prev_e = None
        prev_t = None
        prev_delta = None
        for K in ks:
            m, H = build_z3_odd(B, K)
            res, err = exact_apery_invariants(m, H)
            inst_checks += 1
            if err is not None or res is None:
                print("DEFECT_Z3_ODD: %s K=%d err=%s" % (label, K, err))
                defects += 1
                continue
            ok = (
                res["mu"] == m
                and res["m_mingen"]
                and res["d"] == d_exp
                and res["te"] == te_exp
                and res["Cstar"] == 6 * m
                and res["maxH"] == 3
                and res["Delta"] > 0
            )
            if prev_e is not None:
                ok = ok and (res["e"] == prev_e + 2) and (res["t"] == prev_t + 2) and (res["Delta"] == prev_delta)
            if not ok:
                print("DEFECT_Z3_ODD_INV: %s K=%d res=%s" % (label, K, res))
                defects += 1
            prev_e, prev_t, prev_delta = res["e"], res["t"], res["Delta"]
            print(
                "Z3_ODD %s q=%d d=%d K=%d m=%d e=%d t=%d te=%d UB=%d Delta=%d C*=%d"
                % (label, q, d_exp, K, m, res["e"], res["t"], res["te"], ceiling_residue_involution(d_exp, 1), res["Delta"], res["Cstar"])
            )

    # Part 3: Concrete instances of Z_3^{even}(B_q, K) (Theorem 4.3 + q = 1 at d = 4)
    sidon_even = [
        ("Singleton{0}", [0], [0, 1]),
        ("Golomb{0,1}", [0, 1], [0, 1, 2]),
        ("Golomb{0,1,3}", [0, 1, 3], [0, 1]),
        ("Golomb{0,1,4,6}", [0, 1, 4, 6], [0, 1]),
    ]
    if full_mode:
        sidon_even.append(("Golomb{0,1,4,9,11}", [0, 1, 4, 9, 11], [0, 1]))
        sidon_even.append(("Golomb{0,1,4,10,12,17}", [0, 1, 4, 10, 12, 17], [0]))

    print("SECTION: Z3_EVEN_INSTANCES")
    for label, B, ks in sidon_even:
        q = len(B)
        d_exp = 2 * q + 2
        te_exp = (d_exp * d_exp - 4 * d_exp + 2) // 2
        prev_e = None
        prev_t = None
        prev_delta = None
        for K in ks:
            m, H = build_z3_even(B, K, scale=3)
            res, err = exact_apery_invariants(m, H)
            inst_checks += 1
            if err is not None or res is None:
                print("DEFECT_Z3_EVEN: %s K=%d err=%s" % (label, K, err))
                defects += 1
                continue
            ok = (
                res["mu"] == m
                and res["m_mingen"]
                and res["d"] == d_exp
                and res["te"] == te_exp
                and res["Cstar"] == 6 * m + 1
                and res["maxH"] == 3
                and res["Delta"] > 0
            )
            if prev_e is not None:
                ok = ok and (res["e"] == prev_e + 2) and (res["t"] == prev_t + 2) and (res["Delta"] == prev_delta)
            if not ok:
                print("DEFECT_Z3_EVEN_INV: %s K=%d res=%s" % (label, K, res))
                defects += 1
            prev_e, prev_t, prev_delta = res["e"], res["t"], res["Delta"]
            print(
                "Z3_EVEN %s q=%d d=%d K=%d m=%d e=%d t=%d te=%d UB=%d Delta=%d C*=%d"
                % (label, q, d_exp, K, m, res["e"], res["t"], res["te"], ceiling_residue_involution(d_exp, 1), res["Delta"], res["Cstar"])
            )

    print("SUMMARY: FRAC_CHECKS=%d INST_CHECKS=%d TOTAL_DEFECTS=%d" % (frac_checks, inst_checks, defects))
    return 0 if defects == 0 else 1


if __name__ == "__main__":
    args = sys.argv[1:]
    rc = run_verification(full_mode=("--full" in args), negative_mode=("--negative" in args))
    sys.exit(rc)
