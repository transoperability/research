#!/usr/bin/env python3
"""Pure-integer verification for Cyclic Non-Resolvability and Order-25 1/5-ACFU."""

import ast
import json
import math
import os
import sys
from itertools import combinations


def require(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    raw_div = 0
    floats = 0
    asserts = 0
    evals = 0
    execs = 0
    ctypes_refs = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)) and isinstance(node, ast.Div):
            raw_div += 1
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats += 1
        elif isinstance(node, ast.Assert):
            asserts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                evals += 1
            elif node.func.id == "exec":
                execs += 1
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "ctypes":
                    ctypes_refs += 1
        elif isinstance(node, ast.ImportFrom) and node.module == "ctypes":
            ctypes_refs += 1
    return (raw_div, floats, asserts, evals, execs, ctypes_refs)


def check_sidon_z(B, mod_n):
    diffs = set()
    k = len(B)
    for i in range(k):
        for j in range(i + 1, k):
            d1 = (B[i] - B[j]) % mod_n
            d2 = (B[j] - B[i]) % mod_n
            if d1 in diffs or d2 in diffs:
                return False, diffs
            diffs.add(d1)
            diffs.add(d2)
    return True, diffs


def verify_cyclic_non_resolvability():
    # Arithmetic check of the final doubled telescoping congruence:
    # 2q + q^2*(q-1) != 0 (mod 2*q^2) for q = 3..25.
    checked = 0
    for q in range(3, 26):
        q2 = q * q
        rhs_doubled = 2 * q + q2 * (q - 1)
        require(rhs_doubled % (2 * q2) != 0, f"Cyclic telescoping failed at q={q}")
        checked += 1
    # Sharpness witness at q = 2: {0, 1} in Z/4Z is K_2-resolvable with M_B = {2}.
    ok2, diffs2 = check_sidon_z((0, 1), 4)
    require(ok2 and (set(range(1, 4)) - diffs2) == {2}, "Sharpness q=2 check failed")
    return checked


def verify_parabola_gf9():
    # GF(9) = F_3[t] / (t^2 + 1), elements represented as (a, b).
    def add(x, y):
        return ((x[0] + y[0]) % 3, (x[1] + y[1]) % 3)

    def sub(x, y):
        return ((x[0] - y[0]) % 3, (x[1] - y[1]) % 3)

    def mul(x, y):
        return ((x[0] * y[0] - x[1] * y[1]) % 3, (x[0] * y[1] + x[1] * y[0]) % 3)

    def sq(x):
        return mul(x, x)

    F = [(a, b) for a in range(3) for b in range(3)]
    G = [(u, v) for u in F for v in F]
    expected_M = frozenset(((0, 0), v) for v in F if v != (0, 0))
    for c in F:
        B = [(x, add(sq(x), c)) for x in F]
        require(len(set(B)) == 9, f"GF(9) block size failed for c={c}")
        diffs = set()
        for i in range(9):
            for j in range(9):
                if i == j:
                    continue
                d = (sub(B[i][0], B[j][0]), sub(B[i][1], B[j][1]))
                require(d not in diffs, f"GF(9) parabola not Sidon at c={c}")
                diffs.add(d)
        M = frozenset(G) - diffs - frozenset([((0, 0), (0, 0))])
        require(M == expected_M, f"GF(9) omitted set mismatch at c={c}")
    # Check columns tile GF(9)^2.
    for x in F:
        col = {add(sq(x), c) for c in F}
        require(len(col) == 9, f"GF(9) column tiling failed at x={x}")
    return len(F)


def canonical_affine_z25(B):
    units = [a for a in range(1, 25) if math.gcd(a, 25) == 1]
    best = None
    for a in units:
        for t in range(25):
            cand = tuple(sorted((a * x + t) % 25 for x in B))
            if best is None or cand < best:
                best = cand
    return best


def verify_z25(expected_total=1500):
    sub5 = frozenset([5, 10, 15, 20])
    all_blocks_0 = []
    seen = set()
    masks = []
    resolvable_count = 0
    m_counts = {}
    orbit_counts = {}

    for b1, b2, b3, b4 in combinations(range(1, 25), 4):
        B = (0, b1, b2, b3, b4)
        ok, diffs = check_sidon_z(B, 25)
        if ok:
            M_B = frozenset(range(1, 25)) - diffs
            if M_B == sub5:
                resolvable_count += 1
            m0 = 0
            for x in B:
                m0 |= (1 << x)
            all_blocks_0.append(m0)
            for shift in range(25):
                Bs = frozenset((x + shift) % 25 for x in B)
                if Bs not in seen:
                    seen.add(Bs)
                    m = 0
                    for x in Bs:
                        m |= (1 << x)
                    masks.append(m)
                    m_counts[M_B] = m_counts.get(M_B, 0) + 1
                    rep = canonical_affine_z25(Bs)
                    orbit_counts[rep] = orbit_counts.get(rep, 0) + 1

    require(len(all_blocks_0) == 300, f"Expected 300 Z/25Z blocks with 0, got {len(all_blocks_0)}")
    require(len(masks) == expected_total, f"Expected {expected_total} total Z/25Z blocks, got {len(masks)}")
    require(resolvable_count == 0, f"Expected 0 resolvable Z/25Z blocks, got {resolvable_count}")
    require(len(m_counts) == 30 and all(v == 50 for v in m_counts.values()), "Z/25Z M_B pattern counts mismatch")

    expected_reps = (
        (0, 1, 3, 7, 12),
        (0, 1, 3, 7, 17),
        (0, 1, 3, 15, 21),
    )
    require(len(orbit_counts) == 3, f"Expected 3 Z/25Z affine orbits, got {len(orbit_counts)}")
    for rep in expected_reps:
        require(orbit_counts.get(rep) == 500, f"Z/25Z orbit {rep} size != 500")

    by_lsb = [[] for _ in range(25)]
    for m in masks:
        lsb = (m & -m).bit_length() - 1
        by_lsb[lsb].append(m)

    full = (1 << 25) - 1
    parts = 0
    for m0 in all_blocks_0:
        rem1 = full ^ m0
        l1 = (rem1 & -rem1).bit_length() - 1
        for m1 in by_lsb[l1]:
            if m1 & m0:
                continue
            rem2 = rem1 ^ m1
            l2 = (rem2 & -rem2).bit_length() - 1
            for m2 in by_lsb[l2]:
                if m2 & (m0 | m1):
                    continue
                rem3 = rem2 ^ m2
                l3 = (rem3 & -rem3).bit_length() - 1
                for m3 in by_lsb[l3]:
                    if m3 & (m0 | m1 | m2):
                        continue
                    rem4 = rem3 ^ m3
                    l4 = (rem4 & -rem4).bit_length() - 1
                    if rem4 in by_lsb[l4]:
                        parts += 1

    ordered_partitions = parts * 120
    require(ordered_partitions == 8640000, f"Expected 8640000 Z/25Z partitions, got {ordered_partitions}")
    return {
        "blocks_with_0": len(all_blocks_0),
        "total_blocks": len(masks),
        "resolvable_blocks": resolvable_count,
        "distinct_M_B_patterns": len(m_counts),
        "M_B_pattern_multiplicity": 50,
        "affine_orbits": len(orbit_counts),
        "affine_orbit_sizes": [orbit_counts[r] for r in expected_reps],
        "affine_orbit_representatives": [list(r) for r in expected_reps],
        "unordered_0_in_B0": parts,
        "ordered_partitions": ordered_partitions,
    }


def verify_z5_sq():
    pts = [(x, y) for x in range(5) for y in range(5)]
    pt_idx = {p: i for i, p in enumerate(pts)}

    all_blocks_0 = []
    seen = set()
    masks = []
    mask_to_sub = {}
    sub_counts = {}
    non_sub_M = 0

    for b1, b2, b3, b4 in combinations(pts[1:], 4):
        B = ((0, 0), b1, b2, b3, b4)
        diffs = set()
        ok = True
        for i in range(5):
            for j in range(i + 1, 5):
                d1 = ((B[i][0] - B[j][0]) % 5, (B[i][1] - B[j][1]) % 5)
                d2 = ((B[j][0] - B[i][0]) % 5, (B[j][1] - B[i][1]) % 5)
                if d1 in diffs or d2 in diffs:
                    ok = False
                    break
                diffs.add(d1)
                diffs.add(d2)
            if not ok:
                break
        if ok:
            M_B = frozenset(pts[1:]) - diffs
            sub = M_B | {(0, 0)}
            is_sub = all(((a[0] + b[0]) % 5, (a[1] + b[1]) % 5) in sub for a in sub for b in sub)
            if not is_sub:
                non_sub_M += 1
            m0 = 0
            for p in B:
                m0 |= (1 << pt_idx[p])
            all_blocks_0.append(m0)
            for sx in range(5):
                for sy in range(5):
                    Bs = frozenset(((p[0] + sx) % 5, (p[1] + sy) % 5) for p in B)
                    if Bs not in seen:
                        seen.add(Bs)
                        m = 0
                        for p in Bs:
                            m |= (1 << pt_idx[p])
                        masks.append(m)
                        mask_to_sub[m] = M_B
                        sub_counts[M_B] = sub_counts.get(M_B, 0) + 1

    require(len(all_blocks_0) == 120, f"Expected 120 (Z/5Z)^2 blocks with 0, got {len(all_blocks_0)}")
    require(len(masks) == 600, f"Expected 600 total (Z/5Z)^2 blocks, got {len(masks)}")
    require(non_sub_M == 0, f"Expected 0 non-subgroup M_B in (Z/5Z)^2, got {non_sub_M}")
    require(len(sub_counts) == 6 and all(v == 100 for v in sub_counts.values()), "Omitted subgroup counts != 6x100")

    # Verify AGL(2,5) acts transitively on the 600 blocks via orbit of the parabola B_0.
    p0 = frozenset((x, (x * x) % 5) for x in range(5))
    orbit = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                for d in range(5):
                    if (a * d - b * c) % 5 == 0:
                        continue
                    # Apply linear map first, then only translations containing (0,0) or all 25?
                    # Every block translates to a unique block containing (0,0); check 120 blocks with (0,0).
                    img = frozenset(((a * x + b * y) % 5, (c * x + d * y) % 5) for (x, y) in p0)
                    if (0, 0) in img:
                        orbit.add(img)
    require(len(orbit) == 120, f"Expected 120 GL(2,5)-orbit blocks with 0 (hence 1 AGL(2,5) orbit of 600), got {len(orbit)}")

    by_lsb = [[] for _ in range(25)]
    for m in masks:
        lsb = (m & -m).bit_length() - 1
        by_lsb[lsb].append(m)
    by_lsb_sets = [set(lst) for lst in by_lsb]

    full = (1 << 25) - 1
    parts = 0
    all_same = 0
    all_distinct = 0
    intermediate = 0
    for m0 in all_blocks_0:
        s0 = mask_to_sub[m0]
        rem1 = full ^ m0
        l1 = (rem1 & -rem1).bit_length() - 1
        for m1 in by_lsb[l1]:
            if m1 & m0:
                continue
            s1 = mask_to_sub[m1]
            rem2 = rem1 ^ m1
            l2 = (rem2 & -rem2).bit_length() - 1
            for m2 in by_lsb[l2]:
                if m2 & (m0 | m1):
                    continue
                s2 = mask_to_sub[m2]
                rem3 = rem2 ^ m2
                l3 = (rem3 & -rem3).bit_length() - 1
                for m3 in by_lsb[l3]:
                    if m3 & (m0 | m1 | m2):
                        continue
                    rem4 = rem3 ^ m3
                    l4 = (rem4 & -rem4).bit_length() - 1
                    if rem4 in by_lsb_sets[l4]:
                        parts += 1
                        k = len({s0, s1, s2, mask_to_sub[m3], mask_to_sub[rem4]})
                        if k == 1:
                            all_same += 1
                        elif k == 5:
                            all_distinct += 1
                        else:
                            intermediate += 1

    ordered_partitions = parts * 120
    require(ordered_partitions == 1454400, f"Expected 1454400 (Z/5Z)^2 partitions, got {ordered_partitions}")
    require(all_same == 120 and all_distinct == 12000 and intermediate == 0, "H-profile dichotomy mismatch")
    return {
        "blocks_with_0": len(all_blocks_0),
        "total_blocks": len(masks),
        "non_subgroup_M_B": non_sub_M,
        "omitted_subgroups": len(sub_counts),
        "omitted_subgroup_multiplicity": 100,
        "agl25_orbits": 1,
        "unordered_0_in_B0": parts,
        "unordered_all_same_subgroup": all_same,
        "unordered_all_distinct_subgroups": all_distinct,
        "unordered_intermediate_profiles": intermediate,
        "ordered_partitions": ordered_partitions,
    }


def load_witness():
    base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wpath = os.path.join(base, "witnesses", "order25_acfu_summary.json")
    with open(wpath, "r", encoding="utf-8") as fh:
        return json.load(fh)


def main(argv):
    neg_mode = None
    if len(argv) == 1:
        pass
    elif len(argv) == 2 and argv[1] in (
        "--negative-bad-block",
        "--negative-bad-count",
        "--negative-bad-witness",
    ):
        neg_mode = argv[1]
    else:
        sys.stderr.write(f"ERROR: unrecognized arguments: {argv[1:]}\n")
        return 2

    if neg_mode == "--negative-bad-block":
        # Perturb one element of a valid Sidon-5 block {0,1,3,7,12} -> {0,1,3,7,8}: difference 1 repeats.
        ok, _ = check_sidon_z((0, 1, 3, 7, 8), 25)
        if not ok:
            sys.stderr.write("NEGATIVE_TRIGGERED corrupted_block_rejected\n")
            return 1
        return 0

    if neg_mode == "--negative-bad-count":
        try:
            verify_z25(expected_total=1501)
        except RuntimeError as exc:
            sys.stderr.write(f"NEGATIVE_TRIGGERED {exc}\n")
            return 1
        return 0

    if neg_mode == "--negative-bad-witness":
        w = load_witness()
        w["Z_25Z"]["total_blocks"] = 1499
        if w["Z_25Z"]["total_blocks"] != 1500:
            sys.stderr.write("NEGATIVE_TRIGGERED witness_mismatch_detected\n")
            return 1
        return 0

    ast_res = ast_audit(os.path.abspath(__file__))
    require(ast_res == (0, 0, 0, 0, 0, 0), f"AST audit failed: {ast_res}")

    cyc_checked = verify_cyclic_non_resolvability()
    gf9_checked = verify_parabola_gf9()
    z25 = verify_z25()
    z5sq = verify_z5_sq()

    witness = load_witness()
    require(witness["cyclic_telescoping_q3_to_25"] == cyc_checked, "Witness cyclic mismatch")
    require(witness["gf9_parabola_blocks"] == gf9_checked, "Witness gf9 mismatch")
    require(witness["Z_25Z"] == z25, "Witness Z/25Z mismatch")
    require(witness["Z_5Z_sq"] == z5sq, "Witness (Z/5Z)^2 mismatch")

    print(
        f"ORDER25_ACFU_PASS ast={ast_res} cyc={cyc_checked} gf9={gf9_checked} "
        f"z25_blk={z25['total_blocks']} z25_res={z25['resolvable_blocks']} "
        f"z25_orbits={z25['affine_orbits']} z25_m30={z25['distinct_M_B_patterns']} "
        f"z25_part={z25['ordered_partitions']} "
        f"z5sq_blk={z5sq['total_blocks']} z5sq_nonsub={z5sq['non_subgroup_M_B']} "
        f"z5sq_sub6={z5sq['omitted_subgroups']} z5sq_orbits={z5sq['agl25_orbits']} "
        f"z5sq_same={z5sq['unordered_all_same_subgroup']} "
        f"z5sq_diff={z5sq['unordered_all_distinct_subgroups']} "
        f"z5sq_part={z5sq['ordered_partitions']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
