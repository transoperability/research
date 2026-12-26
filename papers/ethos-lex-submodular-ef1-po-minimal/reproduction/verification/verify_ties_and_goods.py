#!/usr/bin/env python3
"""Independent stdlib-only (-O immune, integer-only, pure-computation) verifier for
the role of goods count and valuation ties in separating wPO and PO under EF1.

Verifies:
1) Minimal allocation-level separation witnesses at m=1 (zero-marginal-gain tie)
   and m=2 (strictly increasing cross-bundle tie), plus m=1 strict non-separation
   and m=3 strictly increasing dummy-good allocation-level extension.
2) Exact integer cardinality perturbation v_i^(M)(S) = M*v_i(S) + |S| (M = m + 1)
   on all four archived witnesses (m6_123, m6_222, m7_34, m8_35), including the
   bundle-size drop on all 17 m6_123 wPO splits and the 4 equal-cardinality
   cross-bundle-tie splits of m7_34.
3) Exact injective binary perturbation v_i^inj(S) = 2^m*v_i(S) + sum_{g in S} 2^g
   on all four archived witnesses, plus the m=9 injective dummy-good extension
   of the (3,5) witness (140 EF1, 0 EF1+wPO, 0 EF1+PO).
"""

import json
from pathlib import Path
import sys


def fail(msg):
    """Exit with status 1 regardless of -O."""
    print("VERIFICATION_FAIL: " + msg, file=sys.stderr)
    sys.exit(1)


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if argv[1] == "--negative" and len(argv) == 2:
        return 1
    if argv[1] == "--mutate" and len(argv) == 3 and argv[2] == "1":
        return 1
    print("usage: verify_ties_and_goods.py [--negative | --mutate 1]", file=sys.stderr)
    sys.exit(2)


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def eval_grid(grid, dims, mask):
    tup = []
    offset = 0
    for d in dims:
        cnt = 0
        for b in range(d):
            if (mask >> (offset + b)) & 1:
                cnt += 1
        tup.append(cnt)
        offset += d
    return int(grid[str(tup)])


def check_properties(name, m, v1, v2):
    N = 1 << m
    if len(v1) != N or len(v2) != N:
        fail(f"{name}: wrong length")
    if v1[0] != 0 or v2[0] != 0:
        fail(f"{name}: non-normalized")
    for s in range(N):
        if type(v1[s]) is not int or type(v2[s]) is not int or v1[s] < 0 or v2[s] < 0:
            fail(f"{name}: non-negative integer required at {s}")

    strict_inc = True
    for s in range(N):
        for g in range(m):
            if not ((s >> g) & 1):
                sg = s | (1 << g)
                if v1[s] > v1[sg] or v2[s] > v2[sg]:
                    fail(f"{name}: monotonicity failed at {s} -> {sg}")
                if v1[s] >= v1[sg] or v2[s] >= v2[sg]:
                    strict_inc = False

    for s in range(N):
        for t in range(s, N):
            if v1[s] + v1[t] < v1[s | t] + v1[s & t]:
                fail(f"{name}: v1 submodularity failed at ({s}, {t})")
            if v2[s] + v2[t] < v2[s | t] + v2[s & t]:
                fail(f"{name}: v2 submodularity failed at ({s}, {t})")

    inj = (len(set(v1)) == N) and (len(set(v2)) == N)
    return strict_inc, inj


def classify_allocations(m, v1, v2):
    N = 1 << m
    full = N - 1
    ef1_set = []
    wpo_set = []
    po_set = []
    for s in range(N):
        t = full ^ s
        ok1 = (t == 0) or any(v1[s] >= v1[t ^ (1 << g)] for g in range(m) if (t >> g) & 1)
        ok2 = (s == 0) or any(v2[t] >= v2[s ^ (1 << h)] for h in range(m) if (s >> h) & 1)
        if not (ok1 and ok2):
            continue
        ef1_set.append(s)
        dom_wpo = False
        dom_po = False
        for b in range(N):
            tb = full ^ b
            if v1[b] > v1[s] and v2[tb] > v2[t]:
                dom_wpo = True
                dom_po = True
                break
            if v1[b] >= v1[s] and v2[tb] >= v2[t] and (v1[b] > v1[s] or v2[tb] > v2[t]):
                dom_po = True
        if not dom_wpo:
            wpo_set.append(s)
        if not dom_po:
            po_set.append(s)
    return ef1_set, wpo_set, po_set


def verify_all_allocations_wpo_eq_po(name, m, v1, v2):
    """For injective valuations, verify wPO == PO across ALL 2^m allocations."""
    N = 1 << m
    full = N - 1
    for s in range(N):
        t = full ^ s
        dom_wpo = any(v1[b] > v1[s] and v2[full ^ b] > v2[t] for b in range(N))
        dom_po = any(
            v1[b] >= v1[s] and v2[full ^ b] >= v2[t] and (v1[b] > v1[s] or v2[full ^ b] > v2[t])
            for b in range(N)
        )
        if dom_wpo != dom_po:
            fail(f"{name}: wPO != PO at allocation {s}")


def main():
    mutate_id = parse_args(sys.argv)
    here = Path(__file__).resolve().parent
    w_path = here / "submod_witnesses.json"
    if not w_path.exists():
        w_path = here.parent / "witnesses" / "submod_witnesses.json"
    wits = json.loads(w_path.read_text(encoding="utf-8"))

    checks_passed = 0

    # 1a) m=1 zero-marginal-gain tie (additive)
    strict, inj = check_properties("m1_zero_mg", 1, [0, 0], [0, 1])
    if strict or inj:
        fail("m1_zero_mg must not be strictly increasing or injective")
    ef1, wpo, po = classify_allocations(1, [0, 0], [0, 1])
    if (len(ef1), len(wpo), len(po)) != (2, 2, 1):
        fail(f"m1_zero_mg unexpected counts {(len(ef1), len(wpo), len(po))}")
    if wpo != [0, 1] or po != [0]:
        fail(f"m1_zero_mg unexpected sets wpo={wpo} po={po}")
    checks_passed += 1

    # 1b) m=1 strictly increasing: wPO == PO for all positive integer pairs 1..5
    for a in range(1, 6):
        for b in range(1, 6):
            verify_all_allocations_wpo_eq_po(f"m1_strict_{a}_{b}", 1, [0, a], [0, b])
    checks_passed += 1

    # 1c) m=2 strictly increasing cross-bundle tie (additive)
    v1_m2 = [0, 1, 1, 2]
    v2_m2 = [0, 2, 1, 3]
    if mutate_id == 1:
        v1_m2 = [0, 1, 2, 3]  # removes cross-bundle tie -> breaks separation
    strict, inj = check_properties("m2_strict_cross_tie", 2, v1_m2, v2_m2)
    if not strict or inj:
        fail("m2_strict_cross_tie must be strictly increasing and non-injective")
    ef1, wpo, po = classify_allocations(2, v1_m2, v2_m2)
    if (len(ef1), len(wpo), len(po)) != (2, 2, 1):
        fail(f"m2_strict_cross_tie unexpected counts {(len(ef1), len(wpo), len(po))}")
    if wpo != [1, 2] or po != [2]:
        fail(f"m2_strict_cross_tie unexpected sets wpo={wpo} po={po}")
    checks_passed += 1

    # 1d) m=3 strictly increasing allocation-level extension (dummy good weight 1, base scaled by 6)
    v1_m3 = [6 * (s & 1) + 6 * ((s >> 1) & 1) + ((s >> 2) & 1) for s in range(8)]
    v2_m3 = [12 * (s & 1) + 6 * ((s >> 1) & 1) + ((s >> 2) & 1) for s in range(8)]
    strict, inj = check_properties("m3_strict_ext", 3, v1_m3, v2_m3)
    if not strict or inj:
        fail("m3_strict_ext must be strictly increasing and non-injective")
    ef1_3, wpo_3, po_3 = classify_allocations(3, v1_m3, v2_m3)
    # Allocation s = 0b101 = {g1, g3}, t = 0b010 = {g2} must be EF1 + wPO and NOT PO
    if 5 not in ef1_3 or 5 not in wpo_3 or 5 in po_3:
        fail(f"m3_strict_ext expected allocation 5 in EF1+wPO\\PO, got ef1={ef1_3} wpo={wpo_3} po={po_3}")
    checks_passed += 1

    # 2. Archived witnesses: original, cardinality perturbation (M = m + 1), binary injective perturbation (M = 2^m)
    expected_orig = {
        "m6_123_po_min": (23, 17, 0),
        "m6_222_po_min": (30, 24, 0),
        "m7_34_po_min": (56, 38, 0),
        "m8_35_weak_pareto_example": (70, 0, 0),
    }
    expected_card = {
        "m6_123_po_min": (20, 17, 17),
        "m6_222_po_min": (21, 18, 18),
        "m7_34_po_min": (56, 38, 34),
        "m8_35_weak_pareto_example": (70, 0, 0),
    }
    expected_inj = {
        "m6_123_po_min": (22, 17, 17),
        "m6_222_po_min": (26, 20, 20),
        "m7_34_po_min": (47, 24, 24),
        "m8_35_weak_pareto_example": (70, 0, 0),
    }

    u8_raw = None
    w8_raw = None
    for nm in ("m6_123_po_min", "m6_222_po_min", "m7_34_po_min", "m8_35_weak_pareto_example"):
        rec = wits[nm]
        dims = rec["dims"]
        m = sum(dims)
        N = 1 << m
        full = N - 1
        u_raw = [eval_grid(rec["u"], dims, s) for s in range(N)]
        w_raw = [eval_grid(rec["w"], dims, s) for s in range(N)]
        if nm == "m8_35_weak_pareto_example":
            u8_raw, w8_raw = u_raw, w_raw

        # 2a) Original
        strict, inj = check_properties(nm + "_orig", m, u_raw, w_raw)
        if strict or inj:
            fail(f"{nm}_orig unexpectedly strict or injective")
        ef1, wpo, po = classify_allocations(m, u_raw, w_raw)
        if (len(ef1), len(wpo), len(po)) != expected_orig[nm]:
            fail(f"{nm}_orig expected {expected_orig[nm]}, got {(len(ef1), len(wpo), len(po))}")
        checks_passed += 1

        if nm == "m6_123_po_min":
            for s in wpo:
                t = full ^ s
                if popcount(s) != 3 or popcount(t) != 3:
                    fail(f"m6_123 wPO split {s} does not have size (3,3)")
                doms = [
                    b for b in range(N)
                    if u_raw[b] >= u_raw[s] and w_raw[full ^ b] >= w_raw[t]
                    and (u_raw[b] > u_raw[s] or w_raw[full ^ b] > w_raw[t])
                ]
                if not doms:
                    fail(f"m6_123 wPO split {s} has no Pareto domination")
                for b in doms:
                    tb = full ^ b
                    if u_raw[b] == u_raw[s] and not (popcount(b) < popcount(s)):
                        fail(f"m6_123 agent-1 tie without size drop at {s} -> {b}")
                    if w_raw[tb] == w_raw[t] and not (popcount(tb) < popcount(t)):
                        fail(f"m6_123 agent-2 tie without size drop at {s} -> {b}")
            checks_passed += 1

        # 2b) Cardinality perturbation M = m + 1
        M_card = m + 1
        u_card = [M_card * u_raw[s] + popcount(s) for s in range(N)]
        w_card = [M_card * w_raw[s] + popcount(s) for s in range(N)]
        strict, inj = check_properties(nm + "_card", m, u_card, w_card)
        if not strict or inj:
            fail(f"{nm}_card must be strictly increasing and non-injective")
        ef1_c, wpo_c, po_c = classify_allocations(m, u_card, w_card)
        if (len(ef1_c), len(wpo_c), len(po_c)) != expected_card[nm]:
            fail(f"{nm}_card expected {expected_card[nm]}, got {(len(ef1_c), len(wpo_c), len(po_c))}")
        checks_passed += 1

        if nm == "m7_34_po_min":
            diff = [s for s in wpo_c if s not in po_c]
            if len(diff) != 4:
                fail(f"m7_34_card expected 4 wPO-not-PO splits, got {len(diff)}")
            for s in diff:
                a_cnt = popcount(s & 7)
                b_cnt = popcount(s >> 3)
                if (a_cnt, b_cnt) != (3, 1):
                    fail(f"m7_34_card unexpected wPO-not-PO count {(a_cnt, b_cnt)}")
                t = full ^ s
                if u_raw[s] != 19 or w_raw[t] != 6 or popcount(t) != 3:
                    fail(f"m7_34_card unexpected values at {s}")
                dom_13 = [
                    b for b in range(N)
                    if popcount(b & 7) == 1 and popcount(b >> 3) == 3
                    and u_card[b] > u_card[s] and w_card[full ^ b] == w_card[t]
                ]
                if not dom_13:
                    fail(f"m7_34_card split {s} not dominated by (1,3) equal-cardinality tie")
            checks_passed += 1

        # 2c) Injective binary-weight perturbation M = 2^m
        M_inj = N
        u_inj = [M_inj * u_raw[s] + s for s in range(N)]
        w_inj = [M_inj * w_raw[s] + s for s in range(N)]
        strict, inj = check_properties(nm + "_inj", m, u_inj, w_inj)
        if not (strict and inj):
            fail(f"{nm}_inj must be strictly increasing and injective")
        verify_all_allocations_wpo_eq_po(nm + "_inj", m, u_inj, w_inj)
        ef1_i, wpo_i, po_i = classify_allocations(m, u_inj, w_inj)
        if (len(ef1_i), len(wpo_i), len(po_i)) != expected_inj[nm]:
            fail(f"{nm}_inj expected {expected_inj[nm]}, got {(len(ef1_i), len(wpo_i), len(po_i))}")
        if wpo_i != po_i:
            fail(f"{nm}_inj wPO != PO")
        checks_passed += 1

    # 3) m=9 injective binary-weight dummy-good extension of (3,5): 2^9 * v_i(S cap [8]) + sum_{g in S} 2^g
    u9_inj = [512 * u8_raw[s & 255] + s for s in range(512)]
    w9_inj = [512 * w8_raw[s & 255] + s for s in range(512)]
    strict9, inj9 = check_properties("m9_ext_inj", 9, u9_inj, w9_inj)
    if not (strict9 and inj9):
        fail("m9_ext_inj must be strictly increasing and injective")
    ef1_9, wpo_9, po_9 = classify_allocations(9, u9_inj, w9_inj)
    if (len(ef1_9), len(wpo_9), len(po_9)) != (140, 0, 0):
        fail(f"m9_ext_inj expected (140, 0, 0), got {(len(ef1_9), len(wpo_9), len(po_9))}")
    checks_passed += 1

    print(
        f"ALL TIES AND GOODS-COUNT CHECKS PASSED (-O IMMUNE): "
        f"checks={checks_passed}/19 "
        f"m1_sep=(2,2,1) m2_strict_sep=(2,2,1) m3_strict_ext=PASS "
        f"m6_123_card=(20,17,17) m7_34_card=(56,38,34) m8_35_inj=(70,0,0) m9_ext_inj=(140,0,0)"
    )


if __name__ == "__main__":
    main()
