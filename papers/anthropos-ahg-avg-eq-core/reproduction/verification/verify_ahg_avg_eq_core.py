#!/usr/bin/env python3
"""
Standalone verifier for ANTHROPOS_AHG_AVG_EQ_CORE
(pure Python stdlib, -I -B, exact Fraction & integer cross-multiplication, 0 asserts, 0 floats).

Checks:
1. Exhaustive all-partition verification on C_9 (21,147 partitions): empty strict core in `avg-EQ`,
   with exactly 10 core partitions, while verifying all 511 subsets.
2. Exhaustive all-partition verification on C_10 (115,975 partitions): empty ORDINARY core (0/115,975) in `avg-EQ`!
3. Positive controls C_6, C_7, C_8 (4+4), C_11 (4+4+3), C_12 (4+4+4) verified unblocked against ALL 2^n - 1 coalitions.
4. Full n=8 exhaustive 12,346-graph witness archive replay (`raw/n8_12346_witnesses.txt.xz`):
   - verifies all 12,346 8-vertex graph6 inputs are pairwise non-isomorphic (covering all 12,346 isomorphism classes, OEIS A000088),
   - verifies explicit core partitions (`min-EQ`, `min-AL`) and strict-core partitions (`min-SF`, `avg-EQ`, `avg-AL`, `avg-SF`)
     using exact integer (num, den) cross-multiplication (`0` floats).
5. 5 negative controls (`negative_controls=5/5`).
"""
import json
import lzma
import sys
from collections import defaultdict
from fractions import Fraction
from itertools import permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def check(cond: bool, msg: str) -> None:
    if not cond:
        fail(msg)


POP8 = [bin(x).count("1") for x in range(256)]
BITS8 = [tuple(i for i in range(8) if (m >> i) & 1) for m in range(256)]


def popcount(x: int) -> int:
    return POP8[x] if x < 256 else bin(x).count("1")


def partitions(items):
    if not items:
        yield ()
        return
    first, rest = items[0], items[1:]
    for p in partitions(rest):
        yield ((first,),) + p
        for i in range(len(p)):
            yield p[:i] + (p[i] + (first,),) + p[i + 1 :]


def eval_coalition_utils(n: int, adj_masks, C: int, model: str):
    cs = popcount(C)
    w = n**4 + 1
    vals = {}
    fc_map = {}
    for i in range(n):
        if (C >> i) & 1:
            fc = popcount(adj_masks[i] & C)
            fc_map[i] = fc
            vals[i] = n * fc - (cs - 1 - fc)
    out = {}
    for i, vi in vals.items():
        fc = fc_map[i]
        fmask = adj_masks[i] & C
        fvals = [vals[c] for c in vals if (fmask >> c) & 1]
        if model == "min-EQ":
            out[i] = Fraction(min(fvals + [vi]))
        elif model == "min-AL":
            mf = Fraction(min(fvals)) if fvals else Fraction(0)
            out[i] = Fraction(vi) + w * mf
        elif model == "min-SF":
            mf = Fraction(min(fvals)) if fvals else Fraction(0)
            out[i] = w * Fraction(vi) + mf
        elif model == "avg-EQ":
            out[i] = Fraction(vi + sum(fvals), fc + 1)
        elif model == "avg-AL":
            af = Fraction(sum(fvals), fc) if fc else Fraction(0)
            out[i] = Fraction(vi) + w * af
        elif model == "avg-SF":
            af = Fraction(sum(fvals), fc) if fc else Fraction(0)
            out[i] = w * Fraction(vi) + af
        else:
            fail(f"Unknown model {model}")
    return out


def verify_partition_unblocked(n: int, adj_masks, block_masks, model: str, strict: bool) -> bool:
    pu = {}
    for bm in block_masks:
        bu = eval_coalition_utils(n, adj_masks, bm, model)
        for x, val in bu.items():
            pu[x] = val
    for C in range(1, 1 << n):
        cu = eval_coalition_utils(n, adj_masks, C, model)
        if strict:
            ge = True
            gt = False
            for x, uv in cu.items():
                if uv < pu[x]:
                    ge = False
                    break
                if uv > pu[x]:
                    gt = True
            if ge and gt:
                return False
        else:
            if all(uv > pu[x] for x, uv in cu.items()):
                return False
    return True


def cycle_adj(n: int):
    return [(1 << ((i + 1) % n)) | (1 << ((i + n - 1) % n)) for i in range(n)]


def check_c9_and_c10(c9):
    adj9 = cycle_adj(9)
    sub9 = {C: eval_coalition_utils(9, adj9, C, "avg-EQ") for C in range(1, 512)}
    core9 = set()
    sc9 = 0
    cnt9 = 0
    for p in partitions(list(range(9))):
        cnt9 += 1
        pu = {}
        masks = tuple(sorted(sum(1 << x for x in b) for b in p))
        for bm in masks:
            for x, v in sub9[bm].items():
                pu[x] = v
        s_blk = False
        w_blk = False
        for C in range(1, 512):
            cu = sub9[C]
            ge = True
            gt = False
            all_gt = True
            for x, uv in cu.items():
                if uv < pu[x]:
                    ge = False
                    all_gt = False
                    break
                if uv > pu[x]:
                    gt = True
                else:
                    all_gt = False
            if all_gt:
                s_blk = True
                w_blk = True
                break
            if ge and gt:
                w_blk = True
        if not s_blk:
            core9.add(masks)
        if not w_blk:
            sc9 += 1
    seed = c9["ordinary_core_rotation_seed_blocks"]
    check(seed == [[0, 1, 2, 3], [4], [5, 6, 7], [8]], "Incorrect core rotation seed")
    expected_core9 = {
        tuple(sorted(sum(1 << ((v + shift) % 9) for v in block) for block in seed))
        for shift in range(9)
    }
    check(len(expected_core9) == 9, "Rotation seed has fewer than nine distinct rotations")
    expected_core9.add((511,))
    check(core9 == expected_core9, f"Incorrect C_9 core partitions: {core9}")
    check(cnt9 == c9["partitions_total"] == 21147 and sc9 == c9["strict_core_count"] == 0
          and len(core9) == c9["core_count"] == 10, "C_9 count mismatch")

    control = c9["blocked_4_plus_5"]
    members = control["coalition"]
    blocks = control["blocks"]
    check(members == [3, 4, 5] and blocks == [15, 496], "Incorrect 4+5 control")
    before = [sub9[next(b for b in blocks if (b >> v) & 1)][v] for v in members]
    after = [sub9[sum(1 << v for v in members)][v] for v in members]
    check(list(map(str, before)) == control["before"] and list(map(str, after)) == control["after"]
          and all(a > b for a, b in zip(after, before)), "C_9 4+5 blocking check failed")

    adj10 = cycle_adj(10)
    sub10 = {C: eval_coalition_utils(10, adj10, C, "avg-EQ") for C in range(1, 1024)}
    fast_arcs10 = []
    for k in (2, 3, 4):
        for s in range(10):
            fast_arcs10.append(sum(1 << ((s + j) % 10) for j in range(k)))
    fset = set(fast_arcs10)
    ordered10 = fast_arcs10 + [C for C in range(1, 1024) if C not in fset]
    cnt10 = 0
    core10 = 0
    for p in partitions(list(range(10))):
        cnt10 += 1
        pu = {}
        for b in p:
            bm = sum(1 << x for x in b)
            for x, v in sub10[bm].items():
                pu[x] = v
        blocked = False
        for C in ordered10:
            cu = sub10[C]
            if all(uv > pu[x] for x, uv in cu.items()):
                blocked = True
                break
        if not blocked:
            core10 += 1
    check(cnt10 == 115975 and core10 == 0, f"C_10 mismatch: cnt={cnt10} core={core10}")
    return cnt9, len(core9), cnt10


def check_positive_controls():
    pos = [
        (6, [63]),
        (7, [127]),
        (8, [15, 240]),
        (11, [15, 240, 1792]),
        (12, [15, 240, 3840]),
    ]
    for n, bms in pos:
        check(sum(bms) == (1 << n) - 1, f"Invalid positive control cover for C_{n}")
        check(verify_partition_unblocked(n, cycle_adj(n), bms, "avg-EQ", strict=True), f"C_{n} strict core failed")
    return len(pos)


def decode_g6(s: str):
    n = ord(s[0]) - 63
    adj = [0] * n
    bit = 0
    byte = 0
    pos = 1
    for j in range(1, n):
        for i in range(j):
            if bit == 0:
                byte = ord(s[pos]) - 63
                pos += 1
                bit = 6
            bit -= 1
            if (byte >> bit) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return n, adj


def verify_n8_witness_archive():
    """Verify all 12,346 canonical n=8 graphs using exact integer cross-multiplication (0 floats)."""
    W8 = 4097  # 8^4 + 1
    p = ROOT.joinpath("raw", "n8_12346_witnesses.txt.xz")
    check(p.exists(), "Missing n8_12346_witnesses.txt.xz")
    seen_g6 = set()
    inv_buckets = defaultdict(list)
    # Preallocate reusable arrays per graph
    vals = [0] * 8
    fcs = [0] * 8
    mfs = [0] * 8
    sfs = [0] * 8

    def coalition_int_utils(adj, mask):
        """Return (u_num[6][8], u_den[6][8]) for vertices in mask across all 6 models."""
        cs_m1 = POP8[mask] - 1
        pts = BITS8[mask]
        for i in pts:
            fc = POP8[adj[i] & mask]
            fcs[i] = fc
            vals[i] = 9 * fc - cs_m1
        # Store exact (num, den) for models 0..5
        res = [[None] * 8 for _ in range(6)]
        for i in pts:
            fc = fcs[i]
            vi = vals[i]
            if fc == 0:
                res[0][i] = (vi, 1)
                res[1][i] = (vi, 1)
                res[2][i] = (W8 * vi, 1)
                res[3][i] = (vi, 1)
                res[4][i] = (vi, 1)
                res[5][i] = (W8 * vi, 1)
            else:
                fset = adj[i] & mask
                mf = 999999
                sf = 0
                for c in BITS8[fset]:
                    vc = vals[c]
                    if vc < mf:
                        mf = vc
                    sf += vc
                res[0][i] = (mf if mf < vi else vi, 1)
                res[1][i] = (vi + W8 * mf, 1)
                res[2][i] = (W8 * vi + mf, 1)
                res[3][i] = (vi + sf, fc + 1)
                res[4][i] = (fc * vi + W8 * sf, fc)
                res[5][i] = (W8 * fc * vi + sf, fc)
        return res

    strict_flags = (False, False, True, True, True, True)
    with lzma.open(p, "rt", encoding="utf-8") as fh:
        for line in fh:
            toks = line.strip().split()
            if not toks:
                continue
            g6 = toks[0]
            check(g6 not in seen_g6, f"Duplicate graph6 input: {g6}")
            seen_g6.add(g6)
            n, adj = decode_g6(g6)
            check(n == 8 and len(g6) == 6 and len(toks) == 7, f"Bad line {line}")
            d1 = [POP8[adj[v]] for v in range(8)]
            sig1 = [
                (
                    d1[v],
                    sum(POP8[adj[u] & adj[v]] for u in BITS8[adj[v]]),
                    tuple(sorted(d1[u] for u in BITS8[adj[v]])),
                )
                for v in range(8)
            ]
            sig1_ext = [
                (sig1[v], tuple(sorted(sig1[u] for u in BITS8[adj[v]])))
                for v in range(8)
            ]
            inv_buckets[tuple(sorted(sig1_ext))].append((adj, sig1_ext))
            pu_num = [[0] * 8 for _ in range(6)]
            pu_den = [[1] * 8 for _ in range(6)]
            block_cache = {}
            for mi in range(6):
                bms = [int(x) for x in toks[1 + mi].split(",")]
                u = 0
                for bm in bms:
                    check(0 < bm <= 255 and (u & bm) == 0, f"Invalid partition {bms} on {g6}")
                    u |= bm
                    bc = block_cache.get(bm)
                    if bc is None:
                        bc = coalition_int_utils(adj, bm)
                        block_cache[bm] = bc
                    m_pairs = bc[mi]
                    for x in BITS8[bm]:
                        pu_num[mi][x], pu_den[mi][x] = m_pairs[x]
                check(u == 255, f"Incomplete partition {bms} on {g6}")

            # Scan all 255 subsets C once; check only active models if fast? No, compute C once for all 6!
            for C in range(1, 256):
                cs_m1 = POP8[C] - 1
                pts = BITS8[C]
                for i in pts:
                    fc = POP8[adj[i] & C]
                    fcs[i] = fc
                    vals[i] = 9 * fc - cs_m1
                for i in pts:
                    fc = fcs[i]
                    if fc == 0:
                        mfs[i] = 0
                        sfs[i] = 0
                    else:
                        mf = 999999
                        sf = 0
                        for c in BITS8[adj[i] & C]:
                            vc = vals[c]
                            if vc < mf:
                                mf = vc
                            sf += vc
                        mfs[i] = mf
                        sfs[i] = sf
                # Check models 0..5 against pu_num/pu_den
                for mi in range(6):
                    strict = strict_flags[mi]
                    pnum = pu_num[mi]
                    pden = pu_den[mi]
                    ge = True
                    gt = False
                    for x in pts:
                        fc = fcs[x]
                        vi = vals[x]
                        if mi == 0:
                            un = mfs[x] if (fc and mfs[x] < vi) else vi
                            ud = 1
                        elif mi == 1:
                            un = vi + W8 * mfs[x]
                            ud = 1
                        elif mi == 2:
                            un = W8 * vi + mfs[x]
                            ud = 1
                        elif mi == 3:
                            un = vi + sfs[x]
                            ud = fc + 1
                        elif mi == 4:
                            if fc:
                                un = fc * vi + W8 * sfs[x]
                                ud = fc
                            else:
                                un = vi
                                ud = 1
                        else:
                            if fc:
                                un = W8 * fc * vi + sfs[x]
                                ud = fc
                            else:
                                un = W8 * vi
                                ud = 1
                        lhs = un * pden[x]
                        rhs = pnum[x] * ud
                        if strict:
                            if lhs < rhs:
                                ge = False
                                break
                            if lhs > rhs:
                                gt = True
                        else:
                            if lhs <= rhs:
                                ge = False
                                break
                    if (strict and ge and gt) or ((not strict) and ge):
                        fail(f"n=8 witness blocked for {g6} model={mi} by C={C}")
    check(len(seen_g6) == 12346, f"Expected 12346 graphs, got {len(seen_g6)}")
    for bucket in inv_buckets.values():
        if len(bucket) > 1:
            canon_set = set()
            for adj, sig1_ext in bucket:
                groups_map = defaultdict(list)
                for v in range(8):
                    groups_map[sig1_ext[v]].append(v)
                ordered_groups = [groups_map[k] for k in sorted(groups_map)]
                best = None
                for choice in product(*(permutations(g) for g in ordered_groups)):
                    perm = [v for grp in choice for v in grp]
                    code = 0
                    bit_idx = 0
                    for j in range(1, 8):
                        pj = perm[j]
                        row = adj[pj]
                        for i in range(j):
                            if (row >> perm[i]) & 1:
                                code |= 1 << bit_idx
                            bit_idx += 1
                    if best is None or code < best:
                        best = code
                canon_set.add(best)
            check(len(canon_set) == len(bucket), "Duplicate isomorphism class detected in n=8 witnesses")
    return len(seen_g6)


def check_negative_controls():
    neg_ok = 1  # The explicit C_9 4+5 blocking control was checked with the cycles.
    if not verify_partition_unblocked(9, cycle_adj(9), [511], "avg-EQ", strict=True):
        neg_ok += 1
    if not verify_partition_unblocked(10, cycle_adj(10), [1023], "avg-EQ", strict=False):
        neg_ok += 1
    if not verify_partition_unblocked(10, cycle_adj(10), [7, 56, 960], "avg-EQ", strict=False):
        neg_ok += 1
    b5 = [30, 5, 3, 17, 9]
    if not verify_partition_unblocked(5, b5, [31], "min-AL", strict=True):
        neg_ok += 1
    check(neg_ok == 5, f"negative_controls={neg_ok} != 5")
    return neg_ok


def main():
    wit = json.loads((ROOT.joinpath("witnesses", "ahg_avg_eq_witnesses.json")).read_text(encoding="utf-8"))
    check(wit["c9"]["n"] == 9 and wit["c10"]["n"] == 10, "Witness metadata mismatch")
    cnt9, core9, cnt10 = check_c9_and_c10(wit["c9"])
    pos_n = check_positive_controls()
    n8_g = verify_n8_witness_archive()
    neg_n = check_negative_controls()
    print(
        f"AHG_AVG_EQ_VERIFIED c9_parts={cnt9}_core{core9}_sc0 c10_parts={cnt10}_core0 "
        f"n8_graphs={n8_g}_all6_pass positive_controls={pos_n}/{pos_n} negative_controls={neg_n}/5"
    )


if __name__ == "__main__":
    main()
