"""Pure-integer structural verifier for METAPHYSICA_S3_ONEVAR_COUNT (1.0.5)."""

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


def tables_iso_with_g(t1, t2):
    n = len(t1)
    if len(t2) != n:
        return False
    used = 3
    perm = [-1] * n
    perm[0] = 0
    perm[1] = 1

    def bt(a):
        nonlocal used
        if a == n:
            return all(perm[t1[i][j]] == t2[perm[i]][perm[j]] for i in range(n) for j in range(n))
        for b in range(2, n):
            if (used >> b) & 1:
                continue
            ok = True
            for x in range(a):
                bx = perm[x]
                if t1[a][x] < a and perm[t1[a][x]] != t2[b][bx]:
                    ok = False
                    break
                if t1[x][a] < a and perm[t1[x][a]] != t2[bx][b]:
                    ok = False
                    break
            if not ok:
                continue
            if (t1[a][a] == 0) != (t2[b][b] == 0):
                continue
            perm[a] = b
            used |= 1 << b
            if bt(a + 1):
                return True
            used ^= 1 << b
        return False

    return bt(2)


def main():

    le8 = load_tables(ROOT.joinpath("inputs", "s3_si_le8.txt"))
    n10, = load_tables(ROOT.joinpath("witnesses", "s3_n10_si_witness.txt"))
    all13 = le8 + [n10]

    s4_idx = [0, 2, 5, 8]
    non_s4_p_idx = [1, 3, 4, 6, 7, 9, 10, 11]
    non_s4_q_idx = [1, 3, 4, 6, 7, 9, 10, 11, 12]

    # 1. Verify A6 x A9 already generates F1(S4->) (9 elements), and A8/{0,2} ~= A6, A11/{0,2} ~= A9
    elems_s4_pair, _, _ = generated_product([all13[5], all13[8]])
    require(len(elems_s4_pair) == 9, ("A6 x A9 size", len(elems_s4_pair)))

    q_a8 = quotient_by_monolith(all13[7], 2)
    q_a11 = quotient_by_monolith(all13[10], 2)
    require(tables_iso_with_g(q_a8, all13[5]), "A8/{0,2} not iso to A6")
    require(tables_iso_with_g(q_a11, all13[8]), "A11/{0,2} not iso to A9")

    # 2. Minimal non-S4 generating sets for P (8 factors) and Q (9 factors)
    elems_p8, _, _ = generated_product([all13[i] for i in non_s4_p_idx])
    elems_q9, _, _ = generated_product([all13[i] for i in non_s4_q_idx])
    require(len(elems_p8) == 517, ("N8 closure", len(elems_p8)))
    require(len(elems_q9) == 773, ("N9 closure", len(elems_q9)))

    p_drop_sizes = []
    for k in non_s4_p_idx:
        sub = [all13[i] for i in non_s4_p_idx if i != k]
        esub, _, _ = generated_product(sub)
        p_drop_sizes.append(len(esub))
    require(p_drop_sizes == [259, 265, 277, 257, 317, 277, 197, 325], ("p_drop_sizes", p_drop_sizes))

    q_drop_sizes = []
    for k in non_s4_q_idx:
        sub = [all13[i] for i in non_s4_q_idx if i != k]
        esub, _, _ = generated_product(sub)
        q_drop_sizes.append(len(esub))
    require(q_drop_sizes == [387, 393, 405, 385, 445, 405, 485, 453, 517], ("q_drop_sizes", q_drop_sizes))

    # 3. Boolean-cube decomposition of I_S4(P) and I_S4(Q)
    elems_p, _, ids_p = generated_product(le8)
    elems_q, _, ids_q = generated_product(all13)
    require(len(elems_p) == 517 and len(elems_q) == 773, "closure mismatch")

    c_vals = {1: 2, 3: 2, 4: 2, 6: 3, 7: 2, 9: 2, 10: 2, 11: 2, 12: 3}
    for k, c in c_vals.items():
        t = all13[k]
        require((t[0][0], t[0][c], t[c][0], t[c][c]) == (0, c, 0, 0), ("not C2 subalgebra", k, c))

    i_s4_q = [v for v in elems_q if tuple(v[j] for j in s4_idx) == (0, 0, 0, 0)]
    require(len(i_s4_q) == 514, ("I_S4(Q) size", len(i_s4_q)))

    cube_q = [v for v in i_s4_q if all(v[k] in (0, c_vals[k]) for k in non_s4_q_idx)]
    non_cube_q = [ids_q[v] for v in i_s4_q if not all(v[k] in (0, c_vals[k]) for k in non_s4_q_idx)]
    require(len(cube_q) == 512, ("cube_q size", len(cube_q)))
    require(sorted(non_cube_q) == [9, 26], ("non_cube_q", non_cube_q))
    require(elems_q[9][6] == 2 and elems_q[9][12] == 0, "t9 coords mismatch")
    require(elems_q[26][6] == 2 and elems_q[26][12] == 0, "t26 coords mismatch")

    cube_q_set = set(cube_q)
    for u in cube_q:
        for v in cube_q:
            imp = tuple(t[a][b] for t, a, b in zip(all13, u, v))
            require(imp in cube_q_set, "cube_q not closed under implication")

    i_s4_p = [v for v in elems_p if tuple(v[j] for j in s4_idx) == (0, 0, 0, 0)]
    cube_p = [v for v in i_s4_p if all(v[k] in (0, c_vals[k]) for k in non_s4_p_idx)]
    non_cube_p = [ids_p[v] for v in i_s4_p if not all(v[k] in (0, c_vals[k]) for k in non_s4_p_idx)]
    require(len(cube_p) == 256, ("cube_p size", len(cube_p)))
    require(sorted(non_cube_p) == [9, 26], ("non_cube_p", non_cube_p))

    # 4. Right-implication image col_g projection between P and Q
    col_g_q = sorted({ids_q[tuple(t[x][1] for t, x in zip(all13, v))] for v in elems_q})
    col_g_p_proj = sorted({ids_p[elems_q[i][:12]] for i in col_g_q})
    require(len(col_g_q) == 16 and col_g_q == col_g_p_proj, ("col_g proj mismatch", col_g_q, col_g_p_proj))

    # 5. Negative controls: (a) dropping a non-S4 factor must fail to reach 773; (b) non-cube element fails cube test
    sub_no_b, _, _ = generated_product([all13[i] for i in non_s4_p_idx])
    neg1_ok = len(sub_no_b) < 773
    require(neg1_ok, "negative control 1 failed")

    neg2_ok = not all(elems_q[9][k] in (0, c_vals[k]) for k in non_s4_q_idx)
    require(neg2_ok, "negative control 2 failed")

    print(
        "S3_STRUCTURE_105_VERIFIED "
        "N8=517 N9=773 cube_P=256+2 cube_Q=512+2 "
        "col_g_proj=16 neg_ctrl=2/2"
    )


if __name__ == "__main__":
    main()
