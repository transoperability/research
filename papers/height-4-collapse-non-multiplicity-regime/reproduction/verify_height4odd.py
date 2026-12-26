#!/usr/bin/env python3
"""Standalone exact integer and Fraction verifier for:
Height-4 Collapse of the Non-Multiplicity Regime Across All Symmetry Drops
(height4odd 1.0.0).

Verifies:
  1. Theorem 2.1 (Midpoint-Buffered Height-4 Odd Family N_4^{odd}(B_q, K),
     odd d = 2q + 3 >= 5, q >= 1): exact Kunz closure, mu(S) = m - 1 < m in
     MinGen(S), max H = 4, symmetry drop d = 2q + 3, unique center C* = 6m - 1,
     runner-up gap Delta = 4q + 10, and exact excess t(S) - e(S) = (d^2 - 4d + 1)/2
     (zero non-multiplicity penalty).
  2. Lemma 2.2 (Kunz Closure and Triple-Sum Buffer Sufficiency): verifies that
     M_2 = 2*max(X_L) + 2 prevents r_0 + X_L + X_L from entering the H = 3 zone.
  3. Proposition 2.3 (Midpoint-Coupled Infinite Lifting): K -> K + 1 shifts
     (m, mu, e, t) -> (m + 2, mu + 2, e + 1, t + 1) while preserving d, t - e,
     max H = 4, and Delta = 4q + 10.
  4. Theorem 3.1 (Unified Height-4 Collapse Across All d >= 1): verifies exact
     zero-gap height <= 4 non-multiplicity witnesses across all d in {5..13}
     (combining N_4^{odd} for odd d >= 5 and N_4^{even} for even d >= 6 under
     the single center C* = 6m - 1).

Zero external dependencies (fractions, sys only), zero floating-point arithmetic,
zero assert statements, deterministic byte-identical output under -I -S -B and
-O -I -S -B. Supports --full and --negative (exit code 2 on injected traps).
"""

from fractions import Fraction
import sys


SIDON_SETS = {
    1: [0],
    2: [0, 1],
    3: [0, 1, 3],
    4: [0, 1, 4, 6],
    5: [0, 1, 4, 9, 11],
}


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def is_sidon(B):
    """Verify all unordered pairwise sums b_i + b_j (i <= j) are distinct."""
    sums = set()
    for i in range(len(B)):
        for j in range(i, len(B)):
            s = B[i] + B[j]
            if s in sums:
                return False
            sums.add(s)
    return True


def build_height4_odd(B, K=0, m2_scale=2):
    """Construct N_4^{odd}(B_q, K) for odd d = 2q + 3 >= 5 (q = len(B) >= 1)."""
    q = len(B)
    check(q >= 1 and B[0] == 0 and is_sidon(B), "Invalid Sidon set B")
    Bs = [4 * b for b in B]
    R = max(Bs)
    W = R + 6
    L = W + 4
    X_L = [L + b for b in Bs]
    M1 = L - 2
    M2 = m2_scale * max(X_L) + 2
    m = 10 * max(X_L) + 17 + 2 * K
    check(m % 2 == 1, "m must be odd for N_4^{odd}")
    r0 = (m - 1) // 2
    X_R = [m - 1 - x for x in X_L]

    H = [0] * m
    for r in range(1, m - 1):
        if r < W:
            H[r] = 3
        elif r < r0 - M2:
            H[r] = 2
        elif r <= r0 - M1:
            H[r] = 3
        elif r < r0:
            H[r] = 2
        elif r == r0:
            H[r] = 1
        elif r < r0 + M1:
            H[r] = 3
        elif r <= r0 + M2:
            H[r] = 2
        elif r <= m - 1 - W:
            H[r] = 3
        else:
            H[r] = 2

    # Self-buffering H[m - 1] = 0 and height-4 boundary buffer
    H[m - 1] = 0
    H[m - 2] = 1
    H[1] = 4

    # Paired Sidon drops X_L, X_R at H = 1 + x - 1 partner adjustments
    for x in X_L:
        H[x] = 1
    for x in X_R:
        H[x] = 1
        H[x - 1] = 2
        H[m - 1 - (x - 1)] = 3

    meta = {
        "q": q,
        "K": K,
        "d_expected": 2 * q + 3,
        "R": R,
        "W": W,
        "L": L,
        "M1": M1,
        "M2": M2,
        "r0": r0,
        "X_L": X_L,
        "X_R": X_R,
        "C_star": 6 * m - 1,
        "delta_expected": 4 * q + 10,
    }
    return m, H, meta


def build_height4_even(B, K=0):
    """Construct N_4^{even}(B_q, K) for even d = 2q + 2 >= 6 (q = len(B) >= 2)."""
    q = len(B)
    check(q >= 2 and B[0] == 0 and is_sidon(B), "Invalid Sidon set B")
    Bs = [4 * b for b in B]
    R = max(Bs)
    W = R + 6
    L = W + 4
    X_L = [L + b for b in Bs]
    m = 6 * max(X_L) + 16 + 2 * K
    check(m % 2 == 0, "m must be even for N_4^{even}")
    X_R = [m - 1 - x for x in X_L]

    H = [0] * m
    for r in range(1, m - 1):
        if r < W:
            H[r] = 3
        elif 2 * r <= m - 1:
            H[r] = 2
        elif r <= m - 1 - W:
            H[r] = 3
        else:
            H[r] = 2

    H[m - 1] = 0
    H[m - 2] = 1
    H[1] = 4
    for x in X_L:
        H[x] = 1
    for x in X_R:
        H[x] = 1
        H[x - 1] = 2
        H[m - 1 - (x - 1)] = 3

    meta = {
        "q": q,
        "K": K,
        "d_expected": 2 * q + 2,
        "C_star": 6 * m - 1,
        "delta_expected": 4 * q + 6,
    }
    return m, H, meta


def exact_apery_invariants(m, H):
    """Verify Kunz closure and compute exact (e, t, d, C*, Delta, mu, m_mingen, maxH)."""
    if len(H) != m or H[0] != 0:
        return None, "invalid_H0"
    for r in range(1, m):
        if H[r] < 0:
            return None, "negative_H(%d)" % r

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
    sharp_bound = (d * d - 4 * d + 2) // 2 if d >= 5 else d - 2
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
        "sharp_bound": sharp_bound,
        "gap": sharp_bound - (t - e),
    }, None


def run_standard(full=False):
    q_odd = [1, 2, 3, 4, 5] if full else [1, 2, 3, 4]
    K_vals = [0, 1, 2, 3] if full else [0, 1, 2]

    print("=== VERIFICATION: Height-4 Collapse (height4odd 1.0.0) ===")
    print("Mode: %s | q_odd in %s, K in %s" % (
        "FULL" if full else "STANDARD", q_odd, K_vals
    ))

    print("\n--- Theorem 2.1 & Proposition 2.3: Odd Height-4 Family N_4^{odd}(B_q, K) ---")
    for q in q_odd:
        B = SIDON_SETS[q]
        check(is_sidon(B), "B must be Sidon")
        prev = None
        for K in K_vals:
            m, H, meta = build_height4_odd(B, K)
            res, err = exact_apery_invariants(m, H)
            check(err is None, "Kunz error: %s" % err)
            d = meta["d_expected"]
            expected_te = Fraction(d * d - 4 * d + 1, 2)
            check(expected_te.denominator == 1, "Non-integer expected t-e")
            check(res["mu"] == m - 1, "Expected mu=%d, got %d" % (m - 1, res["mu"]))
            check(res["m_mingen"], "m must be a minimal generator")
            check(res["d"] == d, "Expected d=%d, got %d" % (d, res["d"]))
            check(res["maxH"] == 4, "Expected maxH=4, got %d" % res["maxH"])
            check(res["te"] == int(expected_te), "Expected t-e=%d, got %d" % (int(expected_te), res["te"]))
            check(res["gap"] == 0, "Expected gap=0, got %d" % res["gap"])
            check(res["Cstar"] == meta["C_star"], "Expected C*=%d, got %d" % (meta["C_star"], res["Cstar"]))
            check(res["Delta"] == meta["delta_expected"], "Expected Delta=%d, got %d" % (meta["delta_expected"], res["Delta"]))

            # Proposition 2.3: midpoint-coupled lifting (m, e, t) -> (m+2, e+1, t+1)
            if prev is not None:
                check(res["m"] == prev["m"] + 2, "Lifting m failed")
                check(res["e"] == prev["e"] + 1, "Lifting e failed")
                check(res["t"] == prev["t"] + 1, "Lifting t failed")
                check(res["d"] == prev["d"], "Lifting d failed")
                check(res["te"] == prev["te"], "Lifting t-e failed")
                check(res["Delta"] == prev["Delta"], "Lifting Delta failed")
            prev = res

            if K == 0:
                print(
                    "  [PASS] Odd  q=%d, d=%2d, K=0: m=%3d, mu=%3d, e=%3d, t=%3d, "
                    "t-e=%2d, gap=%d, C*=%4d, Delta=%2d, maxH=%d"
                    % (q, d, res["m"], res["mu"], res["e"], res["t"],
                       res["te"], res["gap"], res["Cstar"], res["Delta"], res["maxH"])
                )

    print("\n--- Theorem 3.1: Unified Height-4 Center C* = 6m - 1 Parity Check (Even d >= 6) ---")
    q_even = [2, 3, 4, 5] if full else [2, 3, 4]
    for q in q_even:
        m, H, meta = build_height4_even(SIDON_SETS[q], K=0)
        res, err = exact_apery_invariants(m, H)
        check(err is None and res["gap"] == 0 and res["maxH"] == 4, "Even family check failed")
        check(res["Cstar"] == 6 * m - 1, "Center mismatch")
        print(
            "  [PASS] Even q=%d, d=%2d, K=0: m=%3d, mu=%3d, e=%3d, t=%3d, "
            "t-e=%2d, gap=%d, C*=%4d, Delta=%2d, maxH=%d"
            % (q, res["d"], res["m"], res["mu"], res["e"], res["t"],
               res["te"], res["gap"], res["Cstar"], res["Delta"], res["maxH"])
        )

    print("\nALL CHECKS PASSED (0 errors, exact rational/integer arithmetic).")
    return 0


def run_negative():
    """4 falsification traps verifying necessity of each structural condition."""
    print("=== NEGATIVE-CONTROL TRAPS: Height-4 Collapse (height4odd 1.0.0) ===")
    traps = 0

    # Trap 1: Shrink buffer M2 from 2*max(X_L)+2 to max(X_L)+2 -> triple-sum gap > 0
    m1, H1, _ = build_height4_odd(SIDON_SETS[2], K=0, m2_scale=1)
    res1, err1 = exact_apery_invariants(m1, H1)
    check(err1 is None and res1["gap"] == 5, "Trap 1 expected gap=5")
    print("  [TRAP 1 TRIGGERED] Shrinking M2 to max(X_L)+2 on q=2 -> gap=%d (triple-sum collision)" % res1["gap"])
    traps += 1

    # Trap 2: Remove midpoint drop H[r0] = 1 -> 2 on N_4^{odd}(B_2, 0)
    m2, H2, meta2 = build_height4_odd(SIDON_SETS[2], K=0)
    H2[meta2["r0"]] = 2
    res2, err2 = exact_apery_invariants(m2, H2)
    check(err2 is not None or res2["gap"] > 0 or res2["d"] != 7, "Trap 2 failed to trigger")
    print("  [TRAP 2 TRIGGERED] Removing H[r0]=1 -> d=%d, t-e=%d, gap=%d" % (
        res2["d"], res2["te"], res2["gap"]
    ))
    traps += 1

    # Trap 3: Remove boundary height-4 buffer H[1] = 4 -> 3 on N_4^{odd}(B_1, 0)
    m3, H3, _ = build_height4_odd(SIDON_SETS[1], K=0)
    H3[1] = 3
    res3, err3 = exact_apery_invariants(m3, H3)
    check(err3 is not None or res3["gap"] > 0 or res3["d"] != 5, "Trap 3 failed to trigger")
    print("  [TRAP 3 TRIGGERED] Setting H[1]=3 (height 3) -> d=%d, t-e=%d, gap=%d" % (
        res3["d"], res3["te"], res3["gap"]
    ))
    traps += 1

    # Trap 4: Non-Sidon set {0, 1, 2} in place of B_3 = {0, 1, 3}
    B_bad = [0, 1, 2]
    Bs = [4 * b for b in B_bad]
    R = max(Bs); W = R + 6; L = W + 4
    X_L = [L + b for b in Bs]
    M1 = L - 2; M2 = 2 * max(X_L) + 2
    m4 = 10 * max(X_L) + 17
    r0 = (m4 - 1) // 2
    X_R = [m4 - 1 - x for x in X_L]
    H4 = [0] * m4
    for r in range(1, m4 - 1):
        if r < W: H4[r] = 3
        elif r < r0 - M2: H4[r] = 2
        elif r <= r0 - M1: H4[r] = 3
        elif r < r0: H4[r] = 2
        elif r == r0: H4[r] = 1
        elif r < r0 + M1: H4[r] = 3
        elif r <= r0 + M2: H4[r] = 2
        elif r <= m4 - 1 - W: H4[r] = 3
        else: H4[r] = 2
    H4[m4 - 1] = 0; H4[m4 - 2] = 1; H4[1] = 4
    for x in X_L: H4[x] = 1
    for x in X_R:
        H4[x] = 1; H4[x - 1] = 2; H4[m4 - 1 - (x - 1)] = 3
    res4, err4 = exact_apery_invariants(m4, H4)
    check(err4 is None and res4["gap"] > 0, "Trap 4 must suffer positive gap")
    print("  [TRAP 4 TRIGGERED] Non-Sidon {0,1,2} -> d=%d, t-e=%d < %d (gap=%d)" % (
        res4["d"], res4["te"], res4["sharp_bound"], res4["gap"]
    ))
    traps += 1

    check(traps == 4, "Not all traps triggered")
    print("\nALL %d/4 NEGATIVE TRAPS TRIGGERED AS EXPECTED (exiting with code 2)." % traps)
    return 2


def main():
    full = "--full" in sys.argv[1:]
    neg = "--negative" in sys.argv[1:]
    if neg:
        sys.exit(run_negative())
    sys.exit(run_standard(full=full))


if __name__ == "__main__":
    main()
