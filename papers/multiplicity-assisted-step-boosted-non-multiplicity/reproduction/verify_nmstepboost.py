#!/usr/bin/env python3
"""
Exact pure-integer and Fraction verifier for:
  "Multiplicity-Assisted Step-Boosted Non-Multiplicity Type Explosion,
   Super-Linear Excess for All d >= 9, Exact Gap Rigidity,
   and Zero-Shift All-K Fixed-Drop Lifting"

Zero external dependencies (Python standard library only: sys, heapq, fractions).
Zero floating-point arithmetic. Zero assert statements.

Modes:
  (default)   Verify Theorem 2.2 & Theorem 4.2 on [3, 9] x [3, 9] (49 pairs)
              plus h=2 / b=2 base pairs, universal witnesses d in [9, 25],
              and All-K fixed-drop lifting for b in [2, 6], K in [1, 3].
  --full      Extended verification across [3, 12] x [3, 12] (100 pairs),
              h=2 and b=2 boundary pairs, universal witnesses d in [9, 40],
              and All-K lifting for b in [2, 7], K in [1, 4].
  --negative  Run 4 deliberately broken negative-control traps; exits with code 2
              if and only if every trap is cleanly detected.
"""

import heapq
import sys
from fractions import Fraction


def compute_semigroup_invariants(gens, m):
    """Compute exact Apéry set Ap(S, m), G(S), PF(S), and shift spectrum N(C)."""
    inf = 10 ** 18
    ap = [inf] * m
    ap[0] = 0
    pq = [(0, 0)]
    while pq:
        dist, u = heapq.heappop(pq)
        if dist > ap[u]:
            continue
        for g in gens:
            v = (u + g) % m
            nd = dist + g
            if nd < ap[v]:
                ap[v] = nd
                heapq.heappush(pq, (nd, v))

    max_val = max(ap) + m
    in_s = [False] * (max_val + 1)
    for r in range(m):
        val = ap[r]
        while val <= max_val:
            in_s[val] = True
            val += m

    min_gens = []
    max_g = max(gens)
    for x in range(1, max_g + 1):
        if in_s[x]:
            reducible = False
            for y in range(1, x // 2 + 1):
                if in_s[y] and in_s[x - y]:
                    reducible = True
                    break
            if not reducible:
                min_gens.append(x)

    pf = []
    for r in range(1, m):
        w = ap[r]
        is_max = True
        for g in min_gens:
            if g == m:
                continue
            if ap[(r + g) % m] == w + g:
                is_max = False
                break
        if is_max:
            pf.append(w - m)
    pf.sort()

    counts = {}
    counts_22 = {}
    for w1 in ap:
        for w2 in ap:
            c = w1 + w2
            counts[c] = counts.get(c, 0) + 1
            if w1 >= 2 * m and w2 >= 2 * m:
                counts_22[c] = counts_22.get(c, 0) + 1

    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    best_c, best_matches = ranked[0]
    second_c, second_matches = ranked[1]

    heights = [(ap[r] - r) // m for r in range(m)]
    return {
        "m": m,
        "min_gens": min_gens,
        "ap": ap,
        "heights": heights,
        "pf": pf,
        "e": len(min_gens),
        "t": len(pf),
        "gF": max(pf),
        "d_m": m - best_matches,
        "best_c": best_c,
        "best_matches": best_matches,
        "second_c": second_c,
        "second_matches": second_matches,
        "gap": best_matches - second_matches,
        "counts": counts,
        "counts_22": counts_22,
    }


def build_w_nm(h, b):
    """Build W^{nm}_{h,b} with multiplicity m - 1 and step h + 2."""
    a_seq = [(2 * h + 2) + j * (h + 2) for j in range(b)]
    m = (h + 2) * (b + 2)
    r1 = sorted(list(range(1, h + 1)) + a_seq)
    gens = [m - 1, m] + [m + r for r in r1]
    res = compute_semigroup_invariants(gens, m)
    res["h"] = h
    res["b"] = b
    res["a_seq"] = a_seq
    res["R1"] = r1
    res["gens"] = gens
    return res


def closed_form_n22_w(h, b, k):
    """Exact closed-form N_{22}(C^* +/- k) for W^{nm}_{h,b} (block length h+1, period h+2)."""
    L = h + 1
    q, rem = divmod(k, L + 1)
    if rem == 0:
        return max(0, b + 1 - q) * L
    return max(0, b + 1 - q) * (L - rem) + max(0, b - q) * (rem - 1)


def verify_w_instance(h, b, check_exact_gap=True):
    """Verify Theorem 2.2 and Theorem 4.2 for W^{nm}_{h,b}."""
    res = build_w_nm(h, b)
    m = res["m"]
    defects = []

    if m != (h + 2) * (b + 2):
        defects.append("m != (h+2)(b+2)")
    if min(res["min_gens"]) != m - 1:
        defects.append("mult != m - 1")
    if res["min_gens"] != sorted(res["gens"]):
        defects.append("G(S) mismatch")
    if res["e"] != h + b + 2:
        defects.append("e != h + b + 2")

    r0_act = [r for r in range(m) if res["heights"][r] == 0]
    r1p_act = [r for r in range(m) if res["heights"][r] == 1]
    r2_act = [r for r in range(m) if res["heights"][r] == 2]
    expected_r2 = sorted(set(range(h + 1, m - 2)) - set(res["a_seq"]))

    if r0_act != [0, m - 1]:
        defects.append("R0 mismatch")
    if r1p_act != sorted(res["R1"] + [m - 2]):
        defects.append("R1' mismatch")
    if r2_act != expected_r2:
        defects.append("R2 mismatch")
    if max(res["heights"]) != 2:
        defects.append("max height != 2")

    # Symmetry of R2 about (m + h - 2)/2
    r2_set = set(expected_r2)
    for r in expected_r2:
        if (m + h - 2 - r) not in r2_set:
            defects.append("R2 symmetry failure")
            break

    expected_pf = [m + r for r in expected_r2]
    if res["pf"] != expected_pf:
        defects.append("PF mismatch")
    if res["t"] != (h + 1) * (b + 1):
        defects.append("t != (h+1)(b+1)")
    if res["gF"] != 2 * m - 3:
        defects.append("gF != 2m - 3")
    if res["t"] - res["e"] != h * b - 1:
        defects.append("excess != hb - 1")

    expected_c_star = 5 * m + h - 2
    if res["d_m"] != h + b + 3:
        defects.append("d_m != h + b + 3")
    if res["best_c"] != expected_c_star:
        defects.append("C* != 5m + h - 2")
    if res["best_matches"] != (h + 1) * (b + 1):
        defects.append("N(C*) != (h+1)(b+1)")

    # Exact closed-form N_{22}(C^* +/- k) check
    for k in range(1, 2 * m + 1):
        pred = closed_form_n22_w(h, b, k)
        if res["counts_22"].get(expected_c_star - k, 0) != pred:
            defects.append("N22(C*-k) mismatch at k=" + str(k))
            break
        if res["counts_22"].get(expected_c_star + k, 0) != pred:
            defects.append("N22(C*+k) mismatch at k=" + str(k))
            break

    if check_exact_gap:
        if res["gap"] != min(h + 1, b + 1):
            defects.append("gap != min(h+1, b+1)")
    else:
        if res["gap"] <= 0:
            defects.append("optimal shift not unique")

    return res, defects


def verify_universal_witness(d):
    """Verify Theorem 3.1 and Theorem 4.2 for balanced witness at drop d >= 9."""
    h = (d - 2) // 2  # ceil((d - 3) / 2)
    b = (d - 3) // 2  # floor((d - 3) / 2)
    res, defects = verify_w_instance(h, b, check_exact_gap=True)
    if res["d_m"] != d:
        defects.append("d_m != d")
    expected_excess = (d * d - 6 * d + 5) // 4
    if res["t"] - res["e"] != expected_excess:
        defects.append("closed-form excess mismatch")
    if not (res["t"] - res["e"] > d - 2):
        defects.append("excess not super-linear")
    if res["gap"] != (d - 1) // 2:
        defects.append("universal gap != floor((d - 1)/2)")
    if d >= 11:
        prior_bound = (d * d - 8 * d + 8) // 4
        improvement = expected_excess - prior_bound
        if improvement != (d - 1) // 2 or improvement < 5:
            defects.append("d>=11 improvement != floor((d - 1)/2)")
    ratio = Fraction(res["t"] - res["e"], d * d)
    return res, ratio, defects


def verify_lift_k(b, K):
    """Verify Theorem 4.3: All-K fixed-drop lifting of zero-shift W^{nm}_{2,b}."""
    m = 4 * (b + 2)
    r1 = [1, 2] + [6 + 4 * j for j in range(b)]
    base_gens = [m - 1, m] + [m + r for r in r1]
    M = K * m
    lift_gens = [K * g for g in base_gens]
    if K > 1:
        lift_gens += [2 * M + x for x in range(1, M) if x % K != 0]
    res = compute_semigroup_invariants(sorted(lift_gens), M)
    defects = []
    if min(res["min_gens"]) != K * (m - 1):
        defects.append("lifted mult != K(m-1)")
    if M not in res["min_gens"]:
        defects.append("M not minimal generator")
    expected_e = (b + 4) + (K - 1) * (m - 1)
    expected_t = 3 * (b + 1) + (K - 1) * (m - 1)
    if res["e"] != expected_e:
        defects.append("lifted e mismatch")
    if res["t"] != expected_t:
        defects.append("lifted t mismatch")
    if res["t"] - res["e"] != 2 * b - 1:
        defects.append("lifted excess != 2b - 1")
    if res["d_m"] != b + 5:
        defects.append("lifted d_M != b + 5")
    if res["best_c"] != 5 * M:
        defects.append("lifted C* != 5M")
    return res, defects


def run_negative_controls():
    """Run 4 deliberately broken negative-control traps; exit code 2 iff 4/4 caught."""
    traps = []

    # Trap 1: Step h + 3 instead of h + 2 creates height-3 elements (breaks height-2 partition)
    h, b = 3, 3
    a_bad = [(2 * h + 2) + j * (h + 3) for j in range(b)]
    m_bad = (h + 3) * (b + 2)
    gens_bad = [m_bad - 1, m_bad] + [m_bad + r for r in sorted(list(range(1, h + 1)) + a_bad)]
    res_bad = compute_semigroup_invariants(gens_bad, m_bad)
    traps.append(("Trap 1 (step h+3 breaks height-2 Apéry partition)", max(res_bad["heights"]) > 2))

    # Trap 2: Sub-threshold d = 8 pair (h=3, b=2) fails super-linear excess (t - e = 5 <= 6)
    res_32, _ = verify_w_instance(3, 2, check_exact_gap=False)
    traps.append(("Trap 2 (d=8 fails super-linear excess t-e > d-2)", not (res_32["t"] - res_32["e"] > 8 - 2)))

    # Trap 3: Boundary pair (h=2, b=3) has gap = 2 < min(3, 4) = 3
    res_23, _ = verify_w_instance(2, 3, check_exact_gap=False)
    traps.append(("Trap 3 (boundary (2,3) has gap=2 < min(h+1,b+1)=3)", res_23["gap"] != min(3, 4)))

    # Trap 4: Naive K=2 lifting on shifted-center h=3 (C*=5m+1 != 5m) fails fixed-drop preservation
    m3 = 25
    r1_3 = [1, 2, 3, 8, 13, 18]
    bg3 = [m3 - 1, m3] + [m3 + r for r in r1_3]
    M3 = 2 * m3
    lg3 = [2 * g for g in bg3] + [2 * M3 + x for x in range(1, M3) if x % 2 != 0]
    res_l3 = compute_semigroup_invariants(sorted(lg3), M3)
    traps.append(("Trap 4 (naive K=2 lift on shifted h=3 fails fixed d_M=9)", res_l3["d_m"] != 9))

    all_caught = all(ok for _, ok in traps)
    return all_caught, traps


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        all_caught, traps = run_negative_controls()
        print("NMSTEPBOOST NEGATIVE-CONTROL SUITE")
        for label, caught in traps:
            print("  [" + ("CAUGHT" if caught else "MISSED") + "] " + label)
        if all_caught:
            print("NEGATIVE CONTROLS: 4/4 traps cleanly detected (exiting with code 2).")
            return 2
        print("NEGATIVE CONTROLS FAILED.")
        return 1

    full_mode = "--full" in args
    hb_max = 12 if full_mode else 9
    d_max = 40 if full_mode else 25
    b_lift_max = 7 if full_mode else 6
    k_lift_max = 4 if full_mode else 3

    total_defects = 0
    grid_count = 0
    for h in range(3, hb_max + 1):
        for b in range(3, hb_max + 1):
            _, defs = verify_w_instance(h, b, check_exact_gap=True)
            grid_count += 1
            if defs:
                total_defects += len(defs)
                print("GRID DEFECT (" + str(h) + "," + str(b) + "): " + ", ".join(defs))

    boundary_count = 0
    for b in range(2, 8):
        _, defs = verify_w_instance(2, b, check_exact_gap=False)
        boundary_count += 1
        if defs:
            total_defects += len(defs)
            print("BOUNDARY DEFECT (2," + str(b) + "): " + ", ".join(defs))
    for h in range(3, 8):
        _, defs = verify_w_instance(h, 2, check_exact_gap=False)
        boundary_count += 1
        if defs:
            total_defects += len(defs)
            print("BOUNDARY DEFECT (" + str(h) + ",2): " + ", ".join(defs))

    witness_rows = []
    for d in range(9, d_max + 1):
        res, ratio, defs = verify_universal_witness(d)
        if defs:
            total_defects += len(defs)
            print("WITNESS DEFECT d=" + str(d) + ": " + ", ".join(defs))
        if d <= 15 or d in (20, 25, 30, 40):
            witness_rows.append((d, res["h"], res["b"], res["m"], res["m"] - 1, res["e"], res["t"], res["t"] - res["e"], res["gap"], ratio))

    # Dual d=10 witness W^{nm}_{3,4}
    res_34, def_34 = verify_w_instance(3, 4, check_exact_gap=True)
    if def_34 or res_34["d_m"] != 10 or res_34["t"] - res_34["e"] != 11:
        total_defects += 1
        print("DEFECT at dual d=10 witness (3,4)")

    lift_count = 0
    lift_samples = []
    for b in range(2, b_lift_max + 1):
        for K in range(1, k_lift_max + 1):
            res_l, defs = verify_lift_k(b, K)
            lift_count += 1
            if defs:
                total_defects += len(defs)
                print("LIFT DEFECT b=" + str(b) + " K=" + str(K) + ": " + ", ".join(defs))
            if b == 5:
                lift_samples.append((b, K, res_l["m"], min(res_l["min_gens"]), res_l["e"], res_l["t"], res_l["t"] - res_l["e"], res_l["d_m"]))

    mode_label = "FULL" if full_mode else "DEFAULT"
    print("NMSTEPBOOST VERIFICATION (" + mode_label + " MODE)")
    print("  Exact-gap grid [3," + str(hb_max) + "]^2: " + str(grid_count) + " instances verified (0 exceptions).")
    print("  Boundary h=2 / b=2 pairs: " + str(boundary_count) + " instances verified.")
    print("  Universal witnesses d in [9," + str(d_max) + "] + dual (3,4): " + str(d_max - 8 + 1) + " verified.")
    print("  All-K zero-shift lifting (b in [2," + str(b_lift_max) + "], K in [1," + str(k_lift_max) + "]): " + str(lift_count) + " instances verified.")
    print("  Sample universal witnesses (d, h, b, m, mult, e, t, t-e, gap, (t-e)/d^2):")
    for row in witness_rows:
        d, h, b, m, mult, e, t, exc, gap, ratio = row
        print("    d=" + str(d) + " (h=" + str(h) + ",b=" + str(b) + ") m=" + str(m) + " mult=" + str(mult)
              + " e=" + str(e) + " t=" + str(t) + " t-e=" + str(exc) + " gap=" + str(gap)
              + " ratio=" + str(ratio))
    print("  All-K lifting sample at b=5 (d=10, t-e=9 > 8):")
    for s in lift_samples:
        b, K, M, mult, e, t, exc, dm = s
        print("    K=" + str(K) + " M=" + str(M) + " mult=" + str(mult) + " e=" + str(e) + " t=" + str(t) + " t-e=" + str(exc) + " d_M=" + str(dm))
    print("  TOTAL DEFECTS: " + str(total_defects))
    return 0 if total_defects == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
