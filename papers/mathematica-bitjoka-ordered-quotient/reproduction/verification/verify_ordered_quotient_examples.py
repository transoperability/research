"""Pure-integer Smith normal form verifier for the ordered and unrestricted quotient criteria."""

import collections
import itertools


def xgcd(a, b):
    """Extended Euclidean algorithm returning (g, x, y) with a*x + b*y = g >= 0."""
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        return -old_r, -old_s, -old_t
    return old_r, old_s, old_t


def eye(n):
    """Return n x n integer identity matrix."""
    return [[1 if i == j else 0 for j in range(n)] for i in range(n)]


def mat_vec(mat, vec):
    """Multiply integer matrix by integer column vector."""
    return [sum(row[j] * vec[j] for j in range(len(vec))) for row in mat]


def smith_normal_form(rows_in, ncols):
    """
    Compute exact integer Smith Normal Form of column-generator relation matrix.
    Input rows_in are relation vectors in Z^ncols. We form M with ncols rows and len(rows_in) cols,
    returning (diag, U, r) where U * M * V = D, U in GL(ncols, Z), and diag has length r.
    Membership test for vector v in lattice L = im(M):
      u = U * v satisfies (u[j] % diag[j] == 0) for j < r, and u[j] == 0 for j >= r.
    """
    nrows = ncols
    mcols = len(rows_in)
    mat = [[rows_in[c][r] for c in range(mcols)] for r in range(nrows)]
    u_mat = eye(nrows)
    p = 0
    while p < nrows and p < mcols:
        # Step 1: find smallest nonzero absolute entry in submatrix [p:, p:]
        best_val = None
        best_ij = None
        for i in range(p, nrows):
            for j in range(p, mcols):
                v = abs(mat[i][j])
                if v > 0 and (best_val is None or v < best_val):
                    best_val = v
                    best_ij = (i, j)
        if best_ij is None:
            break
        bi, bj = best_ij
        if bi != p:
            mat[p], mat[bi] = mat[bi], mat[p]
            u_mat[p], u_mat[bi] = u_mat[bi], u_mat[p]
        if bj != p:
            for i in range(nrows):
                mat[i][p], mat[i][bj] = mat[i][bj], mat[i][p]
        if mat[p][p] < 0:
            for j in range(mcols):
                mat[p][j] = -mat[p][j]
            for j in range(nrows):
                u_mat[p][j] = -u_mat[p][j]

        changed = True
        while changed:
            changed = False
            # Eliminate row p and column p
            for i in range(p + 1, nrows):
                if mat[i][p] != 0:
                    piv = mat[p][p]
                    cur = mat[i][p]
                    if cur % piv == 0:
                        q = cur // piv
                        for j in range(mcols):
                            mat[i][j] -= q * mat[p][j]
                        for j in range(nrows):
                            u_mat[i][j] -= q * u_mat[p][j]
                    else:
                        g, s, t = xgcd(piv, cur)
                        alpha = cur // g
                        beta = piv // g
                        row_p = mat[p][:]
                        row_i = mat[i][:]
                        u_p = u_mat[p][:]
                        u_i = u_mat[i][:]
                        for j in range(mcols):
                            mat[p][j] = s * row_p[j] + t * row_i[j]
                            mat[i][j] = -alpha * row_p[j] + beta * row_i[j]
                        for j in range(nrows):
                            u_mat[p][j] = s * u_p[j] + t * u_i[j]
                            u_mat[i][j] = -alpha * u_p[j] + beta * u_i[j]
                        changed = True
            for j in range(p + 1, mcols):
                if mat[p][j] != 0:
                    piv = mat[p][p]
                    cur = mat[p][j]
                    if cur % piv == 0:
                        q = cur // piv
                        for i in range(nrows):
                            mat[i][j] -= q * mat[i][p]
                    else:
                        g, s, t = xgcd(piv, cur)
                        alpha = cur // g
                        beta = piv // g
                        for i in range(nrows):
                            cp = mat[i][p]
                            cj = mat[i][j]
                            mat[i][p] = s * cp + t * cj
                            mat[i][j] = -alpha * cp + beta * cj
                        changed = True
            # Divisibility check in remaining submatrix [p+1:, p+1:]
            piv = mat[p][p]
            bad = None
            for i in range(p + 1, nrows):
                for j in range(p + 1, mcols):
                    if mat[i][j] % piv != 0:
                        bad = (i, j)
                        break
                if bad is not None:
                    break
            if bad is not None:
                bi, _ = bad
                for j in range(mcols):
                    mat[p][j] += mat[bi][j]
                for j in range(nrows):
                    u_mat[p][j] += u_mat[bi][j]
                changed = True
        p += 1

    diag = [mat[i][i] for i in range(min(nrows, mcols)) if i < p and mat[i][i] > 0]
    return diag, u_mat


def in_lattice(vec, diag, u_mat, ncols):
    """Exact membership test vec in L via Smith Normal Form."""
    u_vec = mat_vec(u_mat, vec)
    r = len(diag)
    for j in range(r):
        if u_vec[j] % diag[j] != 0:
            return False
    for j in range(r, ncols):
        if u_vec[j] != 0:
            return False
    return True


def prime_factors(n):
    """Return distinct prime factors of n >= 2."""
    primes = []
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            primes.append(d)
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        primes.append(x)
    return primes


def spanning_tree_potentials(n, oriented_edges):
    """Compute spanning tree rooted at 0 and tree potentials x_v in Z^k and relation vectors."""
    k = len(set(cls for _, _, cls in oriented_edges))
    adj = [[] for _ in range(n)]
    for u, v, cls in oriented_edges:
        adj[u].append((v, cls, 1))
        adj[v].append((u, cls, -1))
    pot = [None] * n
    pot[0] = [0] * k
    q = collections.deque([0])
    while q:
        u = q.popleft()
        for v, cls, sgn in adj[u]:
            if pot[v] is None:
                nv = pot[u][:]
                nv[cls] += sgn
                pot[v] = nv
                q.append(v)
    if any(p is None for p in pot):
        raise ValueError("Graph is not connected")
    rel_vecs = []
    for u, v, cls in oriented_edges:
        vec = [pot[v][c] - pot[u][c] for c in range(k)]
        vec[cls] -= 1
        if any(x != 0 for x in vec):
            rel_vecs.append(vec)
    return pot, rel_vecs


def check_orientation(n, oriented_edges, orders=None):
    """
    Test preset-order criterion (when orders list m_i is given) or
    's unrestricted-order finite abelian criterion (when orders is None).
    Returns (passed, detail_dict).
    """
    k = len(set(cls for _, _, cls in oriented_edges))
    pot, rel_vecs = spanning_tree_potentials(n, oriented_edges)
    rels = list(rel_vecs)
    if orders is not None:
        for i, m in enumerate(orders):
            row = [0] * k
            row[i] = m
            rels.append(row)
    diag, u_mat = smith_normal_form(rels, k)

    # Check nonedges set
    edge_pairs = set()
    class_deg = [[0] * n for _ in range(k)]
    for u, v, cls in oriented_edges:
        edge_pairs.add((min(u, v), max(u, v)))
        class_deg[cls][u] += 1
        class_deg[cls][v] += 1
    nonedges = [(u, v) for u in range(n) for v in range(u + 1, n) if (u, v) not in edge_pairs]

    failed_conds = []
    forbidden = []

    # (i) or (0')
    if orders is not None:
        for i, m in enumerate(orders):
            for p in prime_factors(m):
                vec = [0] * k
                vec[i] = m // p
                forbidden.append(("i", vec))
                if in_lattice(vec, diag, u_mat, k):
                    failed_conds.append(("i", i, p))
    else:
        for i in range(k):
            vec = [0] * k
            vec[i] = 1
            forbidden.append(("0'", vec))
            if in_lattice(vec, diag, u_mat, k):
                failed_conds.append(("0'-zero", i))
            if max(class_deg[i]) >= 2:
                vec2 = [0] * k
                vec2[i] = 2
                forbidden.append(("0'-ord>2", vec2))
                if in_lattice(vec2, diag, u_mat, k):
                    failed_conds.append(("0'-ord2", i))

    # (ii)
    for i in range(k):
        for j in range(i + 1, k):
            for sgn in (-1, 1):
                vec = [0] * k
                vec[i] = 1
                vec[j] = sgn
                forbidden.append(("ii", vec))
                if in_lattice(vec, diag, u_mat, k):
                    failed_conds.append(("ii", i, j, sgn))

    # (iii)
    for u in range(n):
        for v in range(u + 1, n):
            vec = [pot[v][c] - pot[u][c] for c in range(k)]
            forbidden.append(("iii", vec))
            if in_lattice(vec, diag, u_mat, k):
                failed_conds.append(("iii", u, v))

    # (iv)
    for u, v in nonedges:
        diff = [pot[v][c] - pot[u][c] for c in range(k)]
        for i in range(k):
            for sgn in (-1, 1):
                vec = diff[:]
                vec[i] += sgn
                forbidden.append(("iv", vec))
                if in_lattice(vec, diag, u_mat, k):
                    failed_conds.append(("iv", u, v, i, sgn))

    passed = len(failed_conds) == 0
    free_rank = k - len(diag)
    mod_m = None
    group_order = None
    if passed:
        if free_rank == 0:
            group_order = 1
            for d in diag:
                group_order *= d
        else:
            # Explicit finite quotient modulus M via residual finiteness
            max_abs = 0
            for _, vec in forbidden:
                uv = mat_vec(u_mat, vec)
                for j in range(len(diag), k):
                    if abs(uv[j]) > max_abs:
                        max_abs = abs(uv[j])
            mod_m = max_abs + 1
            group_order = 1
            for d in diag:
                group_order *= d
            for _ in range(free_rank):
                group_order *= mod_m

    return passed, {
        "diag": diag,
        "free_rank": free_rank,
        "mod_m": mod_m,
        "group_order": group_order,
        "failed": failed_conds,
        "u_mat": u_mat,
        "pot": pot,
        "forbidden": [v for _, v in forbidden],
    }


def verify_explicit_cayley(n, oriented_edges, orders_or_none):
    """Independently construct explicit finite abelian Cayley group H and verify induced embedding."""
    ok, info = check_orientation(n, oriented_edges, orders_or_none)
    if not ok:
        return False, info
    k = len(set(cls for _, _, cls in oriented_edges))
    diag = info["diag"]
    u_mat = info["u_mat"]
    pot = info["pot"]
    r = len(diag)
    moduli = list(diag) + ([info["mod_m"]] * info["free_rank"])

    def encode(vec):
        uv = mat_vec(u_mat, vec)
        return tuple(uv[j] % moduli[j] for j in range(k))

    def order_in_group(elem):
        if all(x == 0 for x in elem):
            return 1
        cur = list(elem)
        ord_val = 1
        while any(x != 0 for x in cur):
            cur = [(cur[j] + elem[j]) % moduli[j] for j in range(k)]
            ord_val += 1
        return ord_val

    gens = []
    for i in range(k):
        ei = [1 if c == i else 0 for c in range(k)]
        gens.append(encode(ei))

    if orders_or_none is not None:
        for i, m in enumerate(orders_or_none):
            if order_in_group(gens[i]) != m:
                return False, {"reason": "order_mismatch"}
    else:
        for i in range(k):
            if order_in_group(gens[i]) < 2:
                return False, {"reason": "trivial_gen"}

    for i in range(k):
        ng_i = tuple((-x) % moduli[j] for j, x in enumerate(gens[i]))
        for j in range(i + 1, k):
            if gens[j] == gens[i] or gens[j] == ng_i:
                return False, {"reason": "generator_collision"}

    conn = set()
    for g in gens:
        ng = tuple((-x) % moduli[j] for j, x in enumerate(g))
        conn.add(g)
        conn.add(ng)

    verts = [encode(pot[v]) for v in range(n)]
    if len(set(verts)) != n:
        return False, {"reason": "vertex_collision"}

    dir_edge_map = {}
    for u, v, cls in oriented_edges:
        dir_edge_map[(min(u, v), max(u, v))] = (u, v, cls)

    pairs_checked = 0
    for u in range(n):
        for v in range(u + 1, n):
            pairs_checked += 1
            diff = tuple((verts[v][j] - verts[u][j]) % moduli[j] for j in range(k))
            if (u, v) in dir_edge_map:
                eu, ev, cls = dir_edge_map[(u, v)]
                g = gens[cls]
                expected_diff = g if (eu == u and ev == v) else tuple((-x) % moduli[j] for j, x in enumerate(g))
                if diff != expected_diff:
                    return False, {"reason": "edge_generator_mismatch"}
            else:
                if diff in conn:
                    return False, {"reason": "nonedge_induced_violation"}
    info["moduli"] = moduli
    info["gens"] = gens
    info["verts"] = verts
    info["pairs_checked"] = pairs_checked
    return True, info


def search_orientations(n, edges, orders=None):
    """Exhaustively search orientation-reduced valid realizations across all components."""
    k = len(set(cls for _, _, cls in edges))
    # Build components per class and apply consistent orientation on degree<=2 paths/cycles
    comp_orientations = []
    for cls in range(k):
        cls_edges = [(u, v) for u, v, c in edges if c == cls]
        adj = collections.defaultdict(list)
        for u, v in cls_edges:
            adj[u].append(v)
            adj[v].append(u)
        if any(len(adj[x]) > 2 for x in adj):
            return False, None
        seen_e = set()
        cls_comps = []
        # Walk paths from deg-1 vertices first, then cycles
        for start in sorted(adj):
            if len(adj[start]) != 1:
                continue
            cur = start
            comp = []
            while True:
                nxt = None
                for w in adj[cur]:
                    e_key = (min(cur, w), max(cur, w))
                    if e_key not in seen_e:
                        seen_e.add(e_key)
                        nxt = w
                        break
                if nxt is None:
                    break
                comp.append((cur, nxt, cls))
                cur = nxt
            if comp:
                cls_comps.append(comp)
        for start in sorted(adj):
            for w0 in adj[start]:
                e_key = (min(start, w0), max(start, w0))
                if e_key in seen_e:
                    continue
                cur = start
                comp = []
                while True:
                    nxt = None
                    for w in adj[cur]:
                        ek = (min(cur, w), max(cur, w))
                        if ek not in seen_e:
                            seen_e.add(ek)
                            nxt = w
                            break
                    if nxt is None:
                        break
                    comp.append((cur, nxt, cls))
                    cur = nxt
                if comp:
                    cls_comps.append(comp)
        if orders is not None and orders[cls] == 2:
            # For order 2 (or arbitrary matching), direction is irrelevant up to e_i=-e_i
            comp_orientations.append([comp for comp in cls_comps])
        else:
            comp_orientations.append(cls_comps)

    # Fix first component sign of each class by automorphism e_i -> -e_i
    var_comps = []
    fixed_edges = []
    for cls in range(k):
        comps = comp_orientations[cls]
        fixed_edges.extend(comps[0])
        for comp in comps[1:]:
            var_comps.append((cls, comp))

    for bits in range(1 << len(var_comps)):
        oriented = list(fixed_edges)
        for idx, (cls, comp) in enumerate(var_comps):
            if (bits >> idx) & 1:
                oriented.extend([(v, u, c) for u, v, c in comp])
            else:
                oriented.extend(comp)
        ok, info = verify_explicit_cayley(n, oriented, orders)
        if ok:
            return True, info
    return False, None


def min_quotient_order_snf(n, oriented_edges, orders):
    """Find minimum quotient group order [Q : K] over subgroups K <= Q avoiding forbidden vectors."""
    ok, info = check_orientation(n, oriented_edges, orders)
    if not ok:
        return None
    k = len(orders)
    diag = info["diag"]
    u_mat = info["u_mat"]
    moduli = [d for d in diag if d > 1]
    r = len(moduli)
    if r == 0:
        return 1

    def encode(vec):
        uv = mat_vec(u_mat, vec)
        return tuple(uv[j] % moduli[j] for j in range(len(diag)) if diag[j] > 1)

    forb_set = set(encode(v) for v in info["forbidden"])
    all_elems = list(itertools.product(*[range(m) for m in moduli]))
    q_order = len(all_elems)

    def add(a, b):
        return tuple((a[j] + b[j]) % moduli[j] for j in range(r))

    def closure(gens):
        sub = set([(0,) * r])
        queue = collections.deque([(0,) * r])
        while queue:
            cur = queue.popleft()
            for g in gens:
                nxt = add(cur, g)
                if nxt not in sub:
                    sub.add(nxt)
                    queue.append(nxt)
        return sub

    # Enumerate generated subgroups (small finite verification)
    safe_elems = [e for e in all_elems if e != (0,) * r and e not in forb_set]
    best_q = q_order
    # Check 1-gen and 2-gen subgroups for witness exactness
    subgroups = [set([(0,) * r])]
    seen_subs = set([frozenset([(0,) * r])])
    for e in safe_elems:
        s = closure([e])
        if s.isdisjoint(forb_set):
            fs = frozenset(s)
            if fs not in seen_subs:
                seen_subs.add(fs)
                subgroups.append(s)
                if q_order // len(s) < best_q:
                    best_q = q_order // len(s)
    for s_idx in range(len(subgroups)):
        base = subgroups[s_idx]
        for e in safe_elems:
            if e in base:
                continue
            s2 = closure(list(base) + [e])
            if s2.isdisjoint(forb_set):
                if q_order // len(s2) < best_q:
                    best_q = q_order // len(s2)
    return q_order, best_q


def format_group_invariants(info):
    moduli = info.get("moduli", [d for d in info["diag"] if d > 1])
    inv = "x".join("Z/" + str(m) for m in moduli) if moduli else "1"
    return (
        "invariants=" + inv
        + " order=" + str(info["group_order"])
        + " gens=" + str(info.get("gens"))
        + " verts=" + str(info.get("verts"))
        + " pairs=" + str(info.get("pairs_checked"))
    )


def main():
    fails = 0
    pos_passes = 0
    neg_passes = 0

    # Explicit Table 1 & Proposition 1 per-row verification (zero assert; explicit exit status)
    row_specs = [
        ("ROW_P4_M5", 4, [(0, 1, 0), (1, 2, 0), (2, 3, 0)], [5], 5, False),
        ("ROW_C4_M2_2", 4, [(0, 1, 0), (1, 2, 1), (2, 3, 0), (3, 0, 1)], [2, 2], 4, True),
        ("ROW_C3_M3", 3, [(0, 1, 0), (1, 2, 0), (2, 0, 0)], [3], 3, False),
        ("ROW_P3_UNRESTRICTED", 3, [(0, 1, 0), (1, 2, 0)], None, 4, False),
        ("ROW_P4_UNRESTRICTED", 4, [(0, 1, 0), (1, 2, 0), (2, 3, 0)], None, 5, False),
    ]
    for label, vn, edges, ords, exp_ord, use_search in row_specs:
        if use_search:
            ok_r, info_r = search_orientations(vn, edges, ords)
        else:
            ok_r, info_r = verify_explicit_cayley(vn, edges, ords)
        row_ok = ok_r and (info_r["group_order"] == exp_ord)
        print(label + "=" + str(row_ok) + " " + format_group_invariants(info_r))
        if row_ok:
            pos_passes += 1
        else:
            fails += 1

    # C5 box C3 (15 vertices, 2 classes, m=[5, 3]) in Z/5Z x Z/3Z (SNF diag=[1, 15])
    c5_c3_edges = []
    for a in range(5):
        for b in range(3):
            u = a * 3 + b
            v1 = ((a + 1) % 5) * 3 + b
            v2 = a * 3 + ((b + 1) % 3)
            c5_c3_edges.append((u, v1, 0))
            c5_c3_edges.append((u, v2, 1))
    ok_c5c3, info_c5c3 = verify_explicit_cayley(15, c5_c3_edges, [5, 3])
    p2 = ok_c5c3 and info_c5c3["group_order"] == 15
    print(
        "ROW_C5_BOX_C3_M5_3=" + str(p2)
        + " order=" + str(info_c5c3.get("group_order"))
        + " diag=" + str(info_c5c3.get("diag"))
        + " gens=" + str(info_c5c3.get("gens"))
        + " pairs=" + str(info_c5c3.get("pairs_checked"))
    )
    if p2:
        pos_passes += 1
    else:
        fails += 1

    # Non-trivial quotient minimization |Q/K| < |Q|: P3 2 classes m=[6, 6] has |Q|=36, min |Q/K|=12
    q_ord, min_q_ord = min_quotient_order_snf(3, [(0, 1, 0), (1, 2, 1)], [6, 6])
    p3 = (q_ord == 36) and (min_q_ord == 12)
    print("ROW_P3_M6_6_QUOTIENT=" + str(p3) + " Q=" + str(q_ord) + " min_QK=" + str(min_q_ord))
    if p3:
        pos_passes += 1
    else:
        fails += 1

    # INVALID_INPUT 1..5: explicit offending forbidden vectors in L_m
    neg_specs = [
        ("INVALID_INPUT_1_P4_ORD4_FAILS", 4, [(0, 1, 0), (1, 2, 0), (2, 3, 0)], [4], "iv"),
        ("INVALID_INPUT_2_C3_ORD6_FAILS", 3, [(0, 1, 0), (1, 2, 0), (2, 0, 0)], [6], "i"),
        ("INVALID_INPUT_3_P3_ORD2_FAILS", 3, [(0, 1, 0), (1, 2, 0)], [2], "iii"),
        ("INVALID_INPUT_4_P3_ORD5_WRONG_ORIENT_FAILS", 3, [(0, 1, 0), (2, 1, 0)], [5], "iii"),
        ("INVALID_INPUT_5_P3_ORD3_NONEDGE", 3, [(0, 1, 0), (1, 2, 0)], [3], "iv"),
    ]
    for label, vn, edges, ords, exp_item in neg_specs:
        ok_n, info_n = check_orientation(vn, edges, ords)
        matched = [f for f in info_n["failed"] if f[0] == exp_item]
        n_ok = (not ok_n) and len(matched) > 0
        print(label + "=" + str(n_ok) + " offending=" + str(matched[0] if matched else None) + " all_failed=" + str(info_n["failed"]))
        if n_ok:
            neg_passes += 1
        else:
            fails += 1

    print("VALID_INPUT " + str(pos_passes) + "/7 PASS | INVALID_INPUT " + str(neg_passes) + "/5 PASS")
    print("PY_VERIFY_STATUS=" + ("PASS" if fails == 0 else "FAIL") + " fails=" + str(fails))
    raise SystemExit(0 if fails == 0 else 1)


if __name__ == "__main__":
    main()
