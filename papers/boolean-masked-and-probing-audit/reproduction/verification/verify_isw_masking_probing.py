"""Exact Exhaustive Probing-Security Verification Suite for Ishai-Sahai-Wagner (ISW 2003)
1st-Order (2-Share) and 2nd-Order (3-Share) Boolean Masked AND Gadgets.

Pure Python 3.9 stdlib-only (-I -B -O), integer arithmetic in the verification, ZERO assert.

Verifies:
  1. Theorem 1 (1st-Order ISW 2-Share Masked AND Gadget — Exact 1-Probing Security):
     Over ALL 2^5 = 32 assignments (a0, a1, b0, b1, r) in F_2^5:
       - Exact functional correctness c0 ^ c1 == (a0 ^ a1) & (b0 ^ b1) (32/32).
       - Exact 1-probing non-interference: EVERY single wire (all 13 input, random,
         partial-product, intermediate, and output wires) has an IDENTICAL exact
         count distribution across all 4 secret inputs (a, b) in F_2^2!
  2. Theorem 2 (2nd-Order ISW 3-Share Masked AND Gadget — Exact 2-Probing Security):
     Over ALL 2^9 = 512 assignments (a0, a1, a2, b0, b1, b2, r01, r02, r12) in F_2^9:
       - Exact functional correctness c0 ^ c1 ^ c2 == (a0^a1^a2) & (b0^b1^b2) (512/512).
       - Exact 2-probing non-interference: EVERY unordered pair (w_i, w_j) among all
         30 internal & output wires (C(27, 2) = 351 wire pairs!) has an IDENTICAL
         4-bin joint distribution across all 4 secret inputs (a, b) in F_2^2!
  3. Three Negative Controls (NEGCTRL-1..3):
     - NEGCTRL-1 (ISW Parenthesization Bug): Computing r ^ ((a0*b1) ^ (a1*b0)) instead of
       (r ^ (a0*b1)) ^ (a1*b0) leaks (a, b) on a SINGLE 1-probe!
     - NEGCTRL-2 (Zero-Randomness Sabotage): Fixing r = 0 leaks (a, b) on output share c1.
     - NEGCTRL-3 (Order-Threshold Sharpness): A 2-probe (c0, c1) on the 1st-order gadget
       recovers a & b deterministically.

Usage:
  /usr/bin/python3 -I -B -O verify_isw_masking_probing.py
"""
import sys
import time


def eval_isw1_wires(a0, a1, b0, b1, r, bad_paren=False):
    """Return dict of ALL wire values for the 1st-order (2-share) ISW AND gadget."""
    p00 = a0 & b0
    p01 = a0 & b1
    p10 = a1 & b0
    p11 = a1 & b1
    c0 = p00 ^ r
    if bad_paren:
        # BUGGY parenthesization: s1 = p01 ^ p10 is unmasked!
        s1 = p01 ^ p10
        s2 = r ^ s1
    else:
        # SECURE ISW parenthesization: mask p01 with r BEFORE adding p10!
        s1 = r ^ p01
        s2 = s1 ^ p10
    c1 = p11 ^ s2
    return {
        "a0": a0, "a1": a1, "b0": b0, "b1": b1, "r": r,
        "p00": p00, "p01": p01, "p10": p10, "p11": p11,
        "s1": s1, "s2": s2, "c0": c0, "c1": c1,
    }


def eval_isw2_wires(a0, a1, a2, b0, b1, b2, r01, r02, r12):
    """Return list of (name, val) for ALL 27 wires of the 2nd-order (3-share) ISW AND gadget."""
    p00 = a0 & b0
    p01 = a0 & b1
    p02 = a0 & b2
    p10 = a1 & b0
    p11 = a1 & b1
    p12 = a1 & b2
    p20 = a2 & b0
    p21 = a2 & b1
    p22 = a2 & b2

    # Masked cross-terms (strict ISW left-to-right parenthesization):
    t01_a = r01 ^ p01
    t01 = t01_a ^ p10
    t02_a = r02 ^ p02
    t02 = t02_a ^ p20
    t12_a = r12 ^ p12
    t12 = t12_a ^ p21

    # Output shares:
    c0_a = p00 ^ r01
    c0 = c0_a ^ r02
    c1_a = p11 ^ t01
    c1 = c1_a ^ r12
    c2_a = p22 ^ t02
    c2 = c2_a ^ t12

    return [
        ("a0", a0), ("a1", a1), ("a2", a2),
        ("b0", b0), ("b1", b1), ("b2", b2),
        ("r01", r01), ("r02", r02), ("r12", r12),
        ("p00", p00), ("p01", p01), ("p02", p02),
        ("p10", p10), ("p11", p11), ("p12", p12),
        ("p20", p20), ("p21", p21), ("p22", p22),
        ("t01_a", t01_a), ("t01", t01),
        ("t02_a", t02_a), ("t02", t02),
        ("t12_a", t12_a), ("t12", t12),
        ("c0_a", c0_a), ("c0", c0),
        ("c1_a", c1_a), ("c1", c1),
        ("c2_a", c2_a), ("c2", c2),
    ]


def check_isw1(bad_paren=False, zero_r=False):
    """Exhaustively check correctness and 1-probing security of 1st-order ISW AND."""
    # For each secret (a, b) in {0,1}^2, count wire=1 occurrences across all (a0, b0, r)
    # Note: a1 = a ^ a0, b1 = b ^ b0
    wire_names = list(eval_isw1_wires(0, 0, 0, 0, 0, bad_paren=bad_paren).keys())
    counts = {w: {} for w in wire_names}
    correct = 0
    total = 0
    r_vals = (0,) if zero_r else (0, 1)

    for a in (0, 1):
        for b in (0, 1):
            for w in wire_names:
                counts[w][(a, b)] = 0
            for a0 in (0, 1):
                a1 = a ^ a0
                for b0 in (0, 1):
                    b1 = b ^ b0
                    for r in r_vals:
                        total += 1
                        ws = eval_isw1_wires(a0, a1, b0, b1, r, bad_paren=bad_paren)
                        if (ws["c0"] ^ ws["c1"]) == (a & b):
                            correct += 1
                        for w in wire_names:
                            counts[w][(a, b)] += ws[w]

    leaking_wires = []
    for w in wire_names:
        vals = set(counts[w].values())
        if len(vals) > 1:
            leaking_wires.append((w, counts[w]))
    return (correct == total), len(wire_names), leaking_wires, counts


def check_isw2():
    """Exhaustively check correctness and 2-probing security of 2nd-order ISW AND (all 512 states)."""
    sample = eval_isw2_wires(0, 0, 0, 0, 0, 0, 0, 0, 0)
    W = len(sample)
    names = [p[0] for p in sample]
    # Pre-collect wire bitvectors per secret (a, b): 128 states per secret!
    # For each pair (i, j), accumulate 4-bin joint histogram [00, 01, 10, 11] per secret (a, b).
    states_by_sec = {}
    correct = 0
    total = 0
    for a in (0, 1):
        for b in (0, 1):
            lst = []
            for a0 in (0, 1):
                for a1 in (0, 1):
                    a2 = a ^ a0 ^ a1
                    for b0 in (0, 1):
                        for b1 in (0, 1):
                            b2 = b ^ b0 ^ b1
                            for r01 in (0, 1):
                                for r02 in (0, 1):
                                    for r12 in (0, 1):
                                        total += 1
                                        ws = eval_isw2_wires(a0, a1, a2, b0, b1, b2, r01, r02, r12)
                                        vals = [v for _, v in ws]
                                        # c0 is index 25, c1 is 27, c2 is 29
                                        if (vals[25] ^ vals[27] ^ vals[29]) == (a & b):
                                            correct += 1
                                        lst.append(vals)
            states_by_sec[(a, b)] = lst

    # Check ALL C(W, 2) pairs of wires!
    leaking_pairs = []
    num_pairs = 0
    for i in range(W):
        for j in range(i + 1, W):
            num_pairs += 1
            hists = []
            for sec in ((0, 0), (0, 1), (1, 0), (1, 1)):
                h = [0, 0, 0, 0]
                for vals in states_by_sec[sec]:
                    h[(vals[i] << 1) | vals[j]] += 1
                hists.append(tuple(h))
            if len(set(hists)) > 1:
                leaking_pairs.append((names[i], names[j], hists))
    return (correct == total), W, num_pairs, leaking_pairs


def main():
    t0 = time.time()
    all_ok = True

    print("=== PART 1: Theorem 1 — 1st-Order ISW 2-Share Masked AND (Exact 1-Probing Security) ===")
    corr1, n_wires1, leak1, _ = check_isw1(bad_paren=False, zero_r=False)
    p1 = (corr1 and len(leak1) == 0)
    print(f"  Correctness (32/32)={corr1}, Wires checked={n_wires1}, Leaking 1-probes={len(leak1)} -> PASS={p1}")
    if not p1:
        all_ok = False

    print("\n=== PART 2: Theorem 2 — 2nd-Order ISW 3-Share Masked AND (Exact 2-Probing Security) ===")
    t1 = time.time()
    corr2, n_wires2, n_pairs2, leak2 = check_isw2()
    p2 = (corr2 and len(leak2) == 0)
    print(f"  Correctness (512/512)={corr2}, Wires={n_wires2}, 2-probe pairs checked={n_pairs2}, Leaking 2-probes={len(leak2)} ({time.time()-t1:.2f}s) -> PASS={p2}")
    if not p2:
        all_ok = False

    print("\n=== PART 3: Three Negative Controls (NEGCTRL-1..3) ===")
    # NEGCTRL-1: ISW Parenthesization Bug (r ^ (a0*b1 ^ a1*b0)) leaks on 1 probe!
    corr_bp, _, leak_bp, _ = check_isw1(bad_paren=True, zero_r=False)
    nc1 = (corr_bp and len(leak_bp) == 1 and leak_bp[0][0] == "s1")
    print(f"  NEGCTRL-1 (ISW parenthesization bug leaks on 1 probe): leaking={[w for w, _ in leak_bp]} -> PASS={nc1}")
    if not nc1:
        all_ok = False

    # NEGCTRL-2: Zero-randomness (r=0) leaks on 1 probe!
    corr_zr, _, leak_zr, _ = check_isw1(bad_paren=False, zero_r=True)
    nc2 = (corr_zr and len(leak_zr) > 0)
    print(f"  NEGCTRL-2 (r=0 randomness omission leaks on 1 probe): leaking={[w for w, _ in leak_zr]} -> PASS={nc2}")
    if not nc2:
        all_ok = False

    # NEGCTRL-3: 2-probe (c0, c1) on 1st-order ISW recovers a & b deterministically!
    # Check c0 ^ c1 distribution differs between (a,b)=(0,0) and (1,1)
    h00 = [0, 0, 0, 0]
    h11 = [0, 0, 0, 0]
    for a0 in (0, 1):
        for b0 in (0, 1):
            for r in (0, 1):
                w00 = eval_isw1_wires(a0, a0, b0, b0, r)
                w11 = eval_isw1_wires(a0, 1 ^ a0, b0, 1 ^ b0, r)
                h00[(w00["c0"] << 1) | w00["c1"]] += 1
                h11[(w11["c0"] << 1) | w11["c1"]] += 1
    nc3 = (h00 != h11)
    print(f"  NEGCTRL-3 (2-probe (c0,c1) breaks 1st-order ISW): dist(0,0)={h00} != dist(1,1)={h11} -> PASS={nc3}")
    if not nc3:
        all_ok = False

    print(f"\nOVERALL STATUS: {'ALL_PASS' if all_ok else 'FAIL'} (total {time.time()-t0:.2f}s)")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
