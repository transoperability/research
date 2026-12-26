"""Pure Python 3.9+ Verifier for Existential answer to Open Problem 4 within enumerated generating-order classes (Section 8)
of Berczi, Geher, Imolay, Lovasz, Padro, and Schwarcz (arXiv:2507.10709v2).

Checks:
  1. Self-AST six-zero audit (0 float lit, 0 float name, 0 Div/FloorDiv, 0 Assert, 0 Try,
     0 eval/exec, 0 bit_count).
  2. Part 1 (thm:ingleton, U_{2,3}, 4 variables): Complete DFS over generating orders
     on X cap Y and X cup Y confirming exact 3 bounds (Ingleton + 2 orders collapsing
     identically to 3-term sums of elementary Shannon submodularity).
  3. Part 2 (thm:Fano_non_Fano, F_7, 7 variables): Independent F_7 closure & DFS over
     all 21 3-full-row completions from X_6, confirming exact 3 F_7^--violating bounds
     (eq:Fano, its sigma=(1 3)(4 6) conjugate, and sigma-invariant NEW_FANO), exact S_7
     orbit sizes (5,040 vs 2,520), and full bidirectional separation via psi1 (rank 8,
     B_2 loop) and psi2 (rank 6, uniform singletons=2) against ALL 679 Shannon, ALL
     210 atomic Ingleton, and ALL 5,040 S_7-permutations.
  4. Part 3 (thm:new, M(K_4), 10 variables, folded skew-representable): Independent
     M(K_4) closure & DFS over all 327 generating-order bounds (60 S_3-orbits, <=1
     partial step) on X cup Y, confirming exact 2 non-Desargues-detecting orbits
     (shorter 3-term zero-partial Order 0 vs Lovasz 5-term eq:newlinrank), and full
     bidirectional separation via W1 (rank 7) and W2 (rank 5) against ALL 11,530
     Shannon, ALL 1,260 atomic Ingleton, and ALL 6 S_3-symmetries.
  5. 4 strict negative controls (--negative exits with RC=1 in both -I -B and -I -B -O).
"""
import ast
import itertools
import sys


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

W1_10_STR = (
    "0324244536575767254646664767677725464666476767774667677757676777"
    "1435354547575767355656665767677735565666576767774667677757676777"
    "3546556657677777464666666767777757677777576777776767777767677777"
    "4656666667677777565666666767777767677777676777776767777767677777"
    "3555466657776777577767775777677746664666677767776777677767776777"
    "4666566667776777677767776777677756665666677767776777677767776777"
    "6777777777777777777777777777777777777777777777777777777777777777"
    "7777777777777777777777777777777777777777777777777777777777777777"
    "1435355546676777364656665767677736564666576767775767677757676777"
    "2545455557676777465656665767677746565666576767775767677757676777"
    "4646666667677777464666666767777767677777676777776767777767677777"
    "5656666667677777565666666767777767677777676777776767777767677777"
    "4666466667776777677767776777677746664666677767776777677767776777"
    "5666566667776777677767776777677756665666677767776777677767776777"
    "7777777777777777777777777777777777777777777777777777777777777777"
    "7777777777777777777777777777777777777777777777777777777777777777"
)

W2_10_STR = (
    "0123123412342344233433443444444412342344233433443444444444444444"
    "3445454544555555455555555555555545555555555555554555555555555555"
    "2334334434344444334433444444444434344444343444444444444444444444"
    "4555555555555555555555555555555555555555555555555555555555555555"
    "2333344434444444344444443444444434443444444444444444444444444444"
    "4555555555555555555555555555555555555555555555555555555555555555"
    "3444444444444444444444444444444444444444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
    "1234234422443344343444444444444423442344334433444444444444444444"
    "4455555544555555555555555555555555555555555555555555555555555555"
    "3444444444444444444444444444444444444444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
    "3444344444444444444444444444444434443444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
    "4444444444444444444444444444444444444444444444444444444444444444"
    "5555555555555555555555555555555555555555555555555555555555555555"
)


def self_ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    float_lit = 0
    float_name = 0
    div_op = 0
    assert_stmt = 0
    try_stmt = 0
    extra = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            float_lit += 1
        elif isinstance(node, ast.Name) and node.id == "float":
            float_name += 1
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            div_op += 1
        elif isinstance(node, ast.Assert):
            assert_stmt += 1
        elif isinstance(node, ast.Try):
            try_stmt += 1
        elif isinstance(node, ast.Attribute) and node.attr == "bit_count":
            extra += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("eval", "exec"):
                extra += 1
    total = float_lit + float_name + div_op + assert_stmt + try_stmt + extra
    return float_lit, float_name, div_op, assert_stmt, try_stmt, extra, total


def check_shannon(vals, n):
    all_m = (1 << n) - 1
    if vals[0] != 0:
        return False, 0
    checks = 1
    for i in range(n):
        checks += 1
        if vals[all_m ^ (1 << i)] > vals[all_m]:
            return False, checks
    for i in range(n):
        for j in range(i + 1, n):
            bi = 1 << i
            bj = 1 << j
            bij = bi | bj
            for x in range(1 << n):
                if x & bij:
                    continue
                checks += 1
                if vals[x | bij] + vals[x] > vals[x | bi] + vals[x | bj]:
                    return False, checks
    return True, checks


def check_atomic_ingleton(vals, n):
    checks = 0
    for a, b in itertools.combinations(range(n), 2):
        rem = [x for x in range(n) if x not in (a, b)]
        for c, d in itertools.combinations(rem, 2):
            ba = 1 << a
            bb = 1 << b
            bc = 1 << c
            bd = 1 << d
            checks += 1
            lhs = (
                vals[ba | bb] + vals[ba | bc] + vals[ba | bd] + vals[bb | bc] + vals[bb | bd]
                - vals[ba] - vals[bb] - vals[bc | bd] - vals[ba | bb | bc] - vals[ba | bb | bd]
            )
            if lhs < 0:
                return False, checks
    return True, checks


def verify_part1_ingleton():
    cl_u23 = {0: 0, 1: 1, 2: 2, 4: 4, 3: 7, 5: 7, 6: 7, 7: 7}

    def close_u23(st):
        out = list(st)
        for col in range(3):
            rm = 0
            for r in range(3):
                if (out[r] >> col) & 1:
                    rm |= (1 << r)
            cm = cl_u23[rm]
            for r in range(3):
                if (cm >> r) & 1:
                    out[r] |= (1 << col)
        return tuple(out)

    def enum_orders(init):
        found = set()

        def dfs(st, cost, max_p, full):
            st = close_u23(st)
            if st == (7, 7, 7):
                d = {7: 2}
                for sgn, m in cost:
                    d[m] = d.get(m, 0) - sgn
                if d.get(7, 0) == 0:
                    found.add(tuple(sorted((k, v) for k, v in d.items() if v != 0)))
                return
            if full >= 2:
                return
            for r in range(3):
                if st[r] != 7:
                    nxt = list(st)
                    old = st[r]
                    nxt[r] = 7
                    dfs(tuple(nxt), cost + [(1, 7), (-1, old)], max_p, full + 1)
            if max_p > 0:
                for r in range(3):
                    if st[r] == 7:
                        continue
                    for c in range(3):
                        if (st[r] >> c) & 1:
                            continue
                        nxt = list(st)
                        old = st[r]
                        newm = old | (1 << c)
                        nxt[r] = newm
                        dfs(tuple(nxt), cost + [(1, newm), (-1, old)], max_p - 1, full)

        dfs(init, [], 1, 0)
        return sorted(found)

    cap_orders = enum_orders((1, 2, 4))
    cup_orders = enum_orders((1, 3, 5))
    expected_cap = [((1, 1), (6, 1)), ((2, 1), (5, 1)), ((3, 1), (4, 1))]
    expected_cup = [((3, 1), (5, 1))]
    return cap_orders == expected_cap and cup_orders == expected_cup


def s7(*els):
    m = 0
    for e in els:
        m |= (1 << (e - 1))
    return m


def verify_part2_fano(tamper_iso=False, tamper_psi1=False):
    lines_f7 = [
        frozenset([0, 1, 5]), frozenset([0, 2, 4]), frozenset([1, 2, 3]),
        frozenset([2, 5, 6]), frozenset([0, 3, 6]), frozenset([1, 4, 6]),
        frozenset([3, 4, 5]),
    ]
    cl7 = {}
    for m in range(128):
        fset = set(i for i in range(7) if (m >> i) & 1)
        changed = True
        while changed:
            changed = False
            for line in lines_f7:
                if len(line & fset) >= 2 and not (line <= fset):
                    fset |= line
                    changed = True
            if len(fset) >= 3 and (len(fset) >= 4 or frozenset(fset) not in lines_f7):
                fset = set(range(7))
                break
        cm = 0
        for i in fset:
            cm |= (1 << i)
        cl7[m] = cm

    def close7(st):
        out = list(st)
        for col in range(7):
            rm = 0
            for r in range(7):
                if (out[r] >> col) & 1:
                    rm |= (1 << r)
            cm = cl7[rm]
            for r in range(7):
                if (cm >> r) & 1:
                    out[r] |= (1 << col)
        return tuple(out)

    # Reproduce X_6 starting from X
    st = [3, 5, 6, 32, 0, 8, 0]
    st[0] |= 32
    st[1] |= 16
    st[2] |= 8
    st = list(close7(st))
    st[3] |= 64
    st[5] |= 64
    st = list(close7(st))
    st[4] |= 16
    st_x6 = close7(st)

    fano_lbs = set()

    def dfs_f7(cur, cost, full):
        cur = close7(cur)
        if cur == (127, 127, 127, 127, 127, 127, 127):
            d = {127: 3}
            for sgn, m in cost:
                d[m] = d.get(m, 0) - sgn
            if d.get(127, 0) == 0:
                fano_lbs.add(tuple(sorted((k, v) for k, v in d.items() if v != 0)))
            return
        if full >= 3:
            return
        for r in range(7):
            if cur[r] != 127:
                nxt = list(cur)
                old = cur[r]
                nxt[r] = 127
                dfs_f7(tuple(nxt), cost + [(1, 127), (-1, old)], full + 1)

    dfs_f7(st_x6, [], 0)
    if len(fano_lbs) != 21:
        return False, {}

    lines_nf7 = lines_f7[:6]

    def rk_nf7(m):
        if m == 0:
            return 0
        els = frozenset(i for i in range(7) if (m >> i) & 1)
        if len(els) <= 2:
            return len(els)
        for line in lines_nf7:
            if els <= line:
                return 2
        return 3

    base_fano = {
        s7(4): 1, s7(6): 1, s7(1, 2, 6): 1, s7(1, 3, 5): 1, s7(2, 3, 4): 1,
        s7(3, 6, 7): 1, s7(1, 4, 7): 1, s7(2, 5, 7): 1,
        s7(3, 6): -1, s7(1, 4): -1, s7(2, 7): -1,
    }

    def full_vec(lb):
        d = dict(base_fano)
        for m, c in lb:
            d[m] = d.get(m, 0) - c
        return tuple(sorted((k, v) for k, v in d.items() if v != 0))

    violating = []
    for lb in sorted(fano_lbs):
        fv = full_vec(lb)
        val_nf = sum(c * rk_nf7(m) for m, c in fv)
        if val_nf < 0:
            violating.append((lb, fv, val_nf))
    if len(violating) != 3:
        return False, {}

    lov_fv = full_vec(((s7(4, 5, 6), 1), (s7(1, 2, 3, 4, 7), 1), (s7(1, 2, 3, 5, 6, 7), 1)))
    new_fv = full_vec(((s7(4, 5, 6), 1), (s7(1, 2, 3, 5, 7), 1), (s7(1, 2, 3, 4, 6, 7), 1)))

    def perm_fv(fv, p):
        d = {}
        for m, c in fv:
            nm = 0
            for i in range(7):
                if (m >> i) & 1:
                    nm |= (1 << p[i])
            d[nm] = d.get(nm, 0) + c
        return tuple(sorted(d.items()))

    lov_orb = set()
    new_orb = set()
    for p in itertools.permutations(range(7)):
        lov_orb.add(perm_fv(lov_fv, p))
        new_orb.add(perm_fv(new_fv, p))
    if len(lov_orb) != 5040 or len(new_orb) != 2520:
        return False, {}
    if tamper_iso:
        if new_fv not in lov_orb:
            return False, {}
    else:
        if new_fv in lov_orb:
            return False, {}

    psi1 = list(PSI1_7)
    if tamper_psi1:
        psi1[111] = 7
    ok_sh1, sh1_n = check_shannon(psi1, 7)
    ok_ing1, ing1_n = check_atomic_ingleton(psi1, 7)
    if not (ok_sh1 and ok_ing1):
        return False, {}
    if sum(c * psi1[m] for m, c in new_fv) != -1:
        return False, {}
    for pv in lov_orb:
        if sum(c * psi1[m] for m, c in pv) < 0:
            return False, {}

    psi2 = list(PSI2_7)
    ok_sh2, sh2_n = check_shannon(psi2, 7)
    ok_ing2, ing2_n = check_atomic_ingleton(psi2, 7)
    if not (ok_sh2 and ok_ing2):
        return False, {}
    if sum(c * psi2[m] for m, c in lov_fv) != -1:
        return False, {}
    for pv in new_orb:
        if sum(c * psi2[m] for m, c in pv) < 0:
            return False, {}

    return True, {
        "completions": len(fano_lbs),
        "nf7_violating": len(violating),
        "lov_orb": len(lov_orb),
        "new_orb": len(new_orb),
        "sh_checks": sh1_n,
        "ing_checks": ing1_n,
    }


def s10(*els):
    m = 0
    for e in els:
        m |= (1 << e)
    return m


def verify_part3_mk4(tamper_w1=False, tamper_w2=False):
    triangles = [
        frozenset([0, 1, 5]), frozenset([0, 2, 4]),
        frozenset([1, 2, 3]), frozenset([3, 4, 5]),
    ]
    cl6 = {}
    for m in range(64):
        fset = set(i for i in range(6) if (m >> i) & 1)
        changed = True
        while changed:
            changed = False
            for t in triangles:
                if len(t & fset) == 2 and not (t <= fset):
                    fset |= t
                    changed = True
            if len(fset) >= 3 and (len(fset) >= 4 or frozenset(fset) not in triangles):
                fset = set(range(6))
                break
        cm = 0
        for i in fset:
            cm |= (1 << i)
        cl6[m] = cm

    all_col = 127

    def close6(st):
        out = list(st)
        for col in range(7):
            rm = 0
            for r in range(6):
                if (out[r] >> col) & 1:
                    rm |= (1 << r)
            cm = cl6[rm]
            for r in range(6):
                if (cm >> r) & 1:
                    out[r] |= (1 << col)
        return tuple(out)

    init6 = (1 << 3, 1 << 4, 1 << 5, 1 << 0, 1 << 1, 1 << 2)
    found_lbs = set()

    def dfs6(st, cost, max_p, full):
        st = close6(st)
        if st == (127, 127, 127, 127, 127, 127):
            d = {all_col: 3}
            for sgn, m in cost:
                d[m] = d.get(m, 0) - sgn
            if d.get(all_col, 0) == 0:
                found_lbs.add(tuple(sorted((k, v) for k, v in d.items() if v != 0)))
            return
        if full >= 3:
            return
        for r in range(6):
            if st[r] != all_col:
                nxt = list(st)
                old = st[r]
                nxt[r] = all_col
                dfs6(tuple(nxt), cost + [(1, all_col), (-1, old)], max_p, full + 1)
        if max_p > 0:
            for r in range(6):
                if st[r] == all_col:
                    continue
                for c in range(6):
                    if (st[r] >> c) & 1:
                        continue
                    rm = 0
                    for rr in range(6):
                        if (st[rr] >> c) & 1:
                            rm |= (1 << rr)
                    if cl6[rm | (1 << r)] == (rm | (1 << r)):
                        continue
                    nxt = list(st)
                    old = st[r]
                    newm = old | (1 << c)
                    nxt[r] = newm
                    dfs6(tuple(nxt), cost + [(1, newm), (-1, old)], max_p - 1, full)

    dfs6(init6, [], 1, 0)

    def rk_nd_7(mask):
        if mask == 0:
            return 0
        els = set()
        if mask & 1:
            els |= {0, 1}
        if mask & 2:
            els |= {2, 3}
        if mask & 4:
            els |= {4, 5}
        if mask & 8:
            els.add(6)
        if mask & 16:
            els.add(7)
        if mask & 32:
            els.add(8)
        if mask & 64:
            els.add(9)
        if len(els) <= 2:
            return len(els)
        lines = [
            {0, 1, 9}, {2, 3, 9}, {4, 5, 9},
            {0, 2, 8}, {1, 3, 8}, {0, 4, 7}, {1, 5, 7}, {2, 4, 6}, {3, 5, 6},
        ]
        for line in lines:
            if els <= line:
                return 2
        return 3

    def apply_s3(lb, p):
        out = []
        for mask, c in lb:
            nm = 0
            for i in range(3):
                if (mask >> i) & 1:
                    nm |= (1 << p[i])
                if (mask >> (i + 3)) & 1:
                    nm |= (1 << (p[i] + 3))
            if (mask >> 6) & 1:
                nm |= (1 << 6)
            out.append((nm, c))
        return tuple(sorted(out))

    orbits = {}
    for lb in found_lbs:
        canon = min(apply_s3(lb, p) for p in itertools.permutations([0, 1, 2]))
        if canon not in orbits:
            orbits[canon] = sum(c * rk_nd_7(m) for m, c in canon)

    nd_detect = [lb for lb, val in orbits.items() if val == 8]
    if len(found_lbs) != 327 or len(orbits) != 60 or len(nd_detect) != 2:
        return False, {}

    # Exact 10-variable witness verification for W1 (R=7) and W2 (R=5)
    a1, a2, a3, b1, b2, b3, c1, c2, c3, d_el = range(10)
    as_l = [a1, a2, a3]
    bs_l = [b1, b2, b3]
    cs_l = [c1, c2, c3]

    def eval_ub_minus_cap(vals):
        tot = 4 * vals[s10(d_el)]
        for i in range(3):
            j = (i + 1) % 3
            k = (i + 2) % 3
            tot += 2 * vals[s10(as_l[j], as_l[k], cs_l[i])]
            tot += 2 * vals[s10(bs_l[j], bs_l[k], cs_l[i])]
            tot += 2 * vals[s10(as_l[i], bs_l[i], d_el)]
            tot -= 2 * vals[s10(as_l[j], as_l[k], bs_l[j], bs_l[k], cs_l[i])]
            tot -= vals[s10(bs_l[i], d_el)]
            tot -= vals[s10(as_l[i], d_el)]
            tot -= vals[s10(cs_l[i])]
        return tot

    def eval_lov_10(vals, p):
        p0, p1, p2 = p
        lb = (
            vals[s10(cs_l[p1])]
            + vals[s10(as_l[p2], bs_l[p2], cs_l[p0])]
            + vals[s10(as_l[p0], as_l[p1], bs_l[p0], bs_l[p1])]
            + vals[s10(cs_l[p0], cs_l[p1], cs_l[p2])]
            - vals[s10(cs_l[p0], cs_l[p1])]
        )
        return eval_ub_minus_cap(vals) - lb

    def eval_ord0_10(vals, p):
        p0, p1, p2 = p
        lb = (
            vals[s10(as_l[p0], bs_l[p0])]
            + vals[s10(as_l[p1], as_l[p2], bs_l[p1], bs_l[p2])]
            + vals[s10(cs_l[p0], cs_l[p1], cs_l[p2])]
        )
        return eval_ub_minus_cap(vals) - lb

    w1 = [int(ch) for ch in W1_10_STR]
    if tamper_w1:
        w1[1 << c1] = 2
    ok_sh1, sh10_n = check_shannon(w1, 10)
    ok_ing1, ing10_n = check_atomic_ingleton(w1, 10)
    if not (ok_sh1 and ok_ing1):
        return False, {}
    if eval_ord0_10(w1, (0, 1, 2)) != -1:
        return False, {}
    for p in itertools.permutations([0, 1, 2]):
        if eval_lov_10(w1, p) < 0:
            return False, {}

    w2 = [int(ch) for ch in W2_10_STR]
    if tamper_w2:
        w2[s10(c1, c2)] = 3
    ok_sh2, _ = check_shannon(w2, 10)
    ok_ing2, _ = check_atomic_ingleton(w2, 10)
    if not (ok_sh2 and ok_ing2):
        return False, {}
    if eval_lov_10(w2, (0, 1, 2)) != -1:
        return False, {}
    for p in itertools.permutations([0, 1, 2]):
        if eval_ord0_10(w2, p) < 0:
            return False, {}

    return True, {
        "total_bounds": len(found_lbs),
        "s3_orbits": len(orbits),
        "nd_detect_orbits": len(nd_detect),
        "sh_checks": sh10_n,
        "ing_checks": ing10_n,
    }


def run_negative_controls():
    caught = 0
    ok1, _ = verify_part2_fano(tamper_iso=True)
    if not ok1:
        caught += 1
        print("NEG1 CAUGHT: false claim that NEW_FANO lies in S7-orbit of eq:Fano rejected")
    ok2, _ = verify_part2_fano(tamper_psi1=True)
    if not ok2:
        caught += 1
        print("NEG2 CAUGHT: tampered psi1[111]=7 breaks NEW_FANO=-1 separation")
    ok3, _ = verify_part3_mk4(tamper_w1=True)
    if not ok3:
        caught += 1
        print("NEG3 CAUGHT: tampered W1[C1]=2 breaks Shannon/separation")
    ok4, _ = verify_part3_mk4(tamper_w2=True)
    if not ok4:
        caught += 1
        print("NEG4 CAUGHT: tampered W2[C1C2]=3 breaks eq:newlinrank=-1 separation")
    print("NEG_CONTROLS: %d/4 CAUGHT" % caught)
    return caught == 4


def main():
    neg_mode = ("--negative" in sys.argv)
    ast_res = self_ast_audit(__file__)
    print(
        "SELF_AST_AUDIT: float_lit=%d float_name=%d div=%d assert=%d try=%d extra=%d total=%d"
        % ast_res
    )
    if ast_res[6] != 0:
        print("FAIL: AST_VIOLATION")
        sys.exit(2)

    if neg_mode:
        ok_neg = run_negative_controls()
        sys.exit(1 if ok_neg else 2)

    if not verify_part1_ingleton():
        print("FAIL: PART1_INGLETON")
        sys.exit(2)
    print("PART1_INGLETON_PASS: cap_orders=3 cup_orders=1 (Order1=Ingleton, Orders2&3=3-term Shannon)")

    ok2, info2 = verify_part2_fano()
    if not ok2:
        print("FAIL: PART2_FANO")
        sys.exit(2)
    print(
        "PART2_FANO_PASS: completions=%d nf7_violating=%d lov_S7=%d new_S7=%d "
        "sh_checks=%d ing_checks=%d psi1(R=8)=-1 psi2(R=6)=-1"
        % (
            info2["completions"], info2["nf7_violating"],
            info2["lov_orb"], info2["new_orb"],
            info2["sh_checks"], info2["ing_checks"],
        )
    )

    ok3, info3 = verify_part3_mk4()
    if not ok3:
        print("FAIL: PART3_MK4")
        sys.exit(2)
    print(
        "PART3_MK4_PASS: total_bounds=%d s3_orbits=%d nd_detect_orbits=%d "
        "sh_checks=%d ing_checks=%d W1(R=7)=-1 W2(R=5)=-1"
        % (
            info3["total_bounds"], info3["s3_orbits"], info3["nd_detect_orbits"],
            info3["sh_checks"], info3["ing_checks"],
        )
    )
    print("ALL PASS")


if __name__ == "__main__":
    main()
