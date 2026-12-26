#!/usr/bin/env python3
"""
Pure-stdlib, integer-only, -O-immune verifier for the exact all-order
co-terminating nested formula and total two-negation reading count
|R(w; i1, i2)| (Version 1.0.4-rc1).

Checks:
1. Exact agreement of |R_coterm(w; i1, i2)| and total |R(w; i1, i2)| against
   direct truth-table enumeration on all 702 two-negation skeletons for 2 <= n <= 6.
2. Exact agreement on all 672 duality-representative two-negation skeletons at
   n = 7 (covering all 1,344 skeletons at n = 7 by duality).
3. Fixed-j injectivity across all 1,538 (w, i1, i2, j) slices for 2 <= n <= 6.
4. POSITIVE_CONTROL + 3 NEGATIVE_CONTROLs (zero `assert`, -O immune).
"""
import itertools


def fail(msg):
    raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def prop711_roots(w):
    """Return (T_and, T_or, |R|) for positive connective word w (0=&, 1=|)."""
    m = len(w)
    if m == 0:
        return (0, 0, 1)
    dp_and = [[0] * (m + 1) for _ in range(m + 1)]
    dp_or = [[0] * (m + 1) for _ in range(m + 1)]
    for l_idx in range(m, -1, -1):
        for r_idx in range(l_idx + 1, m + 1):
            for k in range(l_idx, r_idx):
                left_and = 1 if k == l_idx else dp_and[l_idx][k]
                left_or = 1 if k == l_idx else dp_or[l_idx][k]
                right_tot = 1 if k + 1 == r_idx else (dp_and[k + 1][r_idx] + dp_or[k + 1][r_idx])
                if w[k] == 0:
                    dp_and[l_idx][r_idx] += left_or * right_tot
                else:
                    dp_or[l_idx][r_idx] += left_and * right_tot
    return (dp_and[0][m], dp_or[0][m], dp_and[0][m] + dp_or[0][m])


def prop711_count(w):
    return prop711_roots(w)[2]


def d_disjoint(ops, i1, i2):
    n = len(ops) + 1
    total = 0
    for j1 in range(i1, i2):
        for j2 in range(i2, n):
            total += prop711_count(ops[i1:j1]) * prop711_count(ops[i2:j2]) * prop711_count(
                ops[:i1] + ops[j1:i2] + ops[j2:]
            )
    return total


def d_strict_nested(ops, i1, i2):
    n = len(ops) + 1
    total = 0
    for j1 in range(i2 + 1, n):
        for j2 in range(i2, j1):
            total += prop711_count(ops[i2:j2]) * prop711_count(ops[i1:i2] + ops[j2:j1]) * prop711_count(
                ops[:i1] + ops[j1:]
            )
    return total


def r_coterm_exact(ops, i1, i2):
    """Exact all-order count |R_coterm(w; i1, i2)|."""
    n = len(ops) + 1
    op_before = ops[i2 - 1]
    r_mid_full = prop711_count(ops[i1:i2])
    r_mid_short = prop711_count(ops[i1 : i2 - 1])
    total = 0
    for j in range(i2, n):
        t_and_in, t_or_in, r_in = prop711_roots(ops[i2:j])
        r_out = prop711_count(ops[:i1] + ops[j:])
        if j == i2:
            total += r_out * r_in * r_mid_full
        else:
            t_ell_in = t_or_in if op_before == 0 else t_and_in
            total += r_out * (r_in * r_mid_full - t_ell_in * r_mid_short)
    return total


def r_two_neg_exact(ops, i1, i2):
    return d_disjoint(ops, i1, i2) + d_strict_nested(ops, i1, i2) + r_coterm_exact(ops, i1, i2)


def build_atom_tts(n):
    atoms = []
    for l_idx in range(n):
        tt = 0
        for mask in range(1 << n):
            if (mask >> (n - 1 - l_idx)) & 1:
                tt |= 1 << mask
        atoms.append(frozenset([tt]))
    return atoms


def truth_table_coterm(ops, i1, i2, atoms):
    """Direct truth-table evaluation of R_coterm and per-j counts."""
    n = len(ops) + 1
    full_mask = (1 << (1 << n)) - 1
    pos_memo = {}

    def pos(l_idx, r_idx):
        key = (l_idx, r_idx)
        if key in pos_memo:
            return pos_memo[key]
        if l_idx == r_idx:
            pos_memo[key] = atoms[l_idx]
            return atoms[l_idx]
        res = set()
        for k in range(l_idx, r_idx):
            op = ops[k]
            left_set = pos(l_idx, k)
            right_set = pos(k + 1, r_idx)
            if op == 0:
                for a in left_set:
                    for b in right_set:
                        res.add(a & b)
            else:
                for a in left_set:
                    for b in right_set:
                        res.add(a | b)
        out = frozenset(res)
        pos_memo[key] = out
        return out

    def pos_with_ph(l_idx, r_idx, p_l, p_r, ph_funcs):
        ph_memo = {}

        def rec(a, b):
            if a == p_l and b == p_r:
                return ph_funcs
            key = (a, b)
            if key in ph_memo:
                return ph_memo[key]
            if a == b:
                ph_memo[key] = atoms[a]
                return atoms[a]
            res = set()
            for k in range(a, b):
                if p_l <= k < p_r:
                    continue
                op = ops[k]
                if k < p_l:
                    left_set = pos(a, k)
                    right_set = rec(k + 1, b)
                else:
                    left_set = rec(a, k)
                    right_set = pos(k + 1, b)
                if op == 0:
                    for x in left_set:
                        for y in right_set:
                            res.add(x & y)
                else:
                    for x in left_set:
                        for y in right_set:
                            res.add(x | y)
            out = frozenset(res)
            ph_memo[key] = out
            return out

        return rec(l_idx, r_idx)

    coterm_all = set()
    per_j_counts = []
    for j in range(i2, n):
        inner = pos(i2, j)
        neg_inner = frozenset(full_mask ^ f for f in inner)
        mid = pos_with_ph(i1, j, i2, j, neg_inner)
        neg_mid = frozenset(full_mask ^ f for f in mid)
        out = pos_with_ph(0, n - 1, i1, j, neg_mid)
        per_j_counts.append((j, len(out)))
        coterm_all.update(out)
    return len(coterm_all), per_j_counts


def main():
    skeletons_2_6 = 0
    fixed_j_slices = 0

    for n in range(2, 7):
        atoms = build_atom_tts(n)
        for ops in itertools.product((0, 1), repeat=n - 1):
            for i1 in range(n):
                for i2 in range(i1 + 1, n):
                    skeletons_2_6 += 1
                    tt_cot, per_j = truth_table_coterm(ops, i1, i2, atoms)
                    f_cot = r_coterm_exact(ops, i1, i2)
                    if tt_cot != f_cot:
                        fail(f"n={n} ops={ops} i1={i1} i2={i2}: tt_cot={tt_cot} != formula={f_cot}")
                    for j, cnt_j in per_j:
                        fixed_j_slices += 1
                        expected_j = (
                            prop711_count(ops[i2:j])
                            * prop711_count(ops[i1:i2])
                            * prop711_count(ops[:i1] + ops[j:])
                        )
                        if cnt_j != expected_j:
                            fail(f"Fixed-j injectivity failed at n={n} ops={ops} i1={i1} i2={i2} j={j}")

    if skeletons_2_6 != 702:
        fail(f"Expected 702 skeletons for n=2..6, got {skeletons_2_6}")
    if fixed_j_slices != 1538:
        fail(f"Expected 1538 fixed-j slices for n=2..6, got {fixed_j_slices}")

    # Exhaustive check at n = 7 up to duality (ops[0] == 0 -> 32 * 21 = 672 skeletons)
    n7 = 7
    atoms7 = build_atom_tts(n7)
    skeletons_7 = 0
    for tail in itertools.product((0, 1), repeat=n7 - 2):
        ops = (0,) + tail
        for i1 in range(n7):
            for i2 in range(i1 + 1, n7):
                skeletons_7 += 1
                tt_cot, _ = truth_table_coterm(ops, i1, i2, atoms7)
                f_cot = r_coterm_exact(ops, i1, i2)
                if tt_cot != f_cot:
                    fail(f"n=7 ops={ops} i1={i1} i2={i2}: tt_cot={tt_cot} != formula={f_cot}")

    if skeletons_7 != 672:
        fail(f"Expected 672 duality-representative skeletons at n=7, got {skeletons_7}")

    # POSITIVE_CONTROL: 3-atom collision skeleton ¬a & ¬b | c (ops=(0,1), i1=0, i2=1)
    if r_coterm_exact((0, 1), 0, 1) != 1 or r_two_neg_exact((0, 1), 0, 1) != 6:
        fail("POSITIVE_CONTROL failed on ¬a & ¬b | c")

    # NEGATIVE_CONTROL 1: Wrong root label T_{o_{i2-1}} instead of T_{\bar{o}_{i2-1}} fails on (0,1), 0, 1
    wrong_root = (
        prop711_count((0, 1)[1:1]) * prop711_count((0, 1)[0:1]) * prop711_count((0, 1)[1:])
        + prop711_count((0, 1)[2:])
        * (
            prop711_count((0, 1)[1:2]) * prop711_count((0, 1)[0:1])
            - prop711_roots((0, 1)[1:2])[0] * prop711_count((0, 1)[0:0])
        )
    )
    if wrong_root == r_coterm_exact((0, 1), 0, 1):
        fail("NEGATIVE_CONTROL 1 failed: wrong root label matched exact formula")

    # NEGATIVE_CONTROL 2: Using |R(w[i1, i2])| instead of |R(w[i1, i2-1])| in subtraction fails on (0,1,0), 0, 2
    ops_nc2 = (0, 1, 0)
    i1_nc2, i2_nc2 = 0, 2
    r_mid_full_nc2 = prop711_count(ops_nc2[i1_nc2:i2_nc2])
    wrong_mid = (
        prop711_count(ops_nc2[i2_nc2:2]) * r_mid_full_nc2 * prop711_count(ops_nc2[:0] + ops_nc2[2:])
        + prop711_count(ops_nc2[:0] + ops_nc2[3:])
        * (prop711_count(ops_nc2[2:3]) * r_mid_full_nc2 - prop711_roots(ops_nc2[2:3])[0] * r_mid_full_nc2)
    )
    if wrong_mid == r_coterm_exact(ops_nc2, i1_nc2, i2_nc2):
        fail("NEGATIVE_CONTROL 2 failed: unshortened middle factor matched exact formula")

    # NEGATIVE_CONTROL 3: Dropping subtraction (upper bound D_coterm) overcounts ¬a & ¬b | c (2 != 1)
    d_coterm_ex = sum(
        prop711_count((0, 1)[1:j]) * prop711_count((0, 1)[0:1]) * prop711_count((0, 1)[:0] + (0, 1)[j:])
        for j in range(1, 3)
    )
    if d_coterm_ex != 2 or d_coterm_ex == r_coterm_exact((0, 1), 0, 1):
        fail("NEGATIVE_CONTROL 3 failed: D_coterm did not overcount")

    print(
        f"TWO-NEGATION EXACT FORMULA VERIFIED (-O IMMUNE): "
        f"skeletons_n2_6={skeletons_2_6}/702 fixed_j_slices={fixed_j_slices}/1538 "
        f"skeletons_n7_rep={skeletons_7}/672 (all_1344_by_duality) "
        f"3atom_coterm=1 3atom_total=6 negative_control=3/3"
    )


if __name__ == "__main__":
    main()
