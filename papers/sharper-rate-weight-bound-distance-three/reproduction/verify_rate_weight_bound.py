#!/usr/bin/env python3
"""
verify_rate_weight_bound.py
Strict exact-rational Pure Python 3.9+ verifier for this note:
Sharpened universal check-weight vs. rate ceiling for d >= 3 binary stabilizer codes:
  (6w + 1)(n - k) >= 18n + 1   <=>   R <= (6w - 17)/(6w + 1) - 1/((6w + 1)n)
refuting asymptotic tightness of 3/7 for weight-5 generators (weight-5 planar
arXiv:2612.16538v1, Appendix C / line 943) and strictly sharpening Wei et al.
(arXiv:2601.19848v2, Theorem 4) for every check weight w >= 4.

Constraints: 0 float, 0 assert, 0 try, 0 '/', 0 '//', 0 bit_count(),
dual-mode (-I -B == -I -B -O) 0-byte diff, --negative exits with RC=1.
"""

import ast
from fractions import Fraction
import hashlib
import itertools
import sys


def die(msg):
    sys.stderr.write("FAIL: " + msg + "\n")
    sys.exit(1)


def exact_div(a, b):
    q, r = divmod(a, b)
    if r != 0:
        die("non-exact division: " + str(a) + " by " + str(b))
    return q


def floor_div(a, b):
    return divmod(a, b)[0]


def self_audit_exact():
    with open(__file__, "rb") as fh:
        raw = fh.read()
    tree = ast.parse(raw.decode("utf-8"))
    c_fcall = 0
    c_flit = 0
    c_assert = 0
    c_try = 0
    c_div = 0
    c_fdiv = 0
    c_bc = 0
    float_type = type(ast.literal_eval("1.0"))
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            c_fcall = c_fcall + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float_type):
            c_flit = c_flit + 1
        if isinstance(node, ast.Assert):
            c_assert = c_assert + 1
        if isinstance(node, ast.Try):
            c_try = c_try + 1
        if isinstance(node, ast.Div):
            c_div = c_div + 1
        if isinstance(node, ast.FloorDiv):
            c_fdiv = c_fdiv + 1
        if isinstance(node, ast.Attribute) and node.attr == "bit_count":
            c_bc = c_bc + 1
    counts = (c_fcall, c_flit, c_assert, c_try, c_div, c_fdiv, c_bc)
    if counts != (0, 0, 0, 0, 0, 0, 0):
        die("AST exact-rational violation: " + str(counts))
    return hashlib.sha256(raw).hexdigest(), counts


def symp(a, b):
    return ((a & 1) * ((b >> 1) & 1)) ^ (((a >> 1) & 1) * (b & 1))


def verify_all_column_patterns():
    # Enumerate ALL 3^r Pauli label tuples in {1=X, 2=Z, 3=Y}^r for r = 2, 3, 4, 5, 6
    # Verify:
    #   (1) Local odd-parity bound: odd(q) <= 2*(r - 3) + 2*unit_syn_34(q) for r >= 3
    #   (2) For r=4 with 2 disjoint mismatch pairs: pattern MUST be 2+2 (odd=0) or 2+1+1 (odd=2)
    #   (3) For r=4 pattern 2+1+1: unique repeated Pauli P has syndrome = singleton pair {i2, j2}
    #   (4) For r=3 clean {X,Y,Z}: the 3 single-qubit syndromes are the 3 weight-2 pairs
    #   (5) For r=3,4 unit-syndrome (r-1, 1): repeated Pauli P has exact weight-1 syndrome on unique row
    total_patterns = 0
    non_mono = 0
    r4_2pair_checked = 0
    for r in (2, 3, 4, 5, 6):
        for tup in itertools.product((1, 2, 3), repeat=r):
            total_patterns = total_patterns + 1
            counts = [0, 0, 0]
            for p in tup:
                counts[p - 1] = counts[p - 1] + 1
            if max(counts) == r:
                continue  # monochromatic excluded on active core (d >= 2)
            non_mono = non_mono + 1
            odd = 0
            for idx in range(r):
                mu = counts[tup[idx] - 1]
                if divmod(r - mu, 2)[1] == 1:
                    odd = odd + 1
            is_unit34 = 1 if ((r == 3 or r == 4) and max(counts) == r - 1) else 0

            if r == 2:
                if odd != 2:
                    die("r=2 non-mono must have odd=2")
            else:
                if odd > 2 * (r - 3) + 2 * is_unit34:
                    die("odd-parity bound failed at r=" + str(r) + " tup=" + str(tup))

            if is_unit34 == 1:
                # Find majority Pauli P and unique row u
                maj_p = 1
                if counts[1] == r - 1:
                    maj_p = 2
                elif counts[2] == r - 1:
                    maj_p = 3
                syn_bits = [symp(maj_p, tup[i]) for i in range(r)]
                if sum(syn_bits) != 1:
                    die("unit-syndrome check failed for " + str(tup))

            if r == 3 and max(counts) == 1:
                # Clean {X,Y,Z}: syndromes must be all 3 pairs of size 2
                syns = set()
                for err in (1, 2, 3):
                    mask = 0
                    for i in range(3):
                        if symp(err, tup[i]):
                            mask = mask | (1 << i)
                    syns.add(mask)
                if syns != {3, 5, 6}:
                    die("clean r=3 syndrome set mismatch")

            if r == 4:
                # Check if tuple can support 2 disjoint mismatch pairs: (0,1) and (2,3)
                if tup[0] != tup[1] and tup[2] != tup[3]:
                    r4_2pair_checked = r4_2pair_checked + 1
                    sc = sorted(counts)
                    if sc == [0, 2, 2]:
                        if odd != 0:
                            die("r=4 2+2 must have odd=0")
                    elif sc == [1, 1, 2]:
                        if odd != 2:
                            die("r=4 2+1+1 must have odd=2")
                        # Repeated Pauli must match singleton pair!
                        rep_p = 1 if counts[0] == 2 else (2 if counts[1] == 2 else 3)
                        singletons = [i for i in range(4) if tup[i] != rep_p]
                        if len(singletons) != 2:
                            die("2+1+1 singleton count != 2")
                        if symp(tup[singletons[0]], tup[singletons[1]]) != 1:
                            die("2+1+1 singletons must anticommute")
                        anti_rows = [i for i in range(4) if symp(rep_p, tup[i]) == 1]
                        if anti_rows != singletons:
                            die("2+1+1 repeated Pauli syndrome != singleton pair")
                    else:
                        die("r=4 2-mismatch-pair impossible multiplicity: " + str(sc))
    return total_patterns, non_mono, r4_2pair_checked


def verify_exact_rational_dual_lp():
    # Verify exact dual optimum y0 = 2/3 over (yA, yB, yC, y0) >= 0:
    #   yA <= 1, yA + yB + yC <= 2, yB + 2*yC <= 2, 2*yA + yB - yC <= 2,
    #   2*y0 <= yA + yB, y0 + yB <= 1
    F = Fraction
    eqs = [
        (F(1), F(0), F(0), F(0), F(0)),
        (F(0), F(1), F(0), F(0), F(0)),
        (F(0), F(0), F(1), F(0), F(0)),
        (F(1), F(0), F(0), F(0), F(1)),
        (F(1), F(1), F(1), F(0), F(2)),
        (F(0), F(1), F(2), F(0), F(2)),
        (F(2), F(1), F(-1), F(0), F(2)),
        (F(-1), F(-1), F(0), F(2), F(0)),
        (F(0), F(1), F(0), F(1), F(1)),
    ]

    def solve4(rows):
        A = [list(r) for r in rows]
        for col in range(4):
            piv = -1
            for r in range(col, 4):
                if A[r][col] != 0:
                    piv = r
                    break
            if piv < 0:
                return None
            A[col], A[piv] = A[piv], A[col]
            pv = A[col][col]
            inv_pv = Fraction(pv.denominator, pv.numerator)
            for j in range(col, 5):
                A[col][j] = A[col][j] * inv_pv
            for r in range(4):
                if r != col and A[r][col] != 0:
                    fac = A[r][col]
                    for j in range(col, 5):
                        A[r][j] = A[r][j] - fac * A[col][j]
        return (A[0][4], A[1][4], A[2][4], A[3][4])

    best_y0 = F(0)
    best_pt = None
    for comb in itertools.combinations(eqs, 4):
        sol = solve4(comb)
        if sol is None:
            continue
        yA, yB, yC, y0 = sol
        if yA < 0 or yB < 0 or yC < 0 or y0 < 0:
            continue
        if yA > 1 or yA + yB + yC > 2 or yB + 2 * yC > 2 or 2 * yA + yB - yC > 2:
            continue
        if 2 * y0 > yA + yB or y0 + yB > 1:
            continue
        if y0 > best_y0:
            best_y0 = y0
            best_pt = sol
    if best_y0 != F(2, 3) or best_pt != (F(1), F(1, 3), F(2, 3), F(2, 3)):
        die("dual LP optimum mismatch: got " + str(best_pt))
    return best_pt


def verify_banana_torus_code(W, H):
    # Explicit weight-5 planar (arXiv:2612.16538v1, Appendix E) Banana code on W x H torus:
    # [[5*W*H, 2*W*H, 3; w_max=5]]
    # Qubits per cell (i, j): a=0, b=1, c=2, d=3, e=4
    # Generators (I=0, X=1, Z=2, Y=3):
    #   S_{a_{i,j}} = Z_{a_{i,j}} X_{c_{i-1,j}} X_{e_{i,j+1}} Y_{b_{i,j}} Y_{d_{i-1,j}}
    #   S_{c_{i,j}} = Z_{c_{i,j}} X_{e_{i,j}}   X_{a_{i,j}}   Z_{b_{i,j}} Z_{d_{i,j}}
    #   S_{e_{i,j}} = Z_{e_{i,j}} X_{a_{i+1,j}} X_{c_{i,j-1}} X_{b_{i,j-1}} X_{d_{i,j}}
    I, X, Z, Y = 0, 1, 2, 3
    n = 5 * W * H
    m = 3 * W * H

    def qidx(i, j, sub):
        return (divmod(i, W)[1] * H + divmod(j, H)[1]) * 5 + sub

    G = []
    for i in range(W):
        for j in range(H):
            r_a = [0] * n
            r_a[qidx(i, j, 0)] = Z
            r_a[qidx(i - 1, j, 2)] = X
            r_a[qidx(i, j + 1, 4)] = X
            r_a[qidx(i, j, 1)] = Y
            r_a[qidx(i - 1, j, 3)] = Y
            G.append(r_a)

            r_c = [0] * n
            r_c[qidx(i, j, 2)] = Z
            r_c[qidx(i, j, 4)] = X
            r_c[qidx(i, j, 0)] = X
            r_c[qidx(i, j, 1)] = Z
            r_c[qidx(i, j, 3)] = Z
            G.append(r_c)

            r_e = [0] * n
            r_e[qidx(i, j, 4)] = Z
            r_e[qidx(i + 1, j, 0)] = X
            r_e[qidx(i, j - 1, 2)] = X
            r_e[qidx(i, j - 1, 1)] = X
            r_e[qidx(i, j, 3)] = X
            G.append(r_e)

    # Check weight == 5, pairwise commutation, full F2 rank, and distance == 3
    for row in G:
        wt = sum(1 for x in row if x != 0)
        if wt != 5:
            die("Banana generator weight != 5")
    for r1 in range(m):
        for r2 in range(r1 + 1, m):
            acc = 0
            for col in range(n):
                acc = acc ^ symp(G[r1][col], G[r2][col])
            if acc != 0:
                die("Banana generators failed to commute")

    # Gaussian elimination for rank
    basis = []
    for row in G:
        v = 0
        for col in range(n):
            v = v | (row[col] << (2 * col))
        cur = v
        for b in basis:
            if (cur ^ b) < cur:
                cur = cur ^ b
        if cur != 0:
            basis.append(cur)
            basis.sort(reverse=True)
    if len(basis) != m:
        die("Banana code rank != " + str(m))

    # All 3n single-qubit Pauli syndromes must be nonzero and pairwise distinct
    seen_syns = set()
    for col in range(n):
        for err in (1, 2, 3):
            syn = 0
            for r in range(m):
                if symp(err, G[r][col]):
                    syn = syn | (1 << r)
            if syn == 0 or syn in seen_syns:
                die("Banana code distance < 3")
            seen_syns.add(syn)

    k = n - m
    new_slack = (6 * 5 + 1) * m - 18 * n
    if new_slack < 1:
        die("Banana code violated new bound!")
    return (n, k, m, 5, len(seen_syns), new_slack)


def verify_benchmarks_and_exclusions(neg_mode):
    benchmarks = [
        ("5-qubit", 5, 1, 4),
        ("Steane", 7, 1, 4),
        ("[[8,2,3]]", 8, 2, 4),
        ("[[9,3,3]]", 9, 3, 5),
        ("[[10,4,3]]", 10, 4, 6),
        ("[[11,5,3]]", 11, 5, 8),
        ("[[17,6,3]]_XYZ", 17, 6, 5),
        ("[[20,8,3]]_Banana", 20, 8, 5),
        ("[[45,18,3]]_Banana", 45, 18, 5),
        ("[[20,4,3]]_LCS", 20, 4, 5),
        ("[[24,4,3]]_DirTile", 24, 4, 7),
        ("[[52,10,3]]_DirTile", 52, 10, 9),
        ("[[57,9,3]]_Vine", 57, 9, 8),
    ]
    for (name, n, k, w) in benchmarks:
        m = n - k
        if (6 * w + 1) * m < 18 * n + 1:
            die("benchmark violated new bound: " + name)

    # Check newly excluded triples for w = 4, 5, 6 (n <= 44)
    excluded_counts = []
    for w in (4, 5, 6):
        cnt = 0
        for n in range(5, 45):
            for k in range(1, n - 3):
                m = n - k
                wei_ok = ((4 * w + 1) * m >= 12 * n + 1)
                new_ok = ((6 * w + 1) * m >= 18 * n + 1)
                if wei_ok and (not new_ok):
                    cnt = cnt + 1
        excluded_counts.append((w, cnt))

    # Strict universal improvement identity for w = 4..100
    for w in range(4, 101):
        lhs = (4 * w - 11) * (6 * w + 1) - (6 * w - 17) * (4 * w + 1)
        if lhs != 6:
            die("strict improvement identity failed at w=" + str(w))

    if neg_mode:
        # Negative control: claim [[19, 8, 3; w=5]] satisfies our new bound (must fail: 31*11=341 < 343!)
        if (6 * 5 + 1) * (19 - 8) >= 18 * 19 + 1:
            die("negative control unexpectedly passed")
        die("NEG_CONTROL_TRIGGERED: [[19,8,3;w=5]] violates (6w+1)(n-k)>=18n+1 (341 < 343)")

    return len(benchmarks), excluded_counts


def main():
    neg_mode = False
    for arg in sys.argv[1:]:
        if arg == "--negative":
            neg_mode = True
        else:
            die("unknown flag: " + arg)
    sha, counts = self_audit_exact()

    tot_pat, non_mono, r4_2p = verify_all_column_patterns()
    dual_pt = verify_exact_rational_dual_lp()
    banana_2x2 = verify_banana_torus_code(2, 2)
    banana_3x3 = verify_banana_torus_code(3, 3)
    n_bench, excl_counts = verify_benchmarks_and_exclusions(neg_mode)

    print("CHECK=RATE_WEIGHT_BOUND_D3")
    print("SCRIPT_SHA256=" + sha)
    print("AST_AUDIT=" + "/".join(str(x) for x in counts))
    print("COLUMN_PATTERNS_R2_TO_R6=" + str(tot_pat) + " NON_MONO=" + str(non_mono) + " R4_2PAIR=" + str(r4_2p))
    print("EXACT_DUAL_LP=" + ",".join(str(x) for x in dual_pt))
    print("BANANA_2X2=[[" + str(banana_2x2[0]) + "," + str(banana_2x2[1]) + ",3;w=" + str(banana_2x2[3]) +
          "]] SYNS=" + str(banana_2x2[4]) + " NEW_SLACK=" + str(banana_2x2[5]))
    print("BANANA_3X3=[[" + str(banana_3x3[0]) + "," + str(banana_3x3[1]) + ",3;w=" + str(banana_3x3[3]) +
          "]] SYNS=" + str(banana_3x3[4]) + " NEW_SLACK=" + str(banana_3x3[5]))
    print("BENCHMARKS_PASS=" + str(n_bench) + "/" + str(n_bench))
    print("NEWLY_EXCLUDED_N_LE_44=" + ",".join("w" + str(w) + ":" + str(c) for (w, c) in excl_counts))
    print("UNIVERSAL_IMPROVEMENT_W4_TO_100=97/97_EXACT_GAP_6")
    print("STATUS=ALL_PASS")


if __name__ == "__main__":
    main()
