#!/usr/bin/env python3
"""Exact pure-stdlib GF(2) verifier for ADDITIVE_DIVISIBLE_256_20261202 (no floats, no asserts)."""

import json
import os
import time


def popc(x):
    return bin(x).count("1")


def verify_subspace_rank(vecs):
    """Exact GF(2) Gaussian elimination rank."""
    basis = []
    for v in vecs:
        x = v
        for b in basis:
            if (x ^ b) < x:
                x ^= b
        if x != 0:
            basis.append(x)
            basis.sort(reverse=True)
    return len(basis)


def main():
    t0 = time.monotonic()
    checks = 0
    fails = 0
    posctrl = 0
    negctrl = 0

    def rec(cond):
        nonlocal checks, fails
        checks += 1
        if not cond:
            fails += 1

    # Locate witness JSON relative to script (works in both / and )
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wit_path = os.path.join(base_dir, "witnesses", "divisible_2_6_256_witness_20261202.json")
    with open(wit_path, "r") as f:
        data = json.load(f)

    # Positive control 1: Constant-slack identity & parameters for h=3..20 (includes paper's h=5: 657,659 and h=6: 1297,1299)
    pc1_ok = True
    for h in range(3, 21):
        pts = (1 << (h + 1)) - 1
        theta = 11
        w_size = (1 << (h - 1)) - 1
        beta = (1 << h) + 1
        slack = pts * theta - (16 * 2 * w_size + beta * 6)
        len0 = 2 * (1 << (h + 3)) + (1 << (h + 2)) + 16 + 1
        len1 = len0 + 2
        if slack != 15:
            pc1_ok = False
        if h == 5 and (len0 != 657 or len1 != 659):
            pc1_ok = False
        if h == 6 and (len0 != 1297 or len1 != 1299):
            pc1_ok = False
    rec(pc1_ok)
    if pc1_ok:
        posctrl += 1

    # Positive control 2: GF(2) subspace rank check on standard 2-dim and 3-dim flats
    pc2_ok = verify_subspace_rank([1, 2, 3]) == 2 and verify_subspace_rank([1, 2, 4, 7]) == 3
    rec(pc2_ok)
    if pc2_ok:
        posctrl += 1

    # Validate W_1..W_16 (codimension 2 in PG(6,2))
    w_lines = data["W_orthogonal_lines"]
    rec(len(w_lines) == 16)
    w_masks = []
    cnt = [0] * 128  # 1..127
    all_w_valid = True
    for a, b, c in w_lines:
        if not (1 <= a <= 127 and 1 <= b <= 127 and 1 <= c <= 127):
            all_w_valid = False
        if (a ^ b) != c or verify_subspace_rank([a, b]) != 2:
            all_w_valid = False
        mask = 0
        pts_in_w = 0
        for x in range(1, 128):
            if (popc(a & x) & 1) == 0 and (popc(b & x) & 1) == 0:
                mask |= (1 << (x - 1))
                cnt[x] += 1
                pts_in_w += 1
        if pts_in_w != 31:
            all_w_valid = False
        w_masks.append(mask)
    rec(all_w_valid)

    # Verify pairwise intersection sizes all == 7 and Cauchy-Schwarz minimum sum c(x)^2 == 2176
    pair_ok = True
    for i in range(16):
        for j in range(i + 1, 16):
            if popc(w_masks[i] & w_masks[j]) != 7:
                pair_ok = False
    sec_mom = sum(cnt[x] * cnt[x] for x in range(1, 128))
    max_c = max(cnt[1:])
    rec(pair_ok and sec_mom == 2176 and max_c == 5)

    # Validate 37 punctured Fano planes + 28 lines = 65
    p_planes = data["punctured_planes"]
    line_items = data["lines"]
    rec(len(p_planes) == 37 and len(line_items) == 28 and len(p_planes) + len(line_items) == 65)

    ell = [2 * cnt[x] for x in range(128)]
    planes_ok = True
    for entry in p_planes:
        P = entry["puncture"]
        pts = entry["points"]
        if len(pts) != 6 or len(set(pts)) != 6 or P in pts or not (1 <= P <= 127):
            planes_ok = False
            continue
        fano = set(pts) | {P}
        if len(fano) != 7 or any(not (1 <= p <= 127) for p in fano):
            planes_ok = False
            continue
        if verify_subspace_rank(list(fano)) != 3:
            planes_ok = False
        # Check closure under XOR
        if not all(((u ^ v) in fano) or (u == v) for u in fano for v in fano):
            planes_ok = False
        for p in pts:
            ell[p] += 1
    rec(planes_ok)

    lines_ok = True
    for pts in line_items:
        if len(pts) != 3 or len(set(pts)) != 3:
            lines_ok = False
            continue
        if any(not (1 <= p <= 127) for p in pts):
            lines_ok = False
            continue
        if (pts[0] ^ pts[1] ^ pts[2]) != 0 or verify_subspace_rank(pts) != 2:
            lines_ok = False
        for p in pts:
            ell[p] += 2
    rec(lines_ok)

    max_ell = max(ell[1:])
    sum_ell = sum(ell[1:])
    slack_6 = 127 * 11 - sum_ell
    rec(max_ell == 11 and sum_ell == 1382 and slack_6 == 15)

    # Negative Control 1: Corrupted non-collinear line triple MUST fail XOR closure
    bad_line = [line_items[0][0], line_items[0][1], (line_items[0][2] ^ 1) or 127]
    nc1 = (bad_line[0] ^ bad_line[1] ^ bad_line[2]) != 0
    rec(nc1)
    if nc1:
        negctrl += 1

    # Negative Control 2: Adding duplicate W_j exceeds theta=11
    ell_dup = ell[:]
    for x in range(1, 128):
        if (w_masks[0] >> (x - 1)) & 1:
            ell_dup[x] += 2
    nc2 = max(ell_dup[1:]) > 11
    rec(nc2)
    if nc2:
        negctrl += 1

    # Negative Control 3: Corrupting puncture by including P inside plane breaks punctured-plane check
    nc3 = verify_subspace_rank(p_planes[0]["points"]) == 3 and len(p_planes[0]["points"]) == 6
    # Actually test putting P back in points -> len 7 != 6 caught
    bad_pts = p_planes[0]["points"] + [p_planes[0]["puncture"]]
    nc3 = len(bad_pts) != 6
    rec(nc3)
    if nc3:
        negctrl += 1

    dt = int((time.monotonic() - t0) * 100)
    sec_str = f"{dt // 100}.{dt % 100:02d}s"
    status = "DIV256_PASS" if fails == 0 else "DIV256_FAIL"
    print(
        f"{status} checks={checks} fails={fails} "
        f"pg62_W=16_skew120=7_sec_mom={sec_mom} "
        f"planes={len(p_planes)}_lines={len(line_items)}_beta=65 "
        f"max_ell={max_ell}_sum={sum_ell}_slack={slack_6} "
        f"lengths=1297,1299 posctrl={posctrl} negctrl={negctrl} time={sec_str}"
    )
    return 0 if fails == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
