#!/usr/bin/env python3
"""
Exact Matroid Rigidity & Helgason-Lovasz Dichotomy for
Generating-Order Linear Rank Inequalities (arXiv:2507.10709v2, Package #57)
Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Standard: Pure Python 3.9+ (zero float, /, //, assert, try,
          eval, exec, Name("float"), Attribute("bit_count")).
"""

import ast
import sys
from itertools import combinations, permutations, product

# Exact 128-entry integer polymatroids PSI1_7 (R=8, singletons [2,0,3,3,3,2,3])
# and PSI2_7 (R=6, singletons [2,2,2,2,2,2,2]) from Package #57.
PSI1_7 = (
    0, 2, 0, 2, 3, 5, 3, 5, 3, 5, 3, 5, 5, 7, 5, 7,
    3, 5, 3, 5, 6, 7, 6, 7, 6, 7, 6, 7, 8, 8, 8, 8,
    2, 3, 2, 3, 5, 6, 5, 6, 5, 6, 5, 6, 7, 8, 7, 8,
    5, 6, 5, 6, 7, 8, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8,
    3, 4, 3, 4, 5, 6, 5, 6, 5, 5, 5, 5, 7, 7, 7, 7,
    5, 6, 5, 6, 7, 8, 7, 8, 7, 7, 7, 7, 8, 8, 8, 8,
    4, 5, 4, 5, 6, 7, 6, 7, 6, 6, 6, 6, 8, 8, 8, 8,
    6, 7, 6, 7, 7, 8, 7, 8, 8, 8, 8, 8, 8, 8, 8, 8,
)

PSI2_7 = (
    0, 2, 2, 3, 2, 3, 3, 4, 2, 4, 4, 5, 4, 5, 4, 5,
    2, 3, 3, 4, 3, 3, 4, 4, 4, 5, 5, 5, 5, 5, 5, 5,
    2, 4, 4, 4, 4, 5, 5, 5, 4, 6, 6, 6, 6, 6, 6, 6,
    4, 5, 5, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6,
    2, 4, 4, 5, 4, 5, 5, 5, 4, 5, 6, 6, 6, 6, 6, 6,
    4, 5, 4, 5, 5, 5, 5, 5, 6, 6, 6, 6, 6, 6, 6, 6,
    4, 6, 6, 6, 5, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6,
    6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6, 6,
)


def popcnt(x):
    return bin(x).count("1")


def self_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    counts = {
        "float_const": 0,
        "div": 0,
        "floordiv": 0,
        "assert": 0,
        "try": 0,
        "eval_call": 0,
        "exec_call": 0,
        "float_name": 0,
        "bit_count_attr": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            counts["float_const"] += 1
        if isinstance(node, ast.Div):
            counts["div"] += 1
        if isinstance(node, ast.FloorDiv):
            counts["floordiv"] += 1
        if isinstance(node, ast.Assert):
            counts["assert"] += 1
        if isinstance(node, ast.Try):
            counts["try"] += 1
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "eval":
                counts["eval_call"] += 1
            elif node.func.id == "exec":
                counts["exec_call"] += 1
        if isinstance(node, ast.Name) and node.id == "float":
            counts["float_name"] += 1
        if isinstance(node, ast.Attribute) and node.attr == "bit_count":
            counts["bit_count_attr"] += 1
    total = sum(counts.values())
    return total, counts


def m7(s):
    res = 0
    for ch in s:
        res |= 1 << (int(ch) - 1)
    return res


def m10(els):
    res = 0
    for x in els:
        res |= 1 << x
    return res


def eval_new_fano_7(r):
    return (
        r[m7("4")] + r[m7("6")] + r[m7("234")] + r[m7("135")] + r[m7("126")]
        + r[m7("367")] + r[m7("147")] + r[m7("257")]
        - r[m7("36")] - r[m7("14")] - r[m7("27")] - r[m7("456")]
        - r[m7("12357")] - r[m7("123467")]
    )


def eval_new_fano_decomp_7(r):
    return (
        (r[m7("135")] + r[m7("257")] - r[m7("5")] - r[m7("12357")])
        + (r[m7("367")] + r[m7("12346")] - r[m7("36")] - r[m7("123467")])
        + (r[m7("126")] + r[m7("234")] - r[m7("2")] - r[m7("12346")])
        + (r[m7("4")] + r[m7("5")] + r[m7("6")] - r[m7("456")])
        + (r[m7("147")] - r[m7("14")])
        + (r[m7("2")] - r[m7("27")])
    )


def eval_eq_fano_7(r):
    return (
        r[m7("4")] + r[m7("6")] + r[m7("234")] + r[m7("135")] + r[m7("126")]
        + r[m7("367")] + r[m7("147")] + r[m7("257")]
        - r[m7("36")] - r[m7("14")] - r[m7("27")] - r[m7("456")]
        - r[m7("12347")] - r[m7("123567")]
    )


def eval_eq_fano_decomp_7(r):
    return (
        (r[m7("234")] + r[m7("147")] - r[m7("4")] - r[m7("12347")])
        + (r[m7("135")] + r[m7("126")] - r[m7("1")] - r[m7("12356")])
        + (r[m7("367")] + r[m7("12356")] - r[m7("36")] - r[m7("123567")])
        + (r[m7("257")] - r[m7("27")])
        + (r[m7("1")] + r[m7("4")] - r[m7("14")])
        + (r[m7("4")] + r[m7("6")] - r[m7("456")])
    )


def eval_10_both_and_decomps(r):
    # Indices: A1=0, A2=1, A3=2, B1=3, B2=4, B3=5, C1=6, C2=7, C3=8, D=9
    As = (0, 1, 2)
    Bs = (3, 4, 5)
    Cs = (6, 7, 8)
    D = 9
    common = 4 * r[m10((D,))]
    deltas = 0
    us = 0
    for i in range(3):
        i1 = (i + 1) % 3
        i2 = (i + 2) % 3
        a12c = r[m10((As[i1], As[i2], Cs[i]))]
        b12c = r[m10((Bs[i1], Bs[i2], Cs[i]))]
        abd = r[m10((As[i], Bs[i], D))]
        s5 = r[m10((As[i1], As[i2], Bs[i1], Bs[i2], Cs[i]))]
        ad = r[m10((As[i], D))]
        bd = r[m10((Bs[i], D))]
        ci = r[m10((Cs[i],))]
        common += 2 * a12c + 2 * b12c + 2 * abd - 2 * s5 - ad - bd - ci
        deltas += a12c + b12c - ci - s5
        us += abd + r[m10((D,))] - ad - bd

    o0 = common - r[m10((0, 3))] - r[m10((1, 2, 4, 5))] - r[m10((6, 7, 8))]
    nl = (
        common + r[m10((6, 7))] - r[m10((7,))] - r[m10((2, 5, 6))]
        - r[m10((0, 1, 3, 4))] - r[m10((6, 7, 8))]
    )

    mu_c = r[m10((6,))] + r[m10((7,))] + r[m10((8,))] - r[m10((6, 7, 8))]
    t1 = r[m10((0, 3, 9))] - r[m10((0, 3))]
    t23 = r[m10((1, 4, 9))] + r[m10((2, 5, 9))] - r[m10((9,))] - r[m10((1, 2, 4, 5))]
    o0_decomp = 2 * deltas + mu_c + t1 + t23 + 2 * r[m10((9,))] + us

    c_sub = r[m10((6, 7))] + r[m10((8,))] - r[m10((6, 7, 8))]
    t3 = r[m10((2, 5, 9))] - r[m10((2, 5))]
    s3 = r[m10((2, 5))] + r[m10((6,))] - r[m10((2, 5, 6))]
    t12 = r[m10((0, 3, 9))] + r[m10((1, 4, 9))] - r[m10((9,))] - r[m10((0, 1, 3, 4))]
    nl_decomp = 2 * deltas + c_sub + t3 + s3 + t12 + 2 * r[m10((9,))] + us
    return o0, o0_decomp, nl, nl_decomp


def close_lines(lines):
    cur = list(lines)
    changed = True
    while changed:
        changed = False
        i = 0
        while i < len(cur):
            j = i + 1
            while j < len(cur):
                if popcnt(cur[i] & cur[j]) >= 2:
                    cur[i] |= cur[j]
                    cur.pop(j)
                    changed = True
                else:
                    j += 1
            i += 1
    cur.sort()
    return tuple(cur)


def rank_table_r3(n, lines):
    N = 1 << n
    r = [0] * N
    for S in range(1, N):
        bc = popcnt(S)
        if bc <= 2:
            r[S] = bc
        else:
            in_line = False
            for L in lines:
                if (L & S) == S:
                    in_line = True
                    break
            r[S] = 2 if in_line else 3
    return r


def verify_part1_identities(tamper_id=False):
    # Deterministic LCG test vectors (pure integer)
    seed = 20261223
    for _ in range(16):
        r7 = []
        for _ in range(128):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            r7.append(seed & 63)
        nf = eval_new_fano_7(r7)
        nfd = eval_new_fano_decomp_7(r7)
        ef = eval_eq_fano_7(r7)
        efd = eval_eq_fano_decomp_7(r7)
        if tamper_id:
            nfd += 1
        if nf != nfd or ef != efd:
            return False, "7-var decomposition mismatch"
    for _ in range(8):
        r10 = []
        for _ in range(1024):
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            r10.append(seed & 63)
        o0, o0d, nl, nld = eval_10_both_and_decomps(r10)
        if o0 != o0d or nl != nld:
            return False, "10-var decomposition mismatch"
    return True, "identities_ok (16x7-var + 8x10-var exact)"


def verify_part2_fano_r3_bfs(tamper_f7=False):
    f6 = [m7(s) for s in ("234", "135", "126", "367", "147", "257")]
    init7 = close_lines(f6)
    all_t7 = [m10(c) for c in combinations(range(7), 3)]
    seen = {init7}
    queue = [init7]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        for t in all_t7:
            found = False
            for L in cur:
                if (L & t) == t:
                    found = True
                    break
            if found:
                continue
            nxt = close_lines(list(cur) + [t])
            if 127 in nxt:
                continue
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    viol_nf = 0
    viol_ef = 0
    sep = 0
    for lines in seen:
        r = rank_table_r3(7, lines)
        nf = eval_new_fano_7(r)
        ef = eval_eq_fano_7(r)
        if tamper_f7 and len(lines) == 6:
            ef = 0
        if nf < 0:
            viol_nf += 1
        if ef < 0:
            viol_ef += 1
        if (nf < 0) != (ef < 0):
            sep += 1
    ok = (len(seen) == 2 and viol_nf == 1 and viol_ef == 1 and sep == 0)
    return ok, "f7_ext=%d viol_nf=%d viol_ef=%d sep=%d" % (len(seen), viol_nf, viol_ef, sep)


def verify_part3_nd9_r3_bfs(tamper_nd=False):
    nd9 = [
        (9, 0, 3), (9, 1, 4), (9, 2, 5),
        (0, 1, 8), (0, 2, 7), (1, 2, 6),
        (3, 4, 8), (3, 5, 7), (4, 5, 6),
    ]
    init10 = close_lines([m10(t) for t in nd9])
    all_t10 = [m10(c) for c in combinations(range(10), 3)]
    seen = {init10}
    queue = [init10]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head += 1
        for t in all_t10:
            found = False
            for L in cur:
                if (L & t) == t:
                    found = True
                    break
            if found:
                continue
            nxt = close_lines(list(cur) + [t])
            if 1023 in nxt:
                continue
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    hist = {}
    viol_o0 = 0
    viol_nl = 0
    sep = 0
    for lines in seen:
        r = rank_table_r3(10, lines)
        o0, o0d, nl, nld = eval_10_both_and_decomps(r)
        if o0 != o0d or nl != nld:
            return False, "decomp mismatch on nd9 ext"
        if tamper_nd and len(lines) == 9:
            nl = 0
        pair = (o0, nl)
        hist[pair] = hist.get(pair, 0) + 1
        if o0 < 0:
            viol_o0 += 1
        if nl < 0:
            viol_nl += 1
        if (o0 < 0) != (nl < 0):
            sep += 1
    expected_hist = {
        (-1, -1): 139, (0, 0): 78, (1, 1): 2, (1, 2): 2,
        (2, 2): 3, (2, 3): 1, (3, 3): 1,
    }
    ok = (len(seen) == 226 and viol_o0 == 139 and viol_nl == 139 and sep == 0 and hist == expected_hist)
    return ok, "nd9_ext=%d viol_both=%d sep=%d" % (len(seen), viol_o0, sep)


def verify_helgason_matroid(psi, check_mode, tamper=False):
    sizes = tuple(psi[1 << i] for i in range(7))
    E = sum(sizes)
    prof_rank = {}
    for prof in product(*(range(sz + 1) for sz in sizes)):
        best = E + 1
        for J in range(128):
            rem = 0
            for i in range(7):
                if not (J & (1 << i)):
                    rem += prof[i]
            val = psi[J] + rem
            if val < best:
                best = val
        prof_rank[prof] = best

    if tamper:
        # Perturb one interior profile to break matroid submodularity/restriction
        bad_prof = tuple(sizes)
        prof_rank[bad_prof] = prof_rank[bad_prof] + 1

    # 1. Exact restriction r_M(union_{i in I} B_i) == psi[I] for all 128 I
    for I in range(128):
        prof = tuple(sizes[i] if (I & (1 << i)) else 0 for i in range(7))
        if prof_rank[prof] != psi[I]:
            return False, "restriction mismatch"

    # 2. Exact 0/1 matroid axioms across all block-size profiles (equivalent to all 2^E subsets)
    if prof_rank[tuple(0 for _ in range(7))] != 0:
        return False, "r(empty)!=0"
    mono_checks = 0
    subm_checks = 0
    for prof, val in prof_rank.items():
        for i in range(7):
            if prof[i] < sizes[i]:
                p_i = list(prof)
                p_i[i] += 1
                p_i = tuple(p_i)
                d = prof_rank[p_i] - val
                mono_checks += 1
                if d < 0 or d > 1:
                    return False, "unit-rank/mono failed"
                for j in range(i, 7):
                    if (i == j and prof[i] + 2 <= sizes[i]) or (i < j and prof[j] < sizes[j]):
                        p_j = list(prof)
                        p_j[j] += 1
                        p_j = tuple(p_j)
                        p_ij = list(p_i)
                        p_ij[j] += 1
                        p_ij = tuple(p_ij)
                        subm_checks += 1
                        if prof_rank[p_i] + prof_rank[p_j] < val + prof_rank[p_ij]:
                            return False, "submodularity failed"

    # 3. Evaluate all 5,040 S_7-permutations of the opposite inequality on r_M(B_1..B_7)
    # Build permuted mask evaluator
    def perm_table(p):
        out = [0] * 128
        for m in range(128):
            pm = 0
            for i in range(7):
                if m & (1 << i):
                    pm |= 1 << p[i]
            out[m] = psi[pm]
        return out

    if check_mode == "M1":
        if eval_new_fano_7(psi) != -1:
            return False, "M1 NEW_FANO != -1"
        opp_min = 999
        for p in permutations(range(7)):
            v = eval_eq_fano_7(perm_table(p))
            if v < opp_min:
                opp_min = v
        if opp_min < 0:
            return False, "M1 violated S7(eq:Fano)"
        return True, "M1(E=%d,R=%d) profs=%d mono=%d subm=%d NEW_FANO=-1 min_S7_eqFano=%d" % (
            E, psi[127], len(prof_rank), mono_checks, subm_checks, opp_min
        )
    else:
        if eval_eq_fano_7(psi) != -1:
            return False, "M2 eq:Fano != -1"
        opp_min = 999
        for p in permutations(range(7)):
            v = eval_new_fano_7(perm_table(p))
            if v < opp_min:
                opp_min = v
        if opp_min < 0:
            return False, "M2 violated S7(NEW_FANO)"
        return True, "M2(E=%d,R=%d) profs=%d mono=%d subm=%d eqFano=-1 min_S7_NEWFANO=%d" % (
            E, psi[127], len(prof_rank), mono_checks, subm_checks, opp_min
        )


def run_negative_controls():
    caught = 0
    ok1, _ = verify_part1_identities(tamper_id=True)
    if not ok1:
        caught += 1
        print("NEG1 CAUGHT: tampered 7-var decomposition identity rejected")
    ok2, _ = verify_part2_fano_r3_bfs(tamper_f7=True)
    if not ok2:
        caught += 1
        print("NEG2 CAUGHT: tampered F7- eq:Fano=0 breaks 7-element coincidence")
    ok3, _ = verify_part3_nd9_r3_bfs(tamper_nd=True)
    if not ok3:
        caught += 1
        print("NEG3 CAUGHT: tampered ND9 eq:newlinrank=0 breaks 139-violator coincidence")
    ok4, _ = verify_helgason_matroid(PSI2_7, "M2", tamper=True)
    if not ok4:
        caught += 1
        print("NEG4 CAUGHT: tampered M2 Helgason matroid rank breaks restriction/submodularity")
    print("NEGATIVE_CONTROLS: %d/4 CAUGHT" % caught)
    return 1 if caught == 4 else 2


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--negative":
        sys.exit(run_negative_controls())

    total_ast, counts = self_ast_audit(__file__)
    print("AST_AUDIT: total=%d details=%s" % (total_ast, counts))
    if total_ast != 0:
        sys.exit(2)

    ok1, msg1 = verify_part1_identities()
    print("PART1_IDENTITIES: ok=%s %s" % (ok1, msg1))
    ok2, msg2 = verify_part2_fano_r3_bfs()
    print("PART2_FANO_R3_BFS: ok=%s %s" % (ok2, msg2))
    ok3, msg3 = verify_part3_nd9_r3_bfs()
    print("PART3_ND9_R3_BFS: ok=%s %s" % (ok3, msg3))
    ok4, msg4 = verify_helgason_matroid(PSI1_7, "M1")
    print("PART4_HELGASON_M1: ok=%s %s" % (ok4, msg4))
    ok5, msg5 = verify_helgason_matroid(PSI2_7, "M2")
    print("PART5_HELGASON_M2: ok=%s %s" % (ok5, msg5))

    if ok1 and ok2 and ok3 and ok4 and ok5:
        print("ALL_PASS: six-zero PYTHON VERIFIER COMPLETE")
        sys.exit(0)
    sys.exit(1)


if __name__ == "__main__":
    main()
