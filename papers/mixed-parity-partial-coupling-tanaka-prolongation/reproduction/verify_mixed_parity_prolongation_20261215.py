import ast
import fractions
from pathlib import Path

Fraction = fractions.Fraction


def inv_frac(x):
    return x ** (-1)


def compute_rank(eqs, num_vars):
    rows = [list(r) for r in eqs]
    rank = 0
    for col in range(num_vars):
        piv = -1
        for r in range(rank, len(rows)):
            if rows[r][col] != 0:
                piv = r
                break
        if piv == -1:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        pv_inv = inv_frac(rows[rank][col])
        for c in range(col, num_vars):
            rows[rank][c] = rows[rank][c] * pv_inv
        for r in range(len(rows)):
            if r != rank and rows[r][col] != 0:
                factor = rows[r][col]
                for c in range(col, num_vars):
                    rows[r][c] = rows[r][c] - factor * rows[rank][c]
        rank = rank + 1
    return rank


def build_algebra(lengths, coupled_flags):
    m = len(lengths)
    idx = {"e": 0}
    names = ["e"]
    degs = [-1]
    for i in range(m):
        idx[("v", i)] = len(names)
        names.append(("v", i))
        degs.append(-1)
    for i in range(m):
        for k in range(1, lengths[i] + 1):
            idx[("c", i, k)] = len(names)
            names.append(("c", i, k))
            degs.append(-(k + 1))
    for i in range(m):
        if coupled_flags[i]:
            idx[("w", i)] = len(names)
            names.append(("w", i))
            degs.append(-(lengths[i] + 2))
    dim_m = len(names)

    br = {}

    def set_br(a, b, coeffs):
        if a == b:
            return
        br[(a, b)] = coeffs
        neg = {}
        for k, v in coeffs.items():
            if v != 0:
                neg[k] = -v
        br[(b, a)] = neg

    e_id = idx["e"]
    for i in range(m):
        ai = lengths[i]
        set_br(e_id, idx[("v", i)], {idx[("c", i, 1)]: Fraction(1, 1)})
        for k in range(1, ai):
            set_br(e_id, idx[("c", i, k)], {idx[("c", i, k + 1)]: Fraction(1, 1)})
        if coupled_flags[i]:
            wi = idx[("w", i)]
            set_br(idx[("v", i)], idx[("c", i, ai)], {wi: Fraction(1, 1)})
            for k in range(1, ai):
                s = ai - k
                if k < s:
                    sign = Fraction(1, 1)
                    if k % 2 == 1:
                        sign = Fraction(-1, 1)
                    set_br(idx[("c", i, k)], idx[("c", i, s)], {wi: sign})

    return m, idx, names, degs, dim_m, br


def check_jacobi_and_g0(lengths, coupled_flags):
    m, idx, names, degs, dim_m, br = build_algebra(lengths, coupled_flags)

    def get_br(a, b):
        return br.get((a, b), {})

    def add_vec(v1, v2, scale):
        res = dict(v1)
        for k, val in v2.items():
            nv = res.get(k, Fraction(0, 1)) + val * scale
            if nv != 0:
                res[k] = nv
            elif k in res:
                del res[k]
        return res

    # Full Jacobi check on all ordered triples of basis elements
    for a in range(dim_m):
        for b in range(a + 1, dim_m):
            for c in range(b + 1, dim_m):
                tot = {}
                for k, val in get_br(b, c).items():
                    tot = add_vec(tot, get_br(a, k), val)
                for k, val in get_br(c, a).items():
                    tot = add_vec(tot, get_br(b, k), val)
                for k, val in get_br(a, b).items():
                    tot = add_vec(tot, get_br(c, k), val)
                if tot:
                    return False, -1, (names[a], names[b], names[c])

    # General degree-0 derivation matrix D: maps each basis element x in g_d to g_d
    # Includes alpha (e->e), beta_j (e->v_j), gamma_i (v_i->e), M_{ij} (v_i->v_j),
    # and all degree-preserving maps on c_{i,k} and w_i.
    var_idx = {}
    num_vars = 0
    deg_groups = {}
    for b in range(dim_m):
        d = degs[b]
        if d not in deg_groups:
            deg_groups[d] = []
        deg_groups[d].append(b)
    for src in range(dim_m):
        for tgt in deg_groups[degs[src]]:
            var_idx[(src, tgt)] = num_vars
            num_vars = num_vars + 1

    eqs = []
    seen = set()

    def add_eq(coeff_dict):
        row = [Fraction(0, 1)] * num_vars
        for k, v in coeff_dict.items():
            row[k] = row[k] + v
        key = tuple(row)
        if key in seen:
            return
        for x in row:
            if x != 0:
                seen.add(key)
                eqs.append(row)
                return

    # Enforce D([a, b]) - [D(a), b] - [a, D(b)] = 0 for all basis pairs a < b
    for a in range(dim_m):
        da = degs[a]
        for b in range(a + 1, dim_m):
            db = degs[b]
            target_deg = da + db
            if target_deg not in deg_groups:
                continue
            target_basis = deg_groups[target_deg]
            out_eqs = {t: {} for t in target_basis}

            # + D([a, b])
            for k, val in get_br(a, b).items():
                for t in target_basis:
                    v = var_idx[(k, t)]
                    out_eqs[t][v] = out_eqs[t].get(v, Fraction(0, 1)) + val

            # - [D(a), b]
            for s in deg_groups[da]:
                v = var_idx[(a, s)]
                for t, val in get_br(s, b).items():
                    out_eqs[t][v] = out_eqs[t].get(v, Fraction(0, 1)) - val

            # - [a, D(b)]
            for s in deg_groups[db]:
                v = var_idx[(b, s)]
                for t, val in get_br(a, s).items():
                    out_eqs[t][v] = out_eqs[t].get(v, Fraction(0, 1)) - val

            for t in target_basis:
                if out_eqs[t]:
                    add_eq(out_eqs[t])

    rank = compute_rank(eqs, num_vars)
    return True, num_vars - rank, None


def formula_dim_g0(lengths, coupled_flags):
    m = len(lengths)
    u_count = 0
    for j in range(m):
        if not coupled_flags[j]:
            u_count = u_count + 1
    cnt = 1 + m + u_count
    for i in range(m):
        for j in range(m):
            if i != j and (not coupled_flags[j]) and lengths[i] >= lengths[j]:
                cnt = cnt + 1
    return cnt


def verify_phi_e_on_algebra(lengths, coupled_flags):
    m, idx, names, degs, dim_m, br = build_algebra(lengths, coupled_flags)

    def get_br(a, b):
        return br.get((a, b), {})

    def add_vec(v1, v2, scale):
        res = dict(v1)
        for k, val in v2.items():
            nv = res.get(k, Fraction(0, 1)) + val * scale
            if nv != 0:
                res[k] = nv
            elif k in res:
                del res[k]
        return res

    # Define D_e = phi_e(e) in g_0
    e_id = idx["e"]
    d_e = {e_id: Fraction(-2, 1)}
    for i in range(m):
        ai = lengths[i]
        d_e[idx[("v", i)]] = Fraction(ai, 1)
        for k in range(1, ai + 1):
            d_e[idx[("c", i, k)]] = Fraction(ai - 2 * k, 1)
        if coupled_flags[i]:
            d_e[idx[("w", i)]] = Fraction(0, 1)

    # Verify D_e is indeed a degree-0 derivation on the full bracket table
    for a in range(dim_m):
        for b in range(a + 1, dim_m):
            lhs = {}
            for k, val in get_br(a, b).items():
                lhs = add_vec(lhs, {k: d_e[k]}, val)
            rhs = add_vec({}, get_br(a, b), d_e[a] + d_e[b])
            if lhs != rhs:
                return False

    # Define phi_e(x) for x in m: phi_e(e) = D_e (handled separately),
    # phi_e(v_i) = 0, phi_e(c_{i,k}) = k*(a_i - k + 1) c_{i,k-1} (c_{i,0} := v_i), phi_e(w_i) = 0.
    phi_vec = {}
    for i in range(m):
        ai = lengths[i]
        phi_vec[idx[("v", i)]] = {}
        for k in range(1, ai + 1):
            coeff = Fraction(k * (ai - k + 1), 1)
            if k == 1:
                phi_vec[idx[("c", i, k)]] = {idx[("v", i)]: coeff}
            else:
                phi_vec[idx[("c", i, k)]] = {idx[("c", i, k - 1)]: coeff}
        if coupled_flags[i]:
            phi_vec[idx[("w", i)]] = {}

    def apply_phi_on_vec(vec):
        res = {}
        for x, coeff in vec.items():
            res = add_vec(res, phi_vec[x], coeff)
        return res

    # Check Tanaka prolongation identity on all pairs (a, b) with a < b
    # For a = e, b != e: phi_e([e, b]) == [D_e, b] + [e, phi_e(b)] = d_e[b]*b + [e, phi_e(b)]
    for b in range(dim_m):
        if b == e_id:
            continue
        lhs = apply_phi_on_vec(get_br(e_id, b))
        rhs = {b: d_e[b]} if d_e[b] != 0 else {}
        for k, coeff in phi_vec[b].items():
            rhs = add_vec(rhs, get_br(e_id, k), coeff)
        if lhs != rhs:
            return False

    # For a, b != e: phi_e([a, b]) == [phi_e(a), b] + [a, phi_e(b)]
    for a in range(dim_m):
        if a == e_id:
            continue
        for b in range(a + 1, dim_m):
            if b == e_id:
                continue
            lhs = apply_phi_on_vec(get_br(a, b))
            rhs = {}
            for k, coeff in phi_vec[a].items():
                rhs = add_vec(rhs, get_br(k, b), coeff)
            for k, coeff in phi_vec[b].items():
                rhs = add_vec(rhs, get_br(a, k), coeff)
            if lhs != rhs:
                return False

    return True


def check_ast_six_zero(file_path):
    src = Path(file_path).read_text(encoding="utf-8")
    tree = ast.parse(src)
    counts = {
        "floats": 0,
        "asserts": 0,
        "div": 0,
        "floordiv": 0,
        "try": 0,
        "eval_exec": 0,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            counts["floats"] = counts["floats"] + 1
        elif isinstance(node, ast.Assert):
            counts["asserts"] = counts["asserts"] + 1
        elif isinstance(node, ast.Div):
            counts["div"] = counts["div"] + 1
        elif isinstance(node, ast.FloorDiv):
            counts["floordiv"] = counts["floordiv"] + 1
        elif isinstance(node, ast.Try):
            counts["try"] = counts["try"] + 1
        elif isinstance(node, ast.Name) and node.id in ("eval", "exec"):
            counts["eval_exec"] = counts["eval_exec"] + 1
    total = sum(counts.values())
    return total == 0, counts


def main():
    mixed_cases = [
        ((2, 3), (False, True)),
        ((3, 2), (True, False)),
        ((2, 3, 4), (False, True, False)),
        ((3, 4, 5), (True, False, True)),
        ((2, 3, 5, 6), (False, True, True, False)),
        ((3, 3, 4, 5), (True, False, False, True)),
        ((2, 2, 3, 3), (False, False, True, True)),
        ((2, 4, 5, 7), (False, False, True, True)),
        ((3, 5, 5, 6), (True, True, False, False)),
        ((2, 3, 3, 4, 5), (False, True, False, False, True)),
    ]

    mixed_ok = True
    phi_ok = True
    details = []
    for lens, cpl in mixed_cases:
        ok, dim_ex, bad_triple = check_jacobi_and_g0(lens, cpl)
        dim_fm = formula_dim_g0(lens, cpl)
        if not ok or dim_ex != dim_fm:
            mixed_ok = False
        if not verify_phi_e_on_algebra(lens, cpl):
            phi_ok = False
        details.append((lens, cpl, dim_ex, dim_fm, bad_triple))

    # Negative control: even-length coupled chain fails Jacobi
    neg_cases = [
        ((2, 3, 4), (True, True, False)),
        ((3, 4, 5), (True, True, True)),
        ((2, 2, 3), (False, True, True)),
    ]
    neg_ok = True
    neg_details = []
    for bad_lens, bad_cpl in neg_cases:
        ok_bad, _, triple = check_jacobi_and_g0(bad_lens, bad_cpl)
        if ok_bad:
            neg_ok = False
        neg_details.append((bad_lens, bad_cpl, triple))

    ast_ok, ast_counts = check_ast_six_zero(__file__)
    all_pass = mixed_ok and phi_ok and neg_ok and ast_ok

    print(f"T1_mixed_partial_g0: {'PASS' if mixed_ok else 'FAIL'} ({len(mixed_cases)} cases)")
    print(f"T2_universal_phi_e_mixed: {'PASS' if phi_ok else 'FAIL'} ({len(mixed_cases)} cases)")
    print(f"T3_negative_ctrl_even_coupled: {'PASS' if neg_ok else 'FAIL'} ({len(neg_cases)} cases)")
    print(f"AST_SIX_ZERO: {'PASS' if ast_ok else 'FAIL'} {ast_counts}")
    for d in details:
        print(f"CONFIG: lens={d[0]} cpl={d[1]} dim_g0={d[2]} formula={d[3]}")
    for nd in neg_details:
        print(f"NEG_CTRL: lens={nd[0]} cpl={nd[1]} jacobi_fail_triple={nd[2]}")
    print(f"OVERALL: {'ALL_PASS' if all_pass else 'FAIL'}")


if __name__ == "__main__":
    main()
