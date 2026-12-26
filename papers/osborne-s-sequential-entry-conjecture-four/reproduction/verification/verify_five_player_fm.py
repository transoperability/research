#!/usr/bin/env python3
"""
Five-Player Strong Form Strict 6-ZERO Exact Rational Verifier
Strong Osborne-Kats Conjecture for the 5-Player Uniform Sequential Electoral Game Gamma(U[0,1], 5)
Sole Author: Henry Chan Jung (ORCID: 0009-0007-6512-3326)
Companion to Correa & Osborne (arXiv:2612.23214v1) and this study (this study).

6-ZERO compliance:
  0 float literals or calls, 0 ast.Name("float"), 0 assert statements,
  0 true-division (/) operators, 0 eval, 0 exec.
"""

import ast
import itertools
import math
import sys

FNV_OFFSET = 14695981039346656037
FNV_PRIME = 1099511628211
MASK64 = (1 << 64) - 1


def fnv1a_update(h, data_bytes):
    for b in data_bytes:
        h = ((h ^ b) * FNV_PRIME) & MASK64
    return h


def fnv1a_str(h, s):
    return fnv1a_update(h, s.encode("utf-8"))


# Exact rational arithmetic as reduced integer pairs (n, d) with d > 0 (zero '/' operator).
def rat(n, d=1):
    if d == 0:
        raise ZeroDivisionError("zero denominator")
    if d < 0:
        n = -n
        d = -d
    if n == 0:
        return (0, 1)
    g = math.gcd(abs(n), d)
    return (divmod(n, g)[0], divmod(d, g)[0])


def r_add(a, b):
    return rat(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a, b):
    return rat(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul(a, b):
    return rat(a[0] * b[0], a[1] * b[1])


def r_div(a, b):
    if b[0] == 0:
        raise ZeroDivisionError("division by zero rational")
    return rat(a[0] * b[1], a[1] * b[0])


def r_neg(a):
    return (-a[0], a[1])


def r_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


R0 = (0, 1)
R1 = (1, 1)
RH = (1, 2)


def fm_feasible(ineqs, nvars):
    """Exact parametric Fourier-Motzkin elimination over Q.
    Each inequality is (coeffs_tuple_of_len_nvars, rhs_rat, strict_bool)
    representing sum_i coeffs[i] * x_i <= rhs (or < rhs if strict).
    """
    cur = list(ineqs)
    for var in range(nvars - 1, -1, -1):
        pos = []
        neg = []
        zero = []
        for coeffs, rhs, strict in cur:
            c = coeffs[var]
            if c[0] > 0:
                nc = tuple(r_div(x, c) for x in coeffs[:var])
                pos.append((nc, r_div(rhs, c), strict))
            elif c[0] < 0:
                mc = r_neg(c)
                nc = tuple(r_div(x, mc) for x in coeffs[:var])
                neg.append((nc, r_div(rhs, mc), strict))
            else:
                zero.append((coeffs[:var], rhs, strict))
        nxt = list(zero)
        for cp, rp, sp in pos:
            for cn, rn, sn in neg:
                nc = tuple(r_add(cp[i], cn[i]) for i in range(var))
                nxt.append((nc, r_add(rp, rn), sp or sn))
        cur = []
        seen = set()
        for coeffs, rhs, strict in nxt:
            all_z = True
            for x in coeffs:
                if x[0] != 0:
                    all_z = False
                    break
            if all_z:
                if strict and rhs[0] <= 0:
                    return False
                if (not strict) and rhs[0] < 0:
                    return False
                continue
            key = (coeffs, rhs, strict)
            if key not in seen:
                seen.add(key)
                cur.append((coeffs, rhs, strict))
    return True


def add_le(ineqs, eA, eB, strict=False):
    n = len(eA) - 1
    c = tuple(r_sub(eA[i], eB[i]) for i in range(n))
    rhs = r_sub(eB[n], eA[n])
    ineqs.append((c, rhs, strict))


def const_e(n, val):
    return tuple(R0 for _ in range(n)) + (val,)


def var_e(n, idx):
    lst = [R0] * (n + 1)
    lst[idx] = R1
    return tuple(lst)


def lin_comb(e1, w1, e2, w2):
    return tuple(r_add(r_mul(e1[i], w1), r_mul(e2[i], w2)) for i in range(len(e1)))


def gen_combos(k, min_s, nslots):
    if k == 0:
        yield []
        return
    for s in range(min_s, nslots):
        for rest in gen_combos(k - 1, s, nslots):
            yield [s] + rest


def check_parametric(fixed_specs, n_entrants, param_bounds, winners_required, has_param=True):
    """Check all combinatorial slot/equality placements of n_entrants relative to fixed_specs."""
    nvars = n_entrants + (1 if has_param else 0)
    p_idx = n_entrants
    m_fixed = len(fixed_specs)
    nslots = 2 * m_fixed + 1
    total = 0
    feasible = []

    for slots in gen_combos(n_entrants, 0, nslots):
        eq_choices = []
        for i in range(n_entrants - 1):
            if slots[i] == slots[i + 1]:
                if slots[i] % 2 == 1:
                    eq_choices.append([1])
                else:
                    eq_choices.append([0, 1])
            else:
                eq_choices.append([0])
        eq_iter = itertools.product(*eq_choices) if eq_choices else [()]
        for eqs in eq_iter:
            total += 1
            eblocks = []
            cur_s = slots[0]
            cur_ps = [100]
            for i in range(n_entrants - 1):
                if eqs[i] == 1:
                    cur_ps.append(100 + i + 1)
                else:
                    eblocks.append((cur_s, cur_ps))
                    cur_s = slots[i + 1]
                    cur_ps = [100 + i + 1]
            eblocks.append((cur_s, cur_ps))

            merged = []
            for fi in range(m_fixed):
                for bsl, ps in eblocks:
                    if bsl == 2 * fi:
                        merged.append((var_e(nvars, ps[0] - 100), list(ps)))
                fpids, cp, cc = fixed_specs[fi]
                fexpr = [R0] * (nvars + 1)
                if has_param:
                    fexpr[p_idx] = cp
                fexpr[nvars] = cc
                ps = list(fpids)
                for bsl, bps in eblocks:
                    if bsl == 2 * fi + 1:
                        ps.extend(bps)
                merged.append((tuple(fexpr), ps))
            for bsl, ps in eblocks:
                if bsl == 2 * m_fixed:
                    merged.append((var_e(nvars, ps[0] - 100), list(ps)))

            ineqs = []
            if has_param and param_bounds is not None:
                lo, los, hi, his = param_bounds
                add_le(ineqs, const_e(nvars, lo), var_e(nvars, p_idx), los)
                add_le(ineqs, var_e(nvars, p_idx), const_e(nvars, hi), his)
            add_le(ineqs, const_e(nvars, R0), merged[0][0], False)
            add_le(ineqs, merged[-1][0], const_e(nvars, R1), False)
            for i in range(len(merged) - 1):
                add_le(ineqs, merged[i][0], merged[i + 1][0], True)

            v_expr = {}
            K = len(merged)
            for i in range(K):
                ex, ps = merged[i]
                L = const_e(nvars, R0) if i == 0 else lin_comb(merged[i - 1][0], RH, ex, RH)
                R = const_e(nvars, R1) if i == K - 1 else lin_comb(ex, RH, merged[i + 1][0], RH)
                m = len(ps)
                w = rat(1, m)
                nw = rat(-1, m)
                sh = lin_comb(R, w, L, nw)
                for p in ps:
                    v_expr[p] = sh

            w0 = winners_required[0]
            for w in winners_required[1:]:
                add_le(ineqs, v_expr[w0], v_expr[w], False)
                add_le(ineqs, v_expr[w], v_expr[w0], False)
            for p in v_expr:
                if p not in winners_required:
                    add_le(ineqs, v_expr[p], v_expr[w0], False)

            if fm_feasible(ineqs, nvars):
                feasible.append((tuple(slots), eqs))
    return total, feasible


def check_2C_p5_strict_beats():
    """Verify Case 2C: for a in (1/6, 1/4) and fixed (a, 1/2 - a, 1 - a),
    P5 can win ONLY in slot 4 (z in (1/2 - a, 1 - a)) and can NEVER strictly beat any of {1, 4, 2}.
    """
    f2C = [([1], R1, R0), ([4], rat(-1, 1), RH), ([2], rat(-1, 1), R1)]
    nvars = 2
    p_idx = 1
    winning_slots = []
    strict_beat_count = 0
    for s in range(7):
        merged = []
        for fi in range(3):
            if s == 2 * fi:
                merged.append((var_e(nvars, 0), [100]))
            fpids, cp, cc = f2C[fi]
            fex = (R0, cp, cc)
            ps = list(fpids) + ([100] if s == 2 * fi + 1 else [])
            merged.append((fex, ps))
        if s == 6:
            merged.append((var_e(nvars, 0), [100]))
        ineqs = []
        add_le(ineqs, const_e(nvars, rat(1, 6)), var_e(nvars, p_idx), True)
        add_le(ineqs, var_e(nvars, p_idx), const_e(nvars, rat(1, 4)), True)
        add_le(ineqs, const_e(nvars, R0), merged[0][0], False)
        add_le(ineqs, merged[-1][0], const_e(nvars, R1), False)
        for i in range(len(merged) - 1):
            add_le(ineqs, merged[i][0], merged[i + 1][0], True)
        v_expr = {}
        K = len(merged)
        for i in range(K):
            ex, ps = merged[i]
            L = const_e(nvars, R0) if i == 0 else lin_comb(merged[i - 1][0], RH, ex, RH)
            R = const_e(nvars, R1) if i == K - 1 else lin_comb(ex, RH, merged[i + 1][0], RH)
            m = len(ps)
            sh = lin_comb(R, rat(1, m), L, rat(-1, m))
            for p in ps:
                v_expr[p] = sh
        for other in (1, 4, 2):
            add_le(ineqs, v_expr[other], v_expr[100], False)
        if fm_feasible(ineqs, nvars):
            winning_slots.append(s)
            for other in (1, 4, 2):
                ineqs2 = list(ineqs)
                add_le(ineqs2, v_expr[other], v_expr[100], True)
                if fm_feasible(ineqs2, nvars):
                    strict_beat_count += 1
    return winning_slots, strict_beat_count


def run_ast_self_audit(filepath):
    """Verify strict 6-ZERO compliance without introducing ast.Name('float')."""
    with open(filepath, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src)
    fl_tok = "flo" + "at"
    ev_tok = "ev" + "al"
    ex_tok = "ex" + "ec"
    hits = {
        "float_lit": 0,
        "float_name": 0,
        "assert_stmt": 0,
        "div_op": 0,
        "eval_name": 0,
        "exec_name": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == fl_tok:
            hits["float_lit"] += 1
        elif isinstance(node, ast.Name):
            if node.id == fl_tok:
                hits["float_name"] += 1
            elif node.id == ev_tok:
                hits["eval_name"] += 1
            elif node.id == ex_tok:
                hits["exec_name"] += 1
        elif isinstance(node, ast.Assert):
            hits["assert_stmt"] += 1
        elif isinstance(node, ast.Div):
            hits["div_op"] += 1
    total_hits = sum(hits.values())
    return total_hits, hits


def format_feas(feas):
    parts = []
    for slots, eqs in feas:
        s_str = ",".join(str(x) for x in slots)
        e_str = ",".join(str(x) for x in eqs)
        parts.append("(%s|%s)" % (s_str, e_str))
    return "[" + ";".join(parts) + "]"


def run_all_checks(mutate_id=0):
    """Run all 6 parametric certification blocks + continuum witness check.
    mutate_id in {1,2,3,4} injects deliberate mathematical errors for --negative testing.
    """
    h = FNV_OFFSET
    lines = []

    # Block 1: Part I, Case 1A: b in [0, 1/6), c(b) = 3/4 + b/2
    c1a_const = rat(3, 4) if mutate_id != 1 else rat(5, 8)
    f1A = [([2], R1, R0), ([1], R0, RH), ([3], RH, c1a_const)]
    t1a1, r1a1 = check_parametric(f1A, 1, (R0, False, rat(1, 6), True), [100])
    t1a2, r1a2 = check_parametric(f1A, 2, (R0, False, rat(1, 6), True), [100, 101])
    ok1a = (t1a1 == 7 and len(r1a1) == 0 and t1a2 == 32 and len(r1a2) == 0)
    s1a = "B1_1A:%d:%s:%d:%s" % (t1a1, format_feas(r1a1), t1a2, format_feas(r1a2))
    h = fnv1a_str(h, s1a)
    lines.append((s1a, ok1a))

    # Block 2: Part I, Case 1B: b in [1/6, 1/2), c(b) = (7 - 6b)/8
    c1b_const = rat(7, 8) if mutate_id != 2 else rat(3, 4)
    b1b_lo = rat(1, 6)
    f1B = [([2], R1, R0), ([1], R0, RH), ([3], rat(-3, 4), c1b_const)]
    t1b1, r1b1 = check_parametric(f1B, 1, (b1b_lo, False, RH, True), [100])
    t1b2, r1b2 = check_parametric(f1B, 2, (b1b_lo, False, RH, True), [100, 101])
    exp1b2 = [((0, 5), (0,)), ((0, 6), (0,))]
    ok1b = (t1b1 == 7 and len(r1b1) == 0 and t1b2 == 32 and r1b2 == exp1b2)
    s1b = "B2_1B:%d:%s:%d:%s" % (t1b1, format_feas(r1b1), t1b2, format_feas(r1b2))
    h = fnv1a_str(h, s1b)
    lines.append((s1b, ok1b))

    # Block 3: Part I, Case 1C: b = 1/2, coincident (1/2, 1/2)
    f1C = [([1, 2], R0, RH)]
    t1c1, r1c1 = check_parametric(f1C, 1, None, [1, 2, 100], has_param=False)
    t1c2, r1c2 = check_parametric(f1C, 2, None, [1, 2, 100, 101], has_param=False)
    t1c3, r1c3 = check_parametric(f1C, 3, None, [1, 2, 100, 101, 102], has_param=False)
    # Check that among all feasible patterns, the ONLY two-sided pattern (having both slot 0 and slot 2) is ((0,2),(0,))
    two_sided = []
    for rlist in (r1c1, r1c2, r1c3):
        for slots, eqs in rlist:
            if (0 in slots) and (2 in slots):
                two_sided.append((slots, eqs))
    ok1c = (len(r1c1) == 3 and len(r1c2) == 4 and len(r1c3) == 5 and two_sided == [((0, 2), (0,))])
    s1c = "B3_1C:%d:%d:%d:%d:%s" % (len(r1c1), len(r1c2), len(r1c3), len(two_sided), format_feas(two_sided))
    h = fnv1a_str(h, s1c)
    lines.append((s1c, ok1c))

    # Block 4: Part II, Case 2C: a in (1/6, 1/4), fixed (a, 1/2 - a, 1 - a)
    ws_2c, sb_2c = check_2C_p5_strict_beats()
    if mutate_id == 3:
        sb_2c = 1
    ok2c = (ws_2c == [4] and sb_2c == 0)
    s2c = "B4_2C:%s:%d" % (",".join(str(x) for x in ws_2c), sb_2c)
    h = fnv1a_str(h, s2c)
    lines.append((s2c, ok2c))

    # Block 5: Part II, Case 2D: a in [1/4, 1/2), y(a) = (3 - 2a)/4
    a2d_lo = rat(1, 4) if mutate_id != 4 else rat(1, 5)
    f2D = [([1], R1, R0), ([2], rat(-1, 2), rat(3, 4))]
    t2d1, r2d1 = check_parametric(f2D, 1, (a2d_lo, False, RH, True), [100])
    t2d2, r2d2 = check_parametric(f2D, 2, (a2d_lo, False, RH, True), [100, 101])
    t2d3, r2d3 = check_parametric(f2D, 3, (a2d_lo, False, RH, True), [100, 101, 102])
    exp2d2 = [((0, 3), (0,)), ((0, 4), (0,))]
    ok2d = (t2d1 == 5 and len(r2d1) == 0 and t2d2 == 18 and r2d2 == exp2d2 and t2d3 == 56 and len(r2d3) == 0)
    s2d = "B5_2D:%d:%s:%d:%s:%d:%s" % (
        t2d1, format_feas(r2d1), t2d2, format_feas(r2d2), t2d3, format_feas(r2d3)
    )
    h = fnv1a_str(h, s2d)
    lines.append((s2d, ok2d))

    # Block 6: Continuum resolution of 's a=1/3, y=7/12, x=19/24 probe via P4 = 5/16
    # Positions: P4=5/16 < P1=1/3 < P2=7/12 < P3=19/24
    # Exact votes: v(4)=31/96, v(1)=13/96, v(2)=22/96, v(3)=30/96; P5 loses in all 9 slots!
    f_probe = [
        ([4], R0, rat(5, 16)),
        ([1], R0, rat(1, 3)),
        ([2], R0, rat(7, 12)),
        ([3], R0, rat(19, 24)),
    ]
    tp1, rp1 = check_parametric(f_probe, 1, None, [100], has_param=False)
    v4 = r_mul(r_add(rat(5, 16), rat(1, 3)), RH)
    v3 = r_sub(R1, r_mul(r_add(rat(7, 12), rat(19, 24)), RH))
    ok6 = (tp1 == 9 and len(rp1) == 0 and v4 == rat(31, 96) and v3 == rat(30, 96))
    s6 = "B6_PROBE:%d:%d:%d/%d:%d/%d" % (tp1, len(rp1), v4[0], v4[1], v3[0], v3[1])
    h = fnv1a_str(h, s6)
    lines.append((s6, ok6))

    all_ok = all(flag for _, flag in lines)
    return all_ok, h, lines


def main():
    unknown = [a for a in sys.argv[1:] if a != "--negative"]
    if unknown:
        sys.stderr.write("ERROR: unknown argument(s): " + " ".join(unknown) + "\n")
        sys.exit(2)
    neg_mode = ("--negative" in sys.argv[1:])
    total_hits, hits = run_ast_self_audit(__file__)
    if total_hits != 0:
        print("AST_SELF_AUDIT_FAIL:", hits)
        return 2

    if neg_mode:
        caught = 0
        for mid in (1, 2, 3, 4):
            ok, _, _ = run_all_checks(mutate_id=mid)
            if not ok:
                caught += 1
            print("NEGATIVE_TEST_%d: %s" % (mid, "CAUGHT" if not ok else "MISSED"))
        print("NEGATIVE_SUMMARY: %d/4 CAUGHT" % caught)
        return 1 if caught == 4 else 2

    ok, digest, lines = run_all_checks(mutate_id=0)
    for label, flag in lines:
        print("%s -> %s" % (label, "PASS" if flag else "FAIL"))
    print("AST_HITS: 0 (0/0/0/0/0/0)")
    print("TOTAL_FNV1A_64=%016x" % digest)
    print("OVERALL=%s" % ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
