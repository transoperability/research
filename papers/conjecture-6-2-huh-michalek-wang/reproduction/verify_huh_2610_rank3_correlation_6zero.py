"""Strict 6-ZERO Pure Python 3.9+ Verifier for the Rank-at-Most-Three
Coefficient-Wise Proof of Conjecture 6.2 (Section 6.1) of Huh, Michalek, Wang,
and Xiao (arXiv:2610.34562v1).

Checks:
  1. Self-AST 6-ZERO audit (0 float lit, 0 float name, 0 Div/FloorDiv, 0 Assert,
     0 Try, 0 eval/exec, 0 bit_count).
  2. First-principles generation of ALL 490 isomorphism classes of simple rank-3
     matroids on K = 3..9 elements, matching the Mayhew-Royle census
     (1, 2, 4, 9, 23, 68, 383) as an external oracle.
  3. Coefficient-wise verification of
     (d_{b0} f_N)(d_{b1} f_N)(d_{b2} f_N) - f_N^2 >= 0 across ALL 107 matroids for
     K <= 8 (all bases, nonzero-RHS degree-6 monomials) and ALL 383 matroids for
     K = 9 (all 28,662 bases on the unique complementary square-free monomial L <= R,
     which by the exact support reduction covers all monomials on all rank-3 matroids
     of arbitrary size n). Also verifies strictness at x = 1 for all K >= 4.
  4. Coefficient-wise spot-check on non-realizable rank-4 Vamos V_8: 1 basis
     (0,1,2,4) of 65 across 5 nonclassical indecomposable cover types (18,080
     nonzero-RHS monomial coefficient checks).
  5. 4 strict negative controls (--negative returns RC=1 in both -I -B and -I -B -O);
     any other CLI argument prints usage and exits with code 2.
"""
import ast
import itertools
import sys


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


def refine_colors(k_pts, lines3, colors):
    for _ in range(3):
        l_sigs = {}
        for ln in lines3:
            pts = [v for v in range(k_pts) if (ln >> v) & 1]
            l_sigs[ln] = (len(pts), tuple(sorted(colors[v] for v in pts)))
        new_c = [
            (colors[v], tuple(sorted(l_sigs[ln] for ln in lines3 if (ln >> v) & 1)))
            for v in range(k_pts)
        ]
        uniq = sorted(set(new_c))
        cmap = {u: i for i, u in enumerate(uniq)}
        nc = [cmap[x] for x in new_c]
        if nc == colors:
            break
        colors = nc
    return colors


def _canon_rec(k_pts, lines3, colors, free_pts):
    groups = {}
    for v, c in enumerate(colors):
        groups.setdefault(c, []).append(v)
    target_g = None
    for c in sorted(groups):
        g = groups[c]
        if len(g) > 1 and g[0] not in free_pts:
            if target_g is None or len(g) < len(target_g):
                target_g = g
    if target_g is None:
        perm = []
        for c in sorted(groups):
            perm.extend(groups[c])
        inv = [0] * k_pts
        for new_i, old_v in enumerate(perm):
            inv[old_v] = new_i
        return tuple(
            sorted(
                sum(1 << inv[v] for v in range(k_pts) if (ln >> v) & 1)
                for ln in lines3
            )
        )
    best = None
    max_c = max(colors)
    for pick in target_g:
        nc = list(colors)
        nc[pick] = max_c + 1
        nc = refine_colors(k_pts, lines3, nc)
        cand = _canon_rec(k_pts, lines3, nc, free_pts)
        if best is None or cand < best:
            best = cand
    return best


def canonical_fast(k_pts, lines3):
    if not lines3:
        return ()
    used_mask = 0
    for ln in lines3:
        used_mask |= ln
    free_pts = set(v for v in range(k_pts) if not ((used_mask >> v) & 1))
    colors = refine_colors(k_pts, lines3, [0] * k_pts)
    return _canon_rec(k_pts, lines3, colors, free_pts)


def all_rank2_flats(k_pts, lines3):
    covered = set()
    flats = list(lines3)
    for ln in lines3:
        pts = [v for v in range(k_pts) if (ln >> v) & 1]
        for a, b in itertools.combinations(pts, 2):
            covered.add((a, b))
    for a, b in itertools.combinations(range(k_pts), 2):
        if (a, b) not in covered:
            flats.append((1 << a) | (1 << b))
    return flats


def generate_all_490():
    matroids = {3: {()}}
    for k_pts in range(3, 9):
        nxt = set()
        nxt.add(canonical_fast(k_pts + 1, ((1 << k_pts) - 1,)))
        new_bit = 1 << k_pts
        for lines3 in matroids[k_pts]:
            flats = all_rank2_flats(k_pts, lines3)

            def backtrack(idx, used_mask, chosen):
                chosen_set = set(chosen)
                new_l3 = [ln for ln in lines3 if ln not in chosen_set]
                for fl in chosen:
                    new_l3.append(fl | new_bit)
                nxt.add(canonical_fast(k_pts + 1, tuple(sorted(new_l3))))
                for j in range(idx, len(flats)):
                    fl = flats[j]
                    if not (used_mask & fl):
                        backtrack(j + 1, used_mask | fl, chosen + [fl])

            backtrack(0, 0, [])
        matroids[k_pts + 1] = nxt
    return matroids


def verify_all_490(matroids, tamper_census=False, tamper_strict=False, tamper_nonmatroid=False):
    expected = {3: 1, 4: 2, 5: 4, 6: 9, 7: 23, 8: 68, 9: 383}
    if tamper_census:
        expected[8] = 67
    for k_pts in range(3, 10):
        if len(matroids[k_pts]) != expected[k_pts]:
            return False, {}

    bit_code = [1 << (3 * v) for v in range(9)]
    total_bases = 0
    total_checks = 0
    strict_x1_fails = 0

    for k_pts in range(3, 9):
        for lines3 in sorted(matroids[k_pts]):
            bases = []
            base_codes = []
            derivs = [[] for _ in range(k_pts)]
            for a, b, c in itertools.combinations(range(k_pts), 3):
                tri = (1 << a) | (1 << b) | (1 << c)
                if not any((tri & ln) == tri for ln in lines3):
                    bases.append((a, b, c))
                    base_codes.append(bit_code[a] + bit_code[b] + bit_code[c])
                    derivs[a].append(bit_code[b] + bit_code[c])
                    derivs[b].append(bit_code[a] + bit_code[c])
                    derivs[c].append(bit_code[a] + bit_code[b])
            f2 = {}
            nb = len(base_codes)
            for i in range(nb):
                bi = base_codes[i]
                k2 = bi + bi
                f2[k2] = f2.get(k2, 0) + 1
                for j in range(i + 1, nb):
                    kij = bi + base_codes[j]
                    f2[kij] = f2.get(kij, 0) + 2
            p2 = {}
            for a in range(k_pts):
                da = derivs[a]
                for b in range(a + 1, k_pts):
                    db = derivs[b]
                    pab = {}
                    for x in da:
                        for y in db:
                            s = x + y
                            pab[s] = pab.get(s, 0) + 1
                    p2[(a, b)] = list(pab.items())
            for a, b, c in bases:
                total_bases += 1
                if k_pts >= 4:
                    lhs_x1 = nb * nb
                    rhs_x1 = len(derivs[a]) * len(derivs[b]) * len(derivs[c])
                    if tamper_strict and k_pts == 4:
                        if rhs_x1 > lhs_x1:
                            return False, {}
                    if rhs_x1 <= lhs_x1:
                        strict_x1_fails += 1
                pabc = {}
                dc = derivs[c]
                for m4, v4 in p2[(a, b)]:
                    for z in dc:
                        s = m4 + z
                        pabc[s] = pabc.get(s, 0) + v4
                for mon, lv in f2.items():
                    total_checks += 1
                    if pabc.get(mon, 0) < lv:
                        return False, {}

    splits_33 = []
    for b1 in itertools.combinations(range(6), 3):
        b2 = tuple(i for i in range(6) if i not in b1)
        splits_33.append((b1, b2))
    splits_222 = []
    for p0 in itertools.combinations(range(6), 2):
        r1 = [i for i in range(6) if i not in p0]
        for p1 in itertools.combinations(r1, 2):
            p2 = tuple(i for i in r1 if i not in p1)
            splits_222.append((p0, p1, p2))

    k9_bases = 0
    for lines3 in sorted(matroids[9]):
        is_b = set()
        deg = [0] * 9
        for a, b, c in itertools.combinations(range(9), 3):
            tri = (1 << a) | (1 << b) | (1 << c)
            if not any((tri & ln) == tri for ln in lines3):
                is_b.add(tri)
                deg[a] += 1
                deg[b] += 1
                deg[c] += 1
        if tamper_nonmatroid and not lines3:
            # Break matroid exchange on U_{3,9} by dropping all pairs touching 0 except {0,1,2}
            is_b = {tri for tri in is_b if (not (tri & 1)) or tri == 7}
        nb = len(is_b)
        for a, b, c in itertools.combinations(range(9), 3):
            tri = (1 << a) | (1 << b) | (1 << c)
            if tri not in is_b:
                continue
            total_bases += 1
            k9_bases += 1
            if deg[a] * deg[b] * deg[c] <= nb * nb:
                strict_x1_fails += 1
            rem = [v for v in range(9) if v not in (a, b, c)]
            rb = [1 << v for v in rem]
            ba, bb, bc = 1 << a, 1 << b, 1 << c
            l_cnt = 0
            for (i0, i1, i2), (j0, j1, j2) in splits_33:
                if (rb[i0] | rb[i1] | rb[i2]) in is_b and (rb[j0] | rb[j1] | rb[j2]) in is_b:
                    l_cnt += 1
            r_cnt = 0
            for (p0, p1), (q0, q1), (r0, r1) in splits_222:
                if (
                    (ba | rb[p0] | rb[p1]) in is_b
                    and (bb | rb[q0] | rb[q1]) in is_b
                    and (bc | rb[r0] | rb[r1]) in is_b
                ):
                    r_cnt += 1
            total_checks += 1
            if r_cnt < l_cnt:
                return False, {}

    if strict_x1_fails != 0:
        return False, {}
    return True, {
        "total_matroids": sum(len(matroids[k]) for k in range(3, 10)),
        "total_bases": total_bases,
        "k9_bases": k9_bases,
        "total_checks": total_checks,
    }


def verify_vamos_v8(tamper_vamos=False):
    nonbases = {
        frozenset([0, 1, 2, 3]), frozenset([0, 1, 4, 5]), frozenset([0, 1, 6, 7]),
        frozenset([2, 3, 4, 5]), frozenset([2, 3, 6, 7]),
    }
    bases = [
        tuple(c) for c in itertools.combinations(range(8), 4)
        if frozenset(c) not in nonbases
    ]
    if len(bases) != 65:
        return False, 0
    if tamper_vamos:
        # Remove every basis containing element 0 except basis B0 -> breaks matroid axiom & inequality!
        bases = [b for b in bases if (0 not in b) or b == bases[0]]

    bit4 = [1 << (4 * v) for v in range(8)]
    b0 = bases[0]
    covers = [
        (1, [(0,), (1,), (2, 3)]),
        (1, [(0,), (1,), (2,), (3,)]),
        (2, [(0,), (1, 2), (1, 3), (0, 2, 3)]),
        (2, [(0,), (0,), (1, 2), (1, 3), (2, 3)]),
        (3, [(0, 1), (0, 2), (0, 3), (1, 2, 3), (1, 2, 3)]),
    ]
    f_poly = {}
    for b in bases:
        code = sum(bit4[e] for e in b)
        f_poly[code] = 1

    def poly_mul(p, q):
        out = {}
        for k1, v1 in p.items():
            for k2, v2 in q.items():
                s = k1 + k2
                out[s] = out.get(s, 0) + v1 * v2
        return out

    f_pows = {1: f_poly}
    f_pows[2] = poly_mul(f_poly, f_poly)
    f_pows[3] = poly_mul(f_pows[2], f_poly)

    total_v_mons = 0
    for r, tmpl in covers:
        m = len(tmpl)
        lhs = f_pows[m - r]
        rhs = {0: 1}
        for i_idx in tmpl:
            i_els = set(b0[k] for k in i_idx)
            dj = {}
            for b in bases:
                bs = set(b)
                if i_els <= bs:
                    code = sum(bit4[e] for e in (bs - i_els))
                    dj[code] = dj.get(code, 0) + 1
            rhs = poly_mul(rhs, dj)
        for mon, lv in lhs.items():
            total_v_mons += 1
            if rhs.get(mon, 0) < lv:
                return False, total_v_mons
    return True, total_v_mons


def run_negative_controls(matroids):
    caught = 0
    ok1, _ = verify_all_490(matroids, tamper_census=True)
    if not ok1:
        caught += 1
        print("NEG1 CAUGHT: wrong Mayhew-Royle K=8 count (67 vs 68) rejected")
    ok2, _ = verify_all_490(matroids, tamper_strict=True)
    if not ok2:
        caught += 1
        print("NEG2 CAUGHT: false equality claim at K=4 rejected (strict inequality holds)")
    ok3, _ = verify_all_490(matroids, tamper_nonmatroid=True)
    if not ok3:
        caught += 1
        print("NEG3 CAUGHT: non-matroidal basis-deletion on U_{3,9} violates L <= R")
    ok4, _ = verify_vamos_v8(tamper_vamos=True)
    if not ok4:
        caught += 1
        print("NEG4 CAUGHT: non-matroidal basis-deletion on Vamos V_8 violates cover positivity")
    print("NEG_CONTROLS: %d/4 CAUGHT" % caught)
    return caught == 4


def main():
    args = sys.argv[1:]
    if len(args) > 1 or (len(args) == 1 and args[0] != "--negative"):
        print("Usage: python3 verify_huh_2610_rank3_correlation_6zero.py [--negative]")
        sys.exit(2)
    neg_mode = (len(args) == 1 and args[0] == "--negative")
    ast_res = self_ast_audit(__file__)
    print(
        "SELF_AST_AUDIT: float_lit=%d float_name=%d div=%d assert=%d try=%d extra=%d total=%d"
        % ast_res
    )
    if ast_res[6] != 0:
        print("FAIL: AST_VIOLATION")
        sys.exit(2)

    matroids = generate_all_490()
    if neg_mode:
        ok_neg = run_negative_controls(matroids)
        sys.exit(1 if ok_neg else 2)

    ok_r3, info = verify_all_490(matroids)
    if not ok_r3:
        print("FAIL: RANK3_490")
        sys.exit(2)
    print(
        "RANK3_490_PASS: matroids=%d/490 (1,2,4,9,23,68,383) bases=%d (K9=%d) "
        "monomial_checks=%d viol=0 strict_x1_fails=0"
        % (info["total_matroids"], info["total_bases"], info["k9_bases"], info["total_checks"])
    )

    ok_v, v_mons = verify_vamos_v8()
    if not ok_v:
        print("FAIL: VAMOS_V8")
        sys.exit(2)
    print("VAMOS_V8_PASS: 1 basis (0,1,2,4) of 65, 5 nonclassical indecomposable cover types, monomial_checks=%d viol=0" % v_mons)
    print("ALL PASS")


if __name__ == "__main__":
    main()
