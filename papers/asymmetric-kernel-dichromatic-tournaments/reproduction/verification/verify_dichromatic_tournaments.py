#!/usr/bin/env python3
"""Exact-integer verifier for dichromatic decycling bounds and tournament collapse.

Self-audited via Python AST for:
- zero assert statements
- zero floating-point literals or float() calls
- zero true-division (/) operators
- zero dynamic evaluation (eval, exec, compile, __import__)
"""

import ast
import sys


def ast_integer_only_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            violations.append(("assert", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            violations.append(("float_literal", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Div):
            violations.append(("true_div", getattr(node, "lineno", 0)))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "eval", "exec", "compile", "__import__"):
                violations.append((node.func.id, getattr(node, "lineno", 0)))
    return violations


def fix_sets(n, out_masks):
    res = []
    full = (1 << n) - 1
    for mask in range(1, 1 << n):
        comp = full ^ mask
        d_mask = 0
        for w in range(n):
            om = out_masks[w]
            if (om & comp) == 0 or (om & mask) == 0:
                d_mask |= 1 << w
        if d_mask == mask:
            res.append(mask)
    return res


def analyze_tournament_fix(n, out_masks):
    fs = fix_sets(n, out_masks)
    full = (1 << n) - 1
    sizes = []
    max_out_part = 0
    min_in_part = n + 1
    for mask in fs:
        sizes.append(mask.bit_count())
        comp = full ^ mask
        in_cnt = 0
        out_cnt = 0
        for w in range(n):
            if (mask >> w) & 1:
                om = out_masks[w]
                if (om & comp) == 0:
                    in_cnt += 1
                else:
                    out_cnt += 1
        if out_cnt > max_out_part:
            max_out_part = out_cnt
        if in_cnt < min_in_part:
            min_in_part = in_cnt
    distinct_sizes = len(sizes) == len(set(sizes))
    return len(fs), distinct_sizes, max_out_part, min_in_part


def build_sharp_tournament(n):
    """Build tournament on n vertices achieving |Fix(T_n)| = (n + 2) // 3."""
    om = [0] * n
    if n <= 3:
        # Transitive tournament (unique fixed point W)
        for i in range(n):
            for j in range(i + 1, n):
                om[i] |= 1 << j
        return om
    # Partition n vertices into:
    # - top strong block of size r in {3, 4, 5}
    # - (k - 1) middle 3-cycles
    # - 1 bottom sink (vertex n - 1)
    # where n - 1 = 3*q + rem => k = (n - 1) // 3 blocks before sink
    k = (n - 1) // 3
    rem = (n - 1) % 3
    block_sizes = [3 + rem] + [3] * (k - 1) + [1]
    blocks = []
    cur = 0
    for sz in block_sizes:
        blocks.append(list(range(cur, cur + sz)))
        cur += sz
    # Orient every arc from earlier block to later block
    for bi in range(len(blocks)):
        for bj in range(bi + 1, len(blocks)):
            for u in blocks[bi]:
                for v in blocks[bj]:
                    om[u] |= 1 << v
    # Inside each block of size >= 3, orient as a strong tournament (no sink inside block)
    for blk in blocks:
        sz = len(blk)
        if sz == 3:
            a, b, c = blk
            om[a] |= 1 << b
            om[b] |= 1 << c
            om[c] |= 1 << a
        elif sz == 4:
            # Strong 4-tournament: 0->1->2->3->0, 0->2, 1->3
            a, b, c, d = blk
            om[a] |= (1 << b) | (1 << c)
            om[b] |= (1 << c) | (1 << d)
            om[c] |= 1 << d
            om[d] |= (1 << a) | (1 << b)
            # Fix pair (b, d): b->d already set, remove d->b
            om[d] &= ~(1 << b)
            # Check pair (a, c): a->c set. Check (c, a): not set.
            # Out-degrees inside block: a:{b,c}(2), b:{c,d}(2), c:{d}(1), d:{a}(1). Strong!
        elif sz == 5:
            # Regular 5-tournament on Z_5 with shifts {1, 2}
            for i in range(5):
                u = blk[i]
                om[u] |= (1 << blk[(i + 1) % 5]) | (1 << blk[(i + 2) % 5])
    return om


def is_valid_tournament(n, out_masks):
    for i in range(n):
        if (out_masks[i] >> i) & 1:
            return False
        for j in range(i + 1, n):
            ij = (out_masks[i] >> j) & 1
            ji = (out_masks[j] >> i) & 1
            if ij + ji != 1:
                return False
    return True


def exact_acyc_and_dich2(n, out_masks):
    acyc = bytearray(1 << n)
    acyc[0] = 1
    best = 0
    for mask in range(1, 1 << n):
        m = mask
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            if (out_masks[u] & mask) == 0:
                if acyc[mask ^ lsb]:
                    acyc[mask] = 1
                    bc = mask.bit_count()
                    if bc > best:
                        best = bc
                break
            m ^= lsb
    full = (1 << n) - 1
    dich2 = False
    for m in range(1 << (n - 1)):
        if acyc[m] and acyc[full ^ m]:
            dich2 = True
            break
    return best, dich2


def gf2_nullity_linear(n, adj):
    rows = []
    for i in range(n):
        mask = 1 << i
        if len(adj[i]) == 2:
            for u in adj[i]:
                mask ^= 1 << u
        rows.append(mask)
    rank = 0
    for col in range(n):
        piv = -1
        for r in range(rank, n):
            if (rows[r] >> col) & 1:
                piv = r
                break
        if piv == -1:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        for r in range(n):
            if r != rank and ((rows[r] >> col) & 1):
                rows[r] ^= rows[rank]
        rank += 1
    return n - rank


def main():
    violations = ast_integer_only_self_audit(__file__)
    if violations:
        print(f"FAIL: AST_VIOLATIONS={violations}")
        sys.exit(1)

    # 1. Exact algebraic gap identity: (2*D - 1)/(2*D + 1) - (D - 1)/D = 1/(D*(2*D + 1))
    gap_ok = True
    for delta in range(2, 21):
        lhs = (2 * delta - 1) * delta - (delta - 1) * (2 * delta + 1)
        if lhs != 1:
            gap_ok = False
    if not gap_ok:
        print("FAIL: ALGEBRAIC_GAP")
        sys.exit(1)

    # 2. Exhaustive tournament verification for 1 <= n <= 6 (33,867 labeled tournaments)
    total_tournaments = 0
    max_by_n = {}
    for n in range(1, 7):
        pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
        m = len(pairs)
        bound = (n + 2) // 3
        best = 0
        for bits in range(1 << m):
            om = [0] * n
            for idx, (i, j) in enumerate(pairs):
                if (bits >> idx) & 1:
                    om[i] |= 1 << j
                else:
                    om[j] |= 1 << i
            total_tournaments += 1
            cnt, distinct, max_out, min_in = analyze_tournament_fix(n, om)
            if cnt > bound or not distinct or max_out > 1 or min_in < 1:
                print(f"FAIL: TOURNAMENT_EXHAUSTIVE n={n} cnt={cnt} bound={bound}")
                sys.exit(1)
            if cnt > best:
                best = cnt
        if best != bound:
            print(f"FAIL: TOURNAMENT_SHARPNESS n={n} best={best} bound={bound}")
            sys.exit(1)
        max_by_n[n] = best

    # 3. Constructive sharpness family for 1 <= n <= 15
    for n in range(1, 16):
        om = build_sharp_tournament(n)
        if not is_valid_tournament(n, om):
            print(f"FAIL: INVALID_SHARP_TOURNAMENT n={n}")
            sys.exit(1)
        cnt, distinct, max_out, min_in = analyze_tournament_fix(n, om)
        expected = (n + 2) // 3
        if cnt != expected or not distinct or max_out > 1 or min_in < 1:
            print(f"FAIL: SHARP_FAMILY n={n} cnt={cnt} expected={expected}")
            sys.exit(1)

    # 4. Non-nested Case 2 tournament witness on n = 8 (sizes [2, 4, 8], |Fix| = 3)
    om8 = [0] * 8
    om8[0] |= 1 << 1
    for x in (2, 3, 4, 5, 6, 7):
        om8[x] |= 1 << 0
    om8[2] |= 1 << 3
    om8[3] |= 1 << 4
    om8[4] |= 1 << 2
    for x in (1, 5, 6, 7):
        for y in (2, 3, 4):
            om8[x] |= 1 << y
    om8[1] |= 1 << 5
    om8[6] |= 1 << 1
    om8[7] |= 1 << 1
    om8[5] |= 1 << 6
    om8[6] |= 1 << 7
    om8[7] |= 1 << 5
    if not is_valid_tournament(8, om8):
        print("FAIL: CASE2_WITNESS_INVALID")
        sys.exit(1)
    fs8 = fix_sets(8, om8)
    sizes8 = sorted(s.bit_count() for s in fs8)
    if sizes8 != [2, 4, 8]:
        print(f"FAIL: CASE2_WITNESS sizes={sizes8}")
        sys.exit(1)
    # Confirm non-nesting: S1={0,1} not subset of S2={0,2,3,4}
    s1, s2 = fs8[0], fs8[1]
    if s1.bit_count() > s2.bit_count():
        s1, s2 = s2, s1
    if (s1 & s2) == s1:
        print("FAIL: CASE2_WITNESS_EXPECTED_NONNESTED")
        sys.exit(1)

    # 5. All 2-out-regular oriented circulants for 5 <= n <= 13:
    # verify dichromatic <= 2, aacyc >= ceil(n/2), tau <= floor(n/2), nullity <= floor(n/2)
    circulant_checked = 0
    max_lin_tau_num = 0
    max_lin_tau_den = 1
    for n in range(5, 14):
        for a in range(1, n):
            for b in range(a + 1, n):
                if (a + b) % n == 0 or (2 * a) % n == 0 or (2 * b) % n == 0:
                    continue
                adj = [[(i + a) % n, (i + b) % n] for i in range(n)]
                om = [(1 << adj[i][0]) | (1 << adj[i][1]) for i in range(n)]
                aa, d2 = exact_acyc_and_dich2(n, om)
                tau = n - aa
                nul = gf2_nullity_linear(n, adj)
                if (not d2) or (2 * aa < n) or (tau > n // 2) or (nul > tau):
                    print(f"FAIL: CIRCULANT n={n} shifts=({a},{b}) d2={d2} aa={aa} tau={tau} nul={nul}")
                    sys.exit(1)
                if tau * max_lin_tau_den > max_lin_tau_num * n:
                    max_lin_tau_num = tau
                    max_lin_tau_den = n
                circulant_checked += 1

    # 6. Negative controls
    # Negative control 1: Bidirected 3-cycle (digons present, d+=d-=2) is NOT 2-dicolorable
    c3_bidir = [0b110, 0b101, 0b011]
    _, d2_bidir = exact_acyc_and_dich2(3, c3_bidir)
    if d2_bidir:
        print("FAIL: NEG_CTRL_1_BIDIR_C3")
        sys.exit(1)

    # Negative control 2: Bidirected K2 (digon, d+=d-=1) is NOT 1-dicolorable (not acyclic)
    k2_bidir = [0b10, 0b01]
    aa_k2, _ = exact_acyc_and_dich2(2, k2_bidir)
    if aa_k2 == 2:
        print("FAIL: NEG_CTRL_2_BIDIR_K2")
        sys.exit(1)

    # Negative control 3: Non-tournament oriented graph F7 has |Fix(F7)| = 8 > (7+2)//3 = 3
    f7_om = [(1 << ((i + 1) % 7)) | (1 << ((i + 3) % 7)) for i in range(7)]
    f7_fix = len(fix_sets(7, f7_om))
    if f7_fix != 8 or f7_fix <= (7 + 2) // 3:
        print(f"FAIL: NEG_CTRL_3_F7 f7_fix={f7_fix}")
        sys.exit(1)

    print(
        "DICHROMATIC_TOURNAMENT_PASS "
        f"tournaments_n1_6={total_tournaments} "
        f"max_n1_6={[max_by_n[k] for k in range(1, 7)]} "
        f"sharp_n1_15=OK "
        f"case2_n8_sizes={sizes8} "
        f"circulants_n5_13={circulant_checked} "
        f"max_circ_tau={max_lin_tau_num}/{max_lin_tau_den} "
        f"neg_ctrls=3/3 "
        f"ast_audit=OK"
    )


if __name__ == "__main__":
    main()
