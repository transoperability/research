#!/usr/bin/env python3
"""
Exact pure-integer and Fraction verifier for:
  "Quarter-Quadratic Non-Multiplicity Type Explosion
   (lim inf T_max^{non-mult}(d)/d^2 >= 1/4), Super-Linear Excess for All d >= 11,
   and Exact Runner-Up Gap Rigidity"

Zero external dependencies (Python standard library only: sys, heapq, fractions).
Zero floating-point arithmetic. Zero assert statements.

Modes:
  (default)   Verify core theorems, exact grid (h in [4, 9], b in [3, 9]),
              universal witnesses d in [11, 25], and exact Q-ratio certifications.
  --full      Extended verification across h in [4, 13], b in [3, 13],
              boundary cases (h=3, b in [4, 8]; h in [5, 8], b=2),
              and universal witnesses d in [11, 40].
  --negative  Run 4 deliberately broken negative-control traps; exits with code 2
              if and only if every trap is cleanly detected.
"""

import heapq
import sys
from fractions import Fraction


def build_qstar_nm(h, b):
    """Construct Q^{*,nm}_{h,b} and compute all semigroup invariants exactly."""
    a_seq = [(2 * h + 1) + j * (h + 1) for j in range(b)]
    m = (h + 1) * b + 2 * h + 3
    r1 = sorted(list(range(1, h + 1)) + a_seq)
    gens = [m - 1, m] + [m + r for r in r1]

    # Exact Apéry set Ap(S, m) via Dijkstra on Z/mZ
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

    # Exact membership in S up to max(ap) + m
    max_val = max(ap) + m
    in_s = [False] * (max_val + 1)
    for r in range(m):
        val = ap[r]
        while val <= max_val:
            in_s[val] = True
            val += m

    # Minimal generating set G(S)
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

    # Pseudo-Frobenius set PF(S) from maximal elements of Ap(S, m)\{0}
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

    # Exact shift multiplicity spectrum N(C) = |{(w1, w2) in Ap^2 : w1 + w2 = C}|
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
    r0_act = [r for r in range(m) if heights[r] == 0]
    r1p_act = [r for r in range(m) if heights[r] == 1]
    r2_act = [r for r in range(m) if heights[r] == 2]

    return {
        "h": h,
        "b": b,
        "m": m,
        "a_seq": a_seq,
        "R1": r1,
        "gens": gens,
        "min_gens": min_gens,
        "ap": ap,
        "heights": heights,
        "R0_act": r0_act,
        "R1p_act": r1p_act,
        "R2_act": r2_act,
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


def closed_form_n22(h, b, k):
    """Exact closed-form N_{22}(C^* +/- k) for k >= 1."""
    q, rem = divmod(k, h + 1)
    if rem == 0:
        return max(0, b + 1 - q) * h
    return max(0, b + 1 - q) * (h - rem) + max(0, b - q) * (rem - 1)


def verify_instance(h, b, check_exact_gap=True):
    """Verify all Theorem 1 and Theorem 3 claims for Q^{*,nm}_{h,b}."""
    res = build_qstar_nm(h, b)
    m = res["m"]
    defects = []

    expected_m = (h + 1) * b + 2 * h + 3
    if m != expected_m:
        defects.append("m mismatch")
    if min(res["min_gens"]) != m - 1:
        defects.append("multiplicity != m - 1")
    if res["min_gens"] != sorted(res["gens"]):
        defects.append("minimal generators != construction generators")
    if res["e"] != h + b + 2:
        defects.append("e != h + b + 2")

    # Exact height partition
    expected_r0 = [0, m - 1]
    expected_r1p = sorted(res["R1"] + [m - 2])
    expected_r2 = sorted(set(range(h + 1, m - 2)) - set(res["a_seq"]))
    if res["R0_act"] != expected_r0:
        defects.append("R0_act mismatch")
    if res["R1p_act"] != expected_r1p:
        defects.append("R1p_act mismatch")
    if res["R2_act"] != expected_r2:
        defects.append("R2_act mismatch")
    if max(res["heights"]) != 2:
        defects.append("max height != 2")

    # Reflection symmetry of R2 around (m + h - 2)/2
    r2_set = set(expected_r2)
    for r in expected_r2:
        if (m + h - 2 - r) not in r2_set:
            defects.append("R2 symmetry failure")
            break

    # Exact PF(S) and type
    expected_pf = [m + r for r in expected_r2]
    if res["pf"] != expected_pf:
        defects.append("PF(S) != m + R2")
    if res["t"] != h * (b + 1):
        defects.append("t != h(b + 1)")
    if res["gF"] != 2 * m - 3:
        defects.append("gF != 2m - 3")
    if res["t"] - res["e"] != (h - 1) * b - 2:
        defects.append("excess != (h - 1)b - 2")

    # Exact Apéry drop and optimal shift
    expected_c_star = 5 * m + h - 2
    if res["d_m"] != h + b + 3:
        defects.append("d_m != h + b + 3")
    if res["best_c"] != expected_c_star:
        defects.append("best_c != 5m + h - 2")
    if res["best_matches"] != h * (b + 1):
        defects.append("best_matches != |R2|")

    # Exact N_{22}(C^* +/- k) closed-form check for all k >= 1
    max_k = 2 * m
    for k in range(1, max_k + 1):
        pred = closed_form_n22(h, b, k)
        c_minus = expected_c_star - k
        c_plus = expected_c_star + k
        if res["counts_22"].get(c_minus, 0) != pred:
            defects.append("N22(C* - k) mismatch at k=" + str(k))
            break
        if res["counts_22"].get(c_plus, 0) != pred:
            defects.append("N22(C* + k) mismatch at k=" + str(k))
            break

    # Exact runner-up gap Theorem 3
    if check_exact_gap:
        expected_gap = min(h, b + 1)
        if res["gap"] != expected_gap:
            defects.append("gap != min(h, b + 1)")
    else:
        if res["gap"] <= 0:
            defects.append("optimal shift not strictly unique")

    return res, defects


def verify_universal_witness(d):
    """Verify Theorem 2 and Theorem 3 for balanced witness at drop d >= 11."""
    h = (d - 1) // 2  # ceil((d - 2) / 2)
    b = (d - 4) // 2  # floor((d - 4) / 2)
    res, defects = verify_instance(h, b, check_exact_gap=True)
    if res["d_m"] != d:
        defects.append("d_m != d")
    expected_excess = (d * d - 8 * d + 8) // 4
    if res["t"] - res["e"] != expected_excess:
        defects.append("closed-form excess mismatch")
    if not (res["t"] - res["e"] > d - 2):
        defects.append("excess not super-linear (> d - 2)")
    expected_gap = (d - 2) // 2
    if res["gap"] != expected_gap:
        defects.append("universal gap != floor((d - 2) / 2)")
    ratio = Fraction(res["t"] - res["e"], d * d)
    return res, ratio, defects


def run_negative_controls():
    """Run 4 negative-control traps; return (passed_all_traps, messages)."""
    traps = []

    # Trap 1: Perturbed AP start a_0 = 2h instead of 2h + 1 destroys minimality of m + 2h
    h, b = 5, 3
    m = (h + 1) * b + 2 * h + 3
    bad_a = [2 * h + j * (h + 1) for j in range(b)]
    bad_gens = [m - 1, m] + [m + r for r in sorted(list(range(1, h + 1)) + bad_a)]
    # 2h = h + h => m + 2h is NOT needed? Wait: (m + h) + (m + h) = 2m + 2h > m + 2h,
    # instead check if R2 reflection symmetry fails for a_0 = 2h!
    bad_r2 = sorted(set(range(h + 1, m - 2)) - set(bad_a))
    sym_ok = all((m + h - 2 - r) in set(bad_r2) for r in bad_r2)
    traps.append(("Trap 1 (perturbed a_0 = 2h breaks R2 symmetry)", not sym_ok))

    # Trap 2: Boundary pair (h=4, b=3) has gap = 2 < min(4, 4) = 4
    res_43, _ = verify_instance(4, 3, check_exact_gap=False)
    traps.append(("Trap 2 (boundary (4,3) violates gap=min(h,b+1))", res_43["gap"] != min(4, 4)))

    # Trap 3: Sub-threshold d = 10 balanced pair (h=4, b=3) fails super-linear excess (t - e = 7 <= 8)
    traps.append(("Trap 3 (d=10 fails super-linear excess t-e > d-2)", not (res_43["t"] - res_43["e"] > 10 - 2)))

    # Trap 4: Perturbed shift C* - 1 is strictly suboptimal for (5, 3)
    res_53, _ = verify_instance(5, 3, check_exact_gap=True)
    c_star = res_53["best_c"]
    n_star = res_53["counts"][c_star]
    n_pert = res_53["counts"].get(c_star - 1, 0)
    traps.append(("Trap 4 (perturbed shift C*-1 strictly suboptimal)", n_pert < n_star))

    all_caught = all(ok for _, ok in traps)
    return all_caught, traps


def main():
    args = set(sys.argv[1:])
    if "--negative" in args:
        all_caught, traps = run_negative_controls()
        print("NMQUARTERQUAD NEGATIVE-CONTROL SUITE")
        for label, caught in traps:
            status = "CAUGHT" if caught else "MISSED"
            print("  [" + status + "] " + label)
        if all_caught:
            print("NEGATIVE CONTROLS: 4/4 traps cleanly detected (exiting with code 2).")
            return 2
        print("NEGATIVE CONTROLS FAILED: at least one trap was missed.")
        return 1

    full_mode = "--full" in args
    h_max = 13 if full_mode else 9
    b_max = 13 if full_mode else 9
    d_max = 40 if full_mode else 25

    total_defects = 0
    grid_count = 0
    gap_count = 0

    for h in range(4, h_max + 1):
        for b in range(3, b_max + 1):
            exact_gap_req = (h >= 4 and b >= 4) or (h >= 5 and b >= 3)
            _, defects = verify_instance(h, b, check_exact_gap=exact_gap_req)
            grid_count += 1
            if exact_gap_req:
                gap_count += 1
            if defects:
                total_defects += len(defects)
                print("DEFECT at (h=" + str(h) + ", b=" + str(b) + "): " + ", ".join(defects))

    boundary_count = 0
    if full_mode:
        for b in range(4, 9):
            _, defects = verify_instance(3, b, check_exact_gap=False)
            boundary_count += 1
            if defects:
                total_defects += len(defects)
                print("BOUNDARY DEFECT at (3," + str(b) + "): " + ", ".join(defects))
        for h in range(5, 9):
            _, defects = verify_instance(h, 2, check_exact_gap=False)
            boundary_count += 1
            if defects:
                total_defects += len(defects)
                print("BOUNDARY DEFECT at (" + str(h) + ",2): " + ", ".join(defects))

    # Universal witnesses d in [11, d_max]
    witness_rows = []
    for d in range(11, d_max + 1):
        res, ratio, defects = verify_universal_witness(d)
        if defects:
            total_defects += len(defects)
            print("WITNESS DEFECT at d=" + str(d) + ": " + ", ".join(defects))
        if d <= 16 or d in (20, 25, 30, 40):
            witness_rows.append((d, res["h"], res["b"], res["m"], res["m"] - 1, res["e"], res["t"], res["t"] - res["e"], res["gap"], ratio))

    # Dual d=11 witness Q^{*,nm}_{4,4}
    res_44, def_44 = verify_instance(4, 4, check_exact_gap=True)
    if def_44 or res_44["d_m"] != 11 or res_44["t"] - res_44["e"] != 10:
        total_defects += 1
        print("DEFECT at dual d=11 witness (4,4)")

    # Exact asymptotic Fraction check: at d = 1000, ratio = 248002 / 1000000 = 124001 / 500000
    d_asym = 1000
    asym_excess = (d_asym * d_asym - 8 * d_asym + 8) // 4
    asym_ratio = Fraction(asym_excess, d_asym * d_asym)
    if asym_ratio <= Fraction(1, 5) or asym_ratio >= Fraction(1, 4):
        total_defects += 1
        print("DEFECT in asymptotic ratio check")

    mode_label = "FULL" if full_mode else "DEFAULT"
    print("NMQUARTERQUAD VERIFICATION (" + mode_label + " MODE)")
    print("  Grid (h in [4," + str(h_max) + "], b in [3," + str(b_max) + "]): " + str(grid_count) + " instances verified (" + str(gap_count) + " exact-gap).")
    if full_mode:
        print("  Boundary cases (h=3, b in [4,8]; h in [5,8], b=2): " + str(boundary_count) + " instances verified.")
    print("  Universal witnesses d in [11," + str(d_max) + "] + dual (4,4): " + str(d_max - 10 + 1) + " verified.")
    print("  Sample universal witnesses (d, h, b, m, mult, e, t, t-e, gap, (t-e)/d^2):")
    for row in witness_rows:
        d, h, b, m, mult, e, t, exc, gap, ratio = row
        print("    d=" + str(d) + " (h=" + str(h) + ",b=" + str(b) + ") m=" + str(m) + " mult=" + str(mult)
              + " e=" + str(e) + " t=" + str(t) + " t-e=" + str(exc) + " gap=" + str(gap)
              + " ratio=" + str(ratio))
    print("  Dual d=11 witness Q^{*,nm}_{4,4}: m=" + str(res_44["m"]) + " mult=" + str(res_44["m"] - 1)
          + " e=" + str(res_44["e"]) + " t=" + str(res_44["t"]) + " t-e=" + str(res_44["t"] - res_44["e"])
          + " C*=" + str(res_44["best_c"]) + " gap=" + str(res_44["gap"]))
    print("  Exact Fraction check at d=1000: (t-e)/d^2 = " + str(asym_ratio) + " -> 1/4")
    print("  TOTAL DEFECTS: " + str(total_defects))
    return 0 if total_defects == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
