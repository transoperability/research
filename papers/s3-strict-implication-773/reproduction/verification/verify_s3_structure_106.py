"""Pure-integer structural verifier for METAPHYSICA_S3_ONEVAR_COUNT (1.0.6)."""

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(str(msg))


def quotient_by_monolith(tbl, mono_atom):
    elems = [x for x in range(len(tbl)) if x != mono_atom]
    idx_map = {x: i for i, x in enumerate(elems)}
    idx_map[mono_atom] = idx_map[0]
    return tuple(tuple(idx_map[tbl[x][y]] for y in elems) for x in elems)


# Shared pure-integer helpers inlined from verify_s3_structure_104.py (no runpy).
def load_tables(path: Path):
    tok = iter(map(int, path.read_text().split()))
    tables = []
    cnt = next(tok)
    for _ in range(cnt):
        n = next(tok)
        tables.append(tuple(tuple(next(tok) for _ in range(n)) for _ in range(n)))
    require(next(tok, None) is None, f"Trailing tokens in {path}")
    return tables


def verify_s3_algebra(tbl):
    n = len(tbl)
    require(n >= 2, "order < 2")
    require(all(len(r) == n and set(r) <= set(range(n)) for r in tbl), "invalid table entries")
    le = tuple(tuple(v == 0 for v in r) for r in tbl)
    for a in range(n):
        require(le[a][a], ("p1 refl", a))
        require(le[tbl[0][a]][a], ("p5", a))
    for a in range(n):
        for b in range(n):
            ab = tbl[a][b]
            require(a == b or not (le[a][b] and le[b][a]), ("p1 antisym", a, b))
            require(le[ab][0], ("p6", a, b))
            require(le[tbl[a][ab]][ab], ("p4", a, b))
            for c in range(n):
                require(not (le[a][b] and le[b][c]) or le[a][c], ("p1 trans", a, b, c))
                require(le[ab][tbl[tbl[c][a]][tbl[c][b]]], ("p2", a, b, c))
                require(le[ab][tbl[tbl[b][c]][tbl[a][c]]], ("p3", a, b, c))

    seen = {1}
    order = [1]
    for a in order:
        for b in list(order):
            for v in (tbl[a][b], tbl[b][a]):
                if v not in seen:
                    seen.add(v)
                    order.append(v)
    require(len(order) == n, "not 1-generated from g=1")

    common = None
    for u0 in range(n):
        for v0 in range(u0 + 1, n):
            par = list(range(n))

            def find(x):
                while par[x] != x:
                    x = par[x]
                return x

            queue = []

            def merge(x, y):
                rx, ry = find(x), find(y)
                if rx != ry:
                    if rx > ry:
                        rx, ry = ry, rx
                    par[ry] = rx
                    queue.append((x, y))

            merge(u0, v0)
            while queue:
                x, y = queue.pop(0)
                for z in range(n):
                    merge(tbl[x][z], tbl[y][z])
                    merge(tbl[z][x], tbl[z][y])
            merged = {(a, b) for a in range(n) for b in range(a + 1, n) if find(a) == find(b)}
            common = merged if common is None else (common & merged)
            require(common, "not subdirectly irreducible")
    return sorted(common), all(le[a][0] for a in range(n))


def generated_product(tables):
    seed = (1,) * len(tables)
    elems = [seed]
    deriv = [None]
    ids = {seed: 0}
    i = 0
    while i < len(elems):
        for j in range(i + 1):
            for src, dst in ((i, j), (j, i)):
                val = tuple(t[a][b] for t, a, b in zip(tables, elems[src], elems[dst]))
                if val not in ids:
                    ids[val] = len(elems)
                    elems.append(val)
                    deriv.append((src, dst))
        i += 1
    return elems, deriv, ids


def main():

    le8 = load_tables(ROOT.joinpath("inputs", "s3_si_le8.txt"))
    n10, = load_tables(ROOT.joinpath("witnesses", "s3_n10_si_witness.txt"))
    all13 = le8 + [n10]

    s4_idx = (0, 2, 5, 8)
    non_s4_q_idx = (1, 3, 4, 6, 7, 9, 10, 11, 12)
    non_s4_p_idx = (1, 3, 4, 6, 7, 9, 10, 11)

    elems_q, _, ids_q = generated_product(all13)
    elems_p, _, ids_p = generated_product(le8)
    require(len(elems_q) == 773 and len(elems_p) == 517, "closure mismatch")

    # 1. Global fiberwise Boolean-cube decomposition of Q (769 + 4) and P (513 + 4)
    fibers_q = {}
    for v in elems_q:
        key = tuple(v[j] for j in s4_idx)
        fibers_q.setdefault(key, []).append(v)
    require(len(fibers_q) == 9, ("S4 fiber count", len(fibers_q)))

    s4_star = (0, 2, 0, 4)
    i_s4 = (0, 0, 0, 0)
    exc_q_ids = []
    main_q_count = 0
    var_sets = {}

    for s, vs in fibers_q.items():
        if s in (i_s4, s4_star):
            vs_main = [v for v in vs if v[6] != 2]
            vs_exc = [ids_q[v] for v in vs if v[6] == 2]
            require(len(vs_exc) == 2, ("exceptional count", s, vs_exc))
            exc_q_ids.extend(vs_exc)
        else:
            vs_main = vs

        coord_sets = {k: sorted({v[k] for v in vs_main}) for k in non_s4_q_idx}
        prod_size = 1
        for vals in coord_sets.values():
            require(len(vals) in (1, 2), ("non-binary fiber coord", s, vals))
            prod_size *= len(vals)
        require(prod_size == len(vs_main), ("not full Cartesian cube", s, prod_size, len(vs_main)))
        main_q_count += len(vs_main)
        var_sets[s] = frozenset(k for k, vals in coord_sets.items() if len(vals) == 2)

    require(main_q_count == 769, ("Q_cube size", main_q_count))
    require(sorted(exc_q_ids) == [9, 14, 26, 39], ("exceptional ids", exc_q_ids))

    # Verify P = P_cube U {t9, t14, t26, t39} (513 + 4) and bijection outside I_S4
    fibers_p = {}
    for v in elems_p:
        key = tuple(v[j] for j in s4_idx)
        fibers_p.setdefault(key, []).append(v)

    main_p_count = 0
    exc_p_ids = []
    for s, vs in fibers_p.items():
        if s in (i_s4, s4_star):
            vs_main = [v for v in vs if v[6] != 2]
            vs_exc = [ids_p[v] for v in vs if v[6] == 2]
            require(len(vs_exc) == 2, ("P exceptional count", s, vs_exc))
            exc_p_ids.extend(vs_exc)
        else:
            vs_main = vs
        coord_sets = {k: sorted({v[k] for v in vs_main}) for k in non_s4_p_idx}
        prod_size = 1
        for vals in coord_sets.values():
            require(len(vals) in (1, 2), ("P non-binary coord", s, vals))
            prod_size *= len(vals)
        require(prod_size == len(vs_main), ("P not full Cartesian cube", s, prod_size, len(vs_main)))
        main_p_count += len(vs_main)

    require(main_p_count == 513, ("P_cube size", main_p_count))
    require(sorted(exc_p_ids) == [9, 14, 26, 39], ("P exceptional ids", exc_p_ids))
    non_i_q = [v for v in elems_q if tuple(v[j] for j in s4_idx) != i_s4]
    non_i_p = [v for v in elems_p if tuple(v[j] for j in s4_idx) != i_s4]
    require(len(non_i_q) == 259 and len(non_i_p) == 259, "outside I_S4 count mismatch")

    # 2. Isotone property of V(s) on H_S4 = F1(S4->) \ {g_S4}
    def s4_le(a, b):
        return all(all13[j][a[idx]][b[idx]] == 0 for idx, j in enumerate(s4_idx))

    h_s4 = [s for s in fibers_q if s != (1, 1, 1, 1)]
    require(len(h_s4) == 8, "H_S4 size")
    isotone_h_s4 = all(
        var_sets[s1].issubset(var_sets[s2])
        for s1 in h_s4
        for s2 in h_s4
        if s4_le(s1, s2)
    )
    require(isotone_h_s4, "V(s) not isotone on H_S4")

    # 3. Monolith-quotient dichotomy across all 12 nontrivial factors (k=1..12)
    for k in (2, 5, 8):
        mono, is_s4 = verify_s3_algebra(all13[k])
        require(is_s4 and len(mono) == 1, ("S4 monolith check", k))
        qk = quotient_by_monolith(all13[k], mono[0][1])
        alt = all13[:k] + [qk] + all13[k + 1:]
        e_alt, _, _ = generated_product(alt)
        require(len(e_alt) == 773, ("S4 monolith quotient collapsed", k, len(e_alt)))

    expected_non_a7_drops = {
        1: 387,
        3: 393,
        4: 405,
        7: 445,
        9: 405,
        10: 485,
        11: 453,
        12: 517,
    }
    non_a7_matches = 0
    for k, exp_drop in expected_non_a7_drops.items():
        mono, is_s4 = verify_s3_algebra(all13[k])
        require((not is_s4) and len(mono) == 1, ("non-S4 monolith check", k))
        qk = quotient_by_monolith(all13[k], mono[0][1])
        alt = all13[:k] + [qk] + all13[k + 1:]
        e_alt, _, _ = generated_product(alt)
        drop_factors = [all13[i] for i in range(13) if i != k]
        e_drop, _, _ = generated_product(drop_factors)
        require(len(e_alt) == exp_drop and len(e_drop) == exp_drop, ("monolith vs drop", k, len(e_alt), len(e_drop)))
        non_a7_matches += 1
    require(non_a7_matches == 8, "non_a7_matches")

    # Unique behavior of A7 (k=6)
    mono_a7, is_s4_a7 = verify_s3_algebra(all13[6])
    require((not is_s4_a7) and mono_a7 == [(0, 2)], ("A7 monolith", mono_a7))
    q_a7 = quotient_by_monolith(all13[6], 2)
    require(q_a7 == ((0, 0, 2), (2, 0, 2), (0, 0, 0)), ("A7/{0,2} table", q_a7))
    require(verify_s3_algebra(q_a7) == ([(0, 2)], False), "A7/{0,2} not SI non-S4")

    e_q_mu_a7, _, _ = generated_product(all13[:6] + [q_a7] + all13[7:])
    e_p_mu_a7, _, _ = generated_product(le8[:6] + [q_a7] + le8[7:])
    q_mu_fibs = sorted(Counter(tuple(v[j] for j in s4_idx) for v in e_q_mu_a7).values())
    p_mu_fibs = sorted(Counter(tuple(v[j] for j in s4_idx) for v in e_p_mu_a7).values())
    require(len(e_q_mu_a7) == 765 and q_mu_fibs == [1, 2, 2, 8, 16, 32, 64, 128, 512], ("Q/mu_A7", q_mu_fibs))
    require(len(e_p_mu_a7) == 509 and p_mu_fibs == [1, 2, 2, 8, 16, 32, 64, 128, 256], ("P/mu_A7", p_mu_fibs))

    # 4. Negative controls:
    # (a) Isotone V(s) fails when g_S4 is included in F1(S4->)
    all_s4 = list(fibers_q.keys())
    neg1_ok = not all(
        var_sets[s1].issubset(var_sets[s2])
        for s1 in all_s4
        for s2 in all_s4
        if s4_le(s1, s2)
    )
    require(neg1_ok, "negative control 1 failed")

    # (b) For A7, |Q/mu_A7| (765) strictly exceeds |Q_{\ A7}| (385)
    e_drop_a7, _, _ = generated_product([all13[i] for i in range(13) if i != 6])
    neg2_ok = len(e_drop_a7) == 385 and len(e_q_mu_a7) != len(e_drop_a7)
    require(neg2_ok, "negative control 2 failed")

    print(
        "S3_STRUCTURE_106_VERIFIED "
        "Q_cube=769+4 P_cube=513+4 isotone_H_S4=1 "
        "Q_mu_A7=765 P_mu_A7=509 non_A7_drop_match=8/8 neg_ctrl=2/2"
    )


if __name__ == "__main__":
    main()
