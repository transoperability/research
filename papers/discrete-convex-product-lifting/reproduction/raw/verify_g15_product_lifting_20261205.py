#!/usr/bin/env python3
"""Replay the two lifted G15 witnesses with integer arithmetic.

Load the original witness tables from INTAKE at the project root. Check the
shared-face obstruction for both f12 lifts and all half-grid pairs for g125.
"""
import itertools
import json
from pathlib import Path
import time


def is_d_convex_on_cube(table, dim, mask):
    """Check reflected submodularity on {0,1}^dim with mask bitmask."""
    # Reflect coordinates in mask: x' = x ^ mask
    # Reflected submodularity: f(u) + f(v) >= f(u &_r v) + f(u |_r v)
    # Equivalently, g(y) = f(y ^ mask) is submodular on {0,1}^dim
    g = [table[y ^ mask] for y in range(1 << dim)]
    for u in range(1 << dim):
        for v in range(u + 1, 1 << dim):
            gu, gv = g[u], g[v]
            if gu is None or gv is None:
                continue
            gm = g[u & v]
            gj = g[u | v]
            if gm is None or gj is None:
                return False
            if gm + gj > gu + gv:
                return False
    return True


def rounded_pair(total):
    """Return the half-grid and integer roundings, in doubled coordinates."""
    lower, quarter = divmod(total, 2)
    if not quarter:
        return lower, lower
    upper = lower + 1
    return (lower, upper) if lower % 2 else (upper, lower)


def first_uj_violation(values):
    for first, second in itertools.combinations(values, 2):
        half, integer = zip(*(rounded_pair(a + b) for a, b in zip(first, second)))
        if half not in values or integer not in values:
            return first, second
        if values[first] + values[second] < values[half] + values[integer]:
            return first, second
    return None


def main():
    t0 = time.monotonic_ns()
    wpath = Path(__file__).resolve().parent.parent / "witnesses" / "l_extendable_witnesses.json"
    data = json.loads(wpath.read_text())

    # 1) Load f12 (12 points on {0,1}^2 x {0,1,2})
    f12 = {}
    for k_str, val in data["f12_2cube_box_separation_2B"]["values"].items():
        pt = tuple(int(c) for c in k_str.split(","))
        f12[pt] = int(val)
    if len(f12) != 12:
        raise SystemExit(f"Expected 12 points for f12, got {len(f12)}")

    expected_f12 = set(itertools.product(range(2), range(2), range(3)))
    if set(f12) != expected_f12:
        raise SystemExit('f12 domain is not the expected box')

    # Lift f12 -> F24 on {0,1}^2 x {0,1,2} x {0,1} (4D, 24 points) and F48 (5D, 48 points)
    for d, expected_pts in ((1, 24), (2, 48)):
        F = {}
        for pt, val in f12.items():
            for y in itertools.product((0, 1), repeat=d):
                F[pt + y] = val
        if len(F) != expected_pts:
            raise SystemExit(f"Unexpected lifted size: {len(F)}")
        dim = 3 + d
        # Both full unit cubes admit reflections, but their shared square requires
        # opposite parities in dimensions zero and one.
        face_parities = []
        for z2 in (0, 1):
            table = []
            for bits in range(1 << dim):
                pt = tuple((bits >> i) & 1 for i in range(dim))
                pt = (pt[0], pt[1], pt[2] + z2) + pt[3:]
                table.append(F[pt])
            masks = [mask for mask in range(1 << dim) if is_d_convex_on_cube(table, dim, mask)]
            face_parities.append({(mask & 1) ^ ((mask >> 1) & 1) for mask in masks})
        if face_parities != [{1}, {0}]:
            raise SystemExit(f"Unexpected shared-face parities at d={d}: {face_parities}")

    # 2) Load g125 (125 half-grid points on [0,2]^3 in doubled coords 0..4)
    g125 = {}
    for k_str, val in data["g125_halfgrid_separation_2A"]["values"].items():
        pt = tuple(int(c) for c in k_str.split(","))
        g125[pt] = int(val)
    if len(g125) != 125:
        raise SystemExit(f"Expected 125 points for g125, got {len(g125)}")

    if set(g125) != set(itertools.product(range(5), repeat=3)):
        raise SystemExit("g125 domain is not the expected half-grid box")

    G375 = {pt + (y,): value for pt, value in g125.items() for y in range(3)}
    if len(G375) != 375:
        raise SystemExit("Unexpected lifted g125 domain size")
    violation = first_uj_violation(G375)
    if violation is not None:
        raise SystemExit(f"Lifted g125 failed half-UJ at {violation}")
    # The integer origin cube must fail under each of its 16 reflections.
    cube4 = []
    for bits in range(16):
        pt = tuple(2 * ((bits >> i) & 1) for i in range(4))
        cube4.append(G375.get(pt))
    if any(is_d_convex_on_cube(cube4, 4, m) for m in range(16)):
        raise SystemExit("Lifted g125 unexpectedly D-convex on cube (0,0,0,0)")

    # 3) Negative control: adding non-separable +10 bump on (0,0,0,0) breaks per-cube D-convexity of f12 lift
    F24_bad = {}
    for pt, val in f12.items():
        for y in (0, 1):
            F24_bad[pt + (y,)] = val
    F24_bad[(0, 0, 0, 0)] += 10
    bad_table = [F24_bad.get(tuple((bits >> i) & 1 for i in range(4))) for bits in range(16)]
    if any(is_d_convex_on_cube(bad_table, 4, m) for m in range(16)):
        raise SystemExit("NEGCTRL failed: bumped F24_bad remained D-convex")

    bad_uj = G375.copy()
    bad_uj[(1, 0, 0, 0)] += 100
    if first_uj_violation(bad_uj) is None:
        raise SystemExit("NEGCTRL failed: perturbed g125 retained half-UJ")

    pair_count = len(G375) * (len(G375) - 1) // 2
    ms = (time.monotonic_ns() - t0) // 1_000_000
    print(
        f"VERIFIED_G15_PRODUCT_LIFTING f12_4d=24pts f12_5d=48pts "
        f"shared_face_parities=PASS g125_4d={len(G375)}pts "
        f"half_uj_pairs={pair_count} origin_cube=16/16_fail "
        f"negative_controls=2/2 elapsed={ms}ms"
    )


if __name__ == "__main__":
    main()
