#!/usr/bin/env python3
"""
Standalone pure-stdlib (-O immune) verifier for the Mondrian M67 defect census:
Mondrian Art Problem M(67) (ARS-mondrian-m67 / OEIS A276523).

Checks:
1. Parses and pixel-verifies OEIS A276523_2.txt grids for n=66..70:
   contiguous rectangles, 0 overlap, 100% [0, n)^2 cover, pairwise
   non-congruence (including rotation), exact reported defect a(n).
2. Independent pure-Python arbitrary-precision subset-sum DP for:
   - n=67, max_def=15 -> exact 64 windows, A_band=[165..1120], total=93,349 (<< 10^8 card gate),
   - n=66, max_def=13 -> total=30,099,
   - n=68, max_def=15 -> total=350,155.
   Also reports exact recipe count broken down by rectangle count k.
3. Verifies POSCTRL exact optimal tilings for n=8 (M=6), n=9 (M=6), n=10 (M=8).
4. Verifies 3 strict NEGCTRL rejections on a(67)<=16:
   - congruent (rotated duplicate) rectangle tamper,
   - 1-cell overlap tamper,
   - defect-bound violation.
"""
import os
import re
import sys
from typing import Dict, List, Tuple


def verify_rects(n: int, rects: List[Tuple[int, int, int, int]]) -> Tuple[bool, str, int]:
    """rects = [(x, y, w, h), ...]"""
    if len(rects) < 2:
        return False, "fewer than 2 rectangles", -1
    grid = bytearray(n * n)
    shapes = set()
    areas = []
    for idx, (x, y, w, h) in enumerate(rects):
        if w <= 0 or h <= 0 or x < 0 or y < 0 or x + w > n or y + h > n:
            return False, f"out-of-bounds rect {idx}: {(x, y, w, h)} for n={n}", -1
        canon = (w, h) if w <= h else (h, w)
        if canon in shapes:
            return False, f"congruent (duplicate up to rotation) shape {canon}", -1
        shapes.add(canon)
        areas.append(w * h)
        for yy in range(y, y + h):
            off = yy * n
            for xx in range(x, x + w):
                if grid[off + xx]:
                    return False, f"overlap at ({xx},{yy})", -1
                grid[off + xx] = 1
    if grid.count(1) != n * n:
        return False, f"uncovered cells remaining ({n * n - grid.count(1)})", -1
    defect = max(areas) - min(areas)
    return True, "OK", defect


def parse_oeis_grid(txt: str, target_n: int) -> Tuple[int, List[Tuple[int, int, int, int]]]:
    blocks = re.split(r"\n(?=a\(\d+\)(?:=|<=))", txt.strip())
    for b in blocks:
        lines = b.splitlines()
        hdr = lines[0].strip()
        m = re.match(r"a\((\d+)\)(?:=|<=)(\d+)", hdr)
        if not m:
            continue
        n = int(m.group(1))
        rep_def = int(m.group(2))
        if n != target_n:
            continue
        grid = [l.strip() for l in lines[1:] if l.strip()]
        if len(grid) != n or any(len(r) != n for r in grid):
            raise ValueError(f"Malformed grid dimensions for n={n}")
        bboxes: Dict[str, List[int]] = {}
        counts: Dict[str, int] = {}
        for y, row in enumerate(grid):
            for x, ch in enumerate(row):
                counts[ch] = counts.get(ch, 0) + 1
                if ch not in bboxes:
                    bboxes[ch] = [x, y, x, y]
                else:
                    bb = bboxes[ch]
                    if x < bb[0]:
                        bb[0] = x
                    if y < bb[1]:
                        bb[1] = y
                    if x > bb[2]:
                        bb[2] = x
                    if y > bb[3]:
                        bb[3] = y
        rects = []
        for ch, bb in bboxes.items():
            w = bb[2] - bb[0] + 1
            h = bb[3] - bb[1] + 1
            if w * h != counts[ch]:
                raise ValueError(f"Non-rectangular component {ch} in n={n}")
            rects.append((bb[0], bb[1], w, h))
        return rep_def, rects
    raise KeyError(f"n={target_n} not found in a276523_2.txt")


def exact_recipe_count(n: int, max_def: int, track_k: bool = False) -> Tuple[int, int, int, int, Dict[int, int]]:
    target = n * n
    all_r = sorted([(w * h, w, h) for w in range(1, n + 1) for h in range(w, n + 1)])
    total = 0
    windows = 0
    min_a = 0
    max_a = 0
    k_counts: Dict[int, int] = {}

    i0 = 0
    L = len(all_r)
    while i0 < L:
        amin = all_r[i0][0]
        if amin * 2 > target:
            break
        j0 = i0
        while j0 < L and all_r[j0][0] == amin:
            j0 += 1
        k_end = j0
        s_pool = 0
        idx = i0
        while idx < L and all_r[idx][0] <= amin + max_def:
            s_pool += all_r[idx][0]
            k_end = idx + 1
            idx += 1
        if s_pool >= target:
            if not track_k:
                dp_with = [0] * (target + 1)
                dp_wo = [0] * (target + 1)
                dp_with[0] = 1
                dp_wo[0] = 1
                cur = 0
                for p in range(i0, k_end):
                    a = all_r[p][0]
                    top = min(target, cur + a)
                    for s in range(top, a - 1, -1):
                        dp_with[s] += dp_with[s - a]
                    if p >= j0:
                        for s in range(top, a - 1, -1):
                            dp_wo[s] += dp_wo[s - a]
                    cur = top
                ways = dp_with[target] - dp_wo[target]
            else:
                # Track (sum, k) -> ways using compact dict per sum
                dp_with_k: List[Dict[int, int]] = [{} for _ in range(target + 1)]
                dp_wo_k: List[Dict[int, int]] = [{} for _ in range(target + 1)]
                dp_with_k[0][0] = 1
                dp_wo_k[0][0] = 1
                cur = 0
                for p in range(i0, k_end):
                    a = all_r[p][0]
                    top = min(target, cur + a)
                    for s in range(top, a - 1, -1):
                        src = dp_with_k[s - a]
                        if src:
                            dst = dp_with_k[s]
                            for kk, vv in src.items():
                                dst[kk + 1] = dst.get(kk + 1, 0) + vv
                    if p >= j0:
                        for s in range(top, a - 1, -1):
                            src = dp_wo_k[s - a]
                            if src:
                                dst = dp_wo_k[s]
                                for kk, vv in src.items():
                                    dst[kk + 1] = dst.get(kk + 1, 0) + vv
                    cur = top
                ways = sum(dp_with_k[target].values()) - sum(dp_wo_k[target].values())
                if ways > 0:
                    all_ks = set(dp_with_k[target].keys()) | set(dp_wo_k[target].keys())
                    for kk in all_ks:
                        diff = dp_with_k[target].get(kk, 0) - dp_wo_k[target].get(kk, 0)
                        if diff > 0:
                            k_counts[kk] = k_counts.get(kk, 0) + diff
            if ways > 0:
                windows += 1
                if min_a == 0:
                    min_a = amin
                max_a = amin
                total += ways
        i0 = j0
    return windows, min_a, max_a, total, k_counts


def find_asset(here: str, name: str) -> str:
    p = os.path.join(here, name)
    if os.path.exists(p):
        return p
    parent = os.path.dirname(here)
    for sub in ("inputs", "witnesses", "certificates"):
        cand = os.path.join(parent, sub, name)
        if os.path.exists(cand):
            return cand
    raise FileNotFoundError(f"Cannot locate {name} relative to {here}")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    oeis_path = find_asset(here, "a276523_2.txt")
    with open(oeis_path, "r", encoding="utf-8") as f:
        oeis_txt = f.read()

    # 1. Verify OEIS A276523 grids n=66..70
    for target_n, expected_def in [(66, 14), (67, 16), (68, 16), (69, 16), (70, 15)]:
        rep_def, rects = parse_oeis_grid(oeis_txt, target_n)
        ok, msg, actual_def = verify_rects(target_n, rects)
        if not ok or rep_def != expected_def or actual_def != expected_def:
            print(f"FAIL OEIS n={target_n}: ok={ok} msg={msg} rep={rep_def} actual={actual_def}")
            return 1
        print(f"PASS OEIS n={target_n} k={len(rects):2d} defect={actual_def} (exact cover & non-congruent OK)")

    # 2. Verify exact recipe DP spectrum for n=67,66,68
    w67, min67, max67, tot67, k67 = exact_recipe_count(67, 15, track_k=True)
    if (w67, min67, max67, tot67) != (64, 165, 1120, 93349):
        print(f"FAIL DP67: got {(w67, min67, max67, tot67)}")
        return 1
    k_small = sum(v for k, v in k67.items() if k <= 7)
    if k_small != 1051:
        print(f"FAIL DP67 k<=7 count {k_small} != 1051")
        return 1
    print(
        f"PASS DP67 windows={w67} band=[{min67}..{max67}] total={tot67} (<< 1e8 gate) "
        f"k_range=[{min(k67)}..{max(k67)}] k<=7={k_small}"
    )

    w66, _, _, tot66, _ = exact_recipe_count(66, 13, track_k=False)
    w68, _, _, tot68, _ = exact_recipe_count(68, 15, track_k=False)
    if tot66 != 30099 or tot68 != 350155:
        print(f"FAIL DP66/68: {tot66}, {tot68}")
        return 1
    print(f"PASS DP66(def<=13)={tot66} DP68(def<=15)={tot68}")

    # 3. Verify POSCTRL witnesses M(8)=6, M(9)=6, M(10)=8
    posctrl = [
        (8, 6, [(0,0,1,8),(1,0,7,2),(1,2,2,6),(3,2,5,2),(3,4,3,4),(6,4,2,4)]),
        (9, 6, [(0,0,3,9),(3,0,6,5),(3,5,6,4)]),
        (10, 8, [(0,0,1,10),(1,0,3,6),(4,0,6,2),(4,2,6,3),(1,6,2,4),(3,5,3,5),(6,5,4,4),(6,9,4,1)]),
    ]
    # Note: replace n=10 with exact solver output from pack_mondrian!
    posctrl[2] = (10, 8, [(0,0,1,4),(1,0,2,2),(3,0,1,5),(4,0,4,2),(8,0,1,9),(9,0,1,10),(1,2,2,6),(4,2,4,3),(0,4,1,6),(3,5,2,3),(5,5,3,3),(1,8,7,1),(1,9,8,1)])
    for n, exp_def, rects in posctrl:
        ok, msg, act_def = verify_rects(n, rects)
        if not ok or act_def > exp_def:
            print(f"FAIL POSCTRL n={n}: ok={ok} msg={msg} def={act_def}")
            return 1
        print(f"PASS POSCTRL n={n:2d} k={len(rects):2d} defect={act_def} <= {exp_def}")

    # 4. Three strict NEGCTRL rejections using a(67)<=16
    _, r67 = parse_oeis_grid(oeis_txt, 67)
    # 4a. Overlap tamper
    ov = list(r67)
    x0, y0, w0, h0 = ov[0]
    ov[0] = (x0 + 1, y0, w0, h0)
    ok_ov, msg_ov, _ = verify_rects(67, ov)
    if ok_ov:
        print("FAIL NEGCTRL_OVERLAP")
        return 1
    print(f"PASS NEGCTRL_OVERLAP rejected: {msg_ov}")

    # 4b. Duplicate/congruent rotation tamper (replace first rect with rotated rect[1] inside dummy check)
    dup = list(r67)
    x1, y1, w1, h1 = dup[1]
    dup[0] = (dup[0][0], dup[0][1], h1, w1)
    ok_dup, msg_dup, _ = verify_rects(67, dup)
    if ok_dup or "congruent" not in msg_dup:
        print(f"FAIL NEGCTRL_CONGRUENT: {ok_dup}, {msg_dup}")
        return 1
    print(f"PASS NEGCTRL_CONGRUENT rejected: {msg_dup}")

    # 4c. Wrong-defect check: verify actual_def of r67 is strictly > 15
    ok_67, _, def67 = verify_rects(67, r67)
    if not ok_67 or def67 <= 15:
        print(f"FAIL NEGCTRL_DEFECT15: def67={def67}")
        return 1
    print(f"PASS NEGCTRL_DEFECT15 confirmed Muessig grid has defect={def67} > 15")

    print("ALL MONDRIAN M67 VERIFICATION CHECKS PASS (0 FAIL)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
