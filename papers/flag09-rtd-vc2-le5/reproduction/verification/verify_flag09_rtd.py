"""Unified exact-integer zero-float verifier for Recursive teaching in VC dimension two (Version 1.0.1).

Pure standard library (itertools, collections only). Exact integer arithmetic.
Zero floating-point literals, zero assert-based checks (all checks raise
ValueError so behaviour is identical under python3 -I -B and -I -B -O).

Checks performed:
  1. Explicit 3-coordinate even-parity class {0,3,5,6}:
     |C|=4, VCD=2, P3=4, TS_min=2, RTD=2.
  2. Explicit 5-coordinate Warmuth class {0,1,11,12,15,18,21,23,26,28}:
     |C|=10, VCD=2, P3=7, TS_min=3, RTD=3.
  3. Exhaustive n=3 (3,6)-class bound: all 2^8 - 1 = 255 nonempty subsets of
     {0,1}^3 with P3 <= 6 satisfy TS_min <= 2 and RTD <= 2.
  4. Lemma 2 parity collapse on a 000-missing pair-shattered triple:
     exhaustive enumeration over all 24^3 = 13,824 bijective pair colourings.
     - With side-projection condition: 24 surviving, 0 violations,
       1 distinct trace {(0,0,1), (0,1,0), (1,0,0), (1,1,1)}.
     - Without side-projection condition: 2,880 surviving, 2,640 maximal-trace violations,
       9 distinct traces.
  5. Three negative controls confirming rejection of tampered inputs:
     - Removing row 28 from Warmuth's class lowers TS_min from 3 to 2.
     - Adding rows {1,2,4} to the 3-coord even-parity class raises P3 to 7.
     - Missing-triple mismatch (001 instead of 000) in Lemma 2 fails the
       canonical parity-collapse check.
"""

import collections
import itertools


def proj_patterns(rows, coords):
    pats = set()
    for r in rows:
        p = 0
        for idx, c in enumerate(coords):
            p |= ((r >> c) & 1) << idx
        pats.add(p)
    return pats


def max_proj_size(rows, n, k):
    best = 0
    for coords in itertools.combinations(range(n), k):
        sz = len(proj_patterns(rows, coords))
        if sz > best:
            best = sz
    return best


def vc_dim(rows, n):
    if not rows:
        return -1
    d = 0
    for k in range(1, n + 1):
        if max_proj_size(rows, n, k) == (1 << k):
            d = k
        else:
            break
    return d


def ts_min(rows, n):
    """Exact minimum teaching-set size over rows in a nonempty class."""
    if not rows:
        raise ValueError("ts_min requires nonempty class")
    if len(rows) == 1:
        return 0
    for k in range(1, n + 1):
        for coords in itertools.combinations(range(n), k):
            counts = collections.Counter()
            for r in rows:
                p = 0
                for idx, c in enumerate(coords):
                    p |= ((r >> c) & 1) << idx
                counts[p] += 1
            if 1 in counts.values():
                return k
    return n


def rtd_exact(rows, n):
    """Exact RTD(C) = max_{empty != D <= C} TS_min(D) for small classes."""
    row_list = list(rows)
    m = len(row_list)
    if m == 0:
        return 0
    best = 0
    for mask in range(1, 1 << m):
        sub = [row_list[i] for i in range(m) if (mask >> i) & 1]
        val = ts_min(sub, n)
        if val > best:
            best = val
    return best


def verify_warmuth_and_parity():
    # 1. 3-coordinate even-parity class
    p3 = [0, 3, 5, 6]
    p3_vcd = vc_dim(p3, 3)
    p3_max3 = max_proj_size(p3, 3, 3)
    p3_ts = ts_min(p3, 3)
    p3_rtd = rtd_exact(p3, 3)
    if (len(p3), p3_vcd, p3_max3, p3_ts, p3_rtd) != (4, 2, 4, 2, 2):
        raise ValueError(
            "3-coord parity mismatch: "
            f"{(len(p3), p3_vcd, p3_max3, p3_ts, p3_rtd)}"
        )

    # 2. Warmuth's 5-coordinate, 10-row class (coord 1 = LSB)
    w = [0, 1, 11, 12, 15, 18, 21, 23, 26, 28]
    if len(set(w)) != 10:
        raise ValueError("Warmuth rows not distinct")
    w_vcd = vc_dim(w, 5)
    w_max3 = max_proj_size(w, 5, 3)
    w_ts = ts_min(w, 5)
    w_rtd = rtd_exact(w, 5)
    if (w_vcd, w_max3, w_ts, w_rtd) != (2, 7, 3, 3):
        raise ValueError(
            f"Warmuth mismatch: {(w_vcd, w_max3, w_ts, w_rtd)}"
        )

    # Confirm explicit isolating set {0, 1, 2} (coords 1,2,3) isolates row 0
    if sum(1 for r in w if (r & 7) == 0) != 1:
        raise ValueError("Coords {1,2,3} do not isolate row 0 in Warmuth class")

    return (
        f"witness_n3=(|C|=4,VCD=2,P3=4,TS={p3_ts},RTD={p3_rtd}) "
        f"witness_warmuth=(|C|=10,VCD={w_vcd},P3={w_max3},TS={w_ts},RTD={w_rtd})"
    )


def verify_exhaustive_n3_36():
    """Check all 256 subsets of {0,1}^3 with P3 <= 6 satisfy TS_min <= 2."""
    checked_36 = 0
    max_ts = 0
    for mask in range(1, 1 << 8):
        sub = [r for r in range(8) if (mask >> r) & 1]
        if len(sub) <= 6:
            checked_36 += 1
            t = ts_min(sub, 3)
            if t > max_ts:
                max_ts = t
            if t > 2:
                raise ValueError(f"n=3 (3,6) counterexample: {sub} has TS_min={t}")
    # Also confirm total nonempty subsets = 255, and |C| <= 6 gives sum C(8,k)
    expected_36 = 255 - 8 - 1  # subtract sizes 7 and 8
    if checked_36 != expected_36 or max_ts != 2:
        raise ValueError(
            f"n=3 exhaustive mismatch: checked={checked_36}, max_ts={max_ts}"
        )
    return f"exhaustive_n3_36={checked_36}/{expected_36} max_ts={max_ts}"


def parity_collapse_enum(require_side_proj, missing_triple=(0, 0, 0)):
    """Exhaustive enumeration over all 24^3 = 13,824 pair colourings."""
    pairs = ((0, 1), (0, 2), (1, 2))
    pats = ((0, 0), (0, 1), (1, 0), (1, 1))
    all_triples = tuple(
        t for t in itertools.product((0, 1), repeat=3) if t != missing_triple
    )
    perms = tuple(itertools.permutations((1, 2, 3, 4)))

    assignments = 0
    surviving = 0
    violations = 0
    traces = set()

    for c0 in perms:
        m0 = {pats[i]: c0[i] for i in range(4)}
        for c1 in perms:
            m1 = {pats[i]: c1[i] for i in range(4)}
            for c2 in perms:
                m2 = {pats[i]: c2[i] for i in range(4)}
                assignments += 1
                maps = (m0, m1, m2)

                # Side projection condition (2) of Lemma 2:
                # for every colour i and every pair, each of the 3 patterns
                # of colour != i has a witness in {0,1}^3 \ {missing} avoiding i.
                if require_side_proj:
                    ok_side = True
                    for col_avoid in (1, 2, 3, 4):
                        for p_idx in range(3):
                            i_a, i_b = pairs[p_idx]
                            mp = maps[p_idx]
                            for pat in pats:
                                if mp[pat] == col_avoid:
                                    continue
                                found = False
                                for t in all_triples:
                                    if (t[i_a], t[i_b]) != pat:
                                        continue
                                    cols = (
                                        m0[(t[0], t[1])],
                                        m1[(t[0], t[2])],
                                        m2[(t[1], t[2])],
                                    )
                                    if col_avoid not in cols:
                                        found = True
                                        break
                                if not found:
                                    ok_side = False
                                    break
                            if not ok_side:
                                break
                        if not ok_side:
                            break
                    if not ok_side:
                        continue

                # Condition (1): triples using at most 2 distinct colours
                tau = []
                for t in all_triples:
                    cols = (
                        m0[(t[0], t[1])],
                        m1[(t[0], t[2])],
                        m2[(t[1], t[2])],
                    )
                    if len(set(cols)) <= 2:
                        tau.append(t)

                # Check that tau shatters all three coordinate pairs
                shatters_all = True
                for p_idx in range(3):
                    i_a, i_b = pairs[p_idx]
                    seen = {(t[i_a], t[i_b]) for t in tau}
                    if len(seen) < 4:
                        shatters_all = False
                        break
                if not shatters_all:
                    continue

                surviving += 1
                tau_f = frozenset(tau)
                traces.add(tau_f)
                # Violation: any coordinate fixed leaves > 2 patterns on remaining pair
                violated = False
                for fix in range(3):
                    rem = [j for j in range(3) if j != fix]
                    for val in (0, 1):
                        sub = {(t[rem[0]], t[rem[1]]) for t in tau if t[fix] == val}
                        if len(sub) > 2:
                            violated = True
                            break
                    if violated:
                        break
                if violated:
                    violations += 1

    return assignments, surviving, violations, traces


def verify_parity_collapse():
    target = frozenset(((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)))
    a1, s1, v1, tr1 = parity_collapse_enum(True, (0, 0, 0))
    if (a1, s1, v1, len(tr1)) != (13824, 24, 0, 1) or next(iter(tr1)) != target:
        raise ValueError(
            f"Parity collapse with side-proj mismatch: {(a1, s1, v1, len(tr1))}"
        )

    a2, s2, v2, tr2 = parity_collapse_enum(False, (0, 0, 0))
    if (a2, s2, v2, len(tr2)) != (13824, 2880, 2640, 9):
        raise ValueError(
            f"Control without side-proj mismatch: {(a2, s2, v2, len(tr2))}"
        )
    return (
        f"parity_side_on=(assignments={a1},surviving={s1},violations={v1},traces=1) "
        f"parity_side_off=(assignments={a2},surviving={s2},violations={v2},traces={len(tr2)})"
    )


def verify_negative_controls():
    rejected = 0

    # Negative control 1: drop row 28 from Warmuth's class -> TS_min drops to 2
    w_tampered = [0, 1, 11, 12, 15, 18, 21, 23, 26]
    if ts_min(w_tampered, 5) < 3:
        rejected += 1
    else:
        raise ValueError("Negative control 1 failed to detect TS_min drop")

    # Negative control 2: add rows {1,2,4} to 3-coord even parity -> P3 jumps to 7
    p3_tampered = [0, 1, 2, 3, 4, 5, 6]
    if max_proj_size(p3_tampered, 3, 3) > 6:
        rejected += 1
    else:
        raise ValueError("Negative control 2 failed to detect P3 violation")

    # Negative control 3: wrong missing triple (0,0,1) does not yield canonical
    # odd-weight trace {(0,0,1),(0,1,0),(1,0,0),(1,1,1)}
    target = frozenset(((0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 1)))
    _, _, _, tr_bad = parity_collapse_enum(True, (0, 0, 1))
    if len(tr_bad) == 1 and next(iter(tr_bad)) != target:
        rejected += 1
    else:
        raise ValueError("Negative control 3 failed to detect missing-triple shift")

    if rejected != 3:
        raise ValueError(f"Expected 3/3 negative controls rejected, got {rejected}")
    return f"negative controls {rejected}/3"


def main():
    r1 = verify_warmuth_and_parity()
    r2 = verify_exhaustive_n3_36()
    r3 = verify_parity_collapse()
    r4 = verify_negative_controls()
    print(f"FLAG09_VERIFY_OK {r1} {r2} {r3} {r4}")


if __name__ == "__main__":
    main()
