"""Pure-integer structural verifier for METAPHYSICA_S3_ONEVAR_COUNT (1.0.4)."""

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(str(msg))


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


def unique_extension_check(n10):
    """Exhaustively verify B is the unique 1-gen SI S3-> extension of H_B = B \\ {1}."""
    m = 9
    b_to_h = {0: 0, 2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6, 8: 7, 9: 8}
    h_to_b = {v: k for k, v in b_to_h.items()}
    h_tbl = tuple(tuple(b_to_h[n10[h_to_b[a]][h_to_b[b]]] for b in range(m)) for a in range(m))
    le_h = tuple(tuple(h_tbl[a][b] == 0 for b in range(m)) for a in range(m))

    def to_n(x):
        return 0 if x == 0 else x + 1

    col_g = [-1] * m
    col_sols = []

    def bt_col(x):
        if x == m:
            col_sols.append(tuple(col_g))
            return
        if x == 0:
            for u in range(m):
                col_g[0] = u
                if u == 0:
                    for k in range(1, m):
                        col_g[k] = 0
                    col_sols.append(tuple(col_g))
                    for k in range(1, m):
                        col_g[k] = -1
                else:
                    bt_col(1)
            col_g[0] = -1
            return
        if le_h[x][col_g[0]]:
            col_g[x] = 0
            bt_col(x + 1)
            col_g[x] = -1
            return
        for v in range(m):
            if not le_h[h_tbl[x][v]][v]:
                continue
            ok = True
            for y in range(x):
                if le_h[y][x] and not le_h[v][col_g[y]]:
                    ok = False
                    break
                if le_h[x][y] and not le_h[col_g[y]][v]:
                    ok = False
                    break
            if not ok or not le_h[v][h_tbl[x][col_g[0]]]:
                continue
            col_g[x] = v
            bt_col(x + 1)
            col_g[x] = -1

    bt_col(0)
    row_g = [-1] * m
    uniq = []
    for cg in col_sols:
        u = cg[0]

        def bt_row(x):
            if x == m:
                tbl = [[0] * 10 for _ in range(10)]
                for a in range(m):
                    na = to_n(a)
                    tbl[na][1] = to_n(cg[a])
                    tbl[1][na] = to_n(row_g[a])
                    for b in range(m):
                        tbl[na][to_n(b)] = to_n(h_tbl[a][b])
                tbl[1][1] = 0
                cand = tuple(tuple(r) for r in tbl)
                try:
                    verify_s3_algebra(cand)
                except RuntimeError:
                    return
                if not any(tables_iso_with_g(cand, prev) for prev in uniq):
                    uniq.append(cand)
                return

            for v in range(1, m):
                if not le_h[v][h_tbl[u][x]]:
                    continue
                ok = True
                for y in range(m):
                    if cg[y] == 0 and not le_h[v][h_tbl[y][x]]:
                        ok = False
                        break
                if not ok:
                    continue
                for y in range(x):
                    if le_h[y][x] and not le_h[row_g[y]][v]:
                        ok = False
                        break
                    if le_h[x][y] and not le_h[v][row_g[y]]:
                        ok = False
                        break
                if not ok:
                    continue
                if v < x and not le_h[row_g[v]][v]:
                    continue
                if v == x and not le_h[v][v]:
                    continue
                if x > 0 and not le_h[row_g[0]][h_tbl[x][v]]:
                    continue
                row_g[x] = v
                bt_row(x + 1)
                row_g[x] = -1

        bt_row(0)

    require(len(uniq) == 1, f"expected unique extension of H_B, got {len(uniq)}")
    require(tables_iso_with_g(uniq[0], n10), "unique extension is not isomorphic to B")


def main():
    le8 = load_tables(ROOT.joinpath("inputs", "s3_si_le8.txt"))
    n10, = load_tables(ROOT.joinpath("witnesses", "s3_n10_si_witness.txt"))
    all13 = le8 + [n10]

    # 1. Left-implication row of B and maximality of g in B
    zeros_row_g = [j for j, v in enumerate(n10[1]) if v == 0]
    require(zeros_row_g == [1], ("row_g zeros", zeros_row_g))
    require(len(set(n10[1])) == 7, ("B row_g size", len(set(n10[1]))))

    # 2. Exact S4-class partition of P (517) and Q (773)
    elems_p, deriv_p, ids_p = generated_product(le8)
    elems_q, deriv_q, ids_q = generated_product(all13)
    require(len(elems_p) == 517 and len(elems_q) == 773, "closure size mismatch")

    s4_idx = [i for i, t in enumerate(le8) if verify_s3_algebra(t)[1]]
    require(s4_idx == [0, 2, 5, 8], s4_idx)

    s4_counts_p = Counter(tuple(v[i] for i in s4_idx) for v in elems_p)
    s4_counts_q = Counter(tuple(v[i] for i in s4_idx) for v in elems_q)
    require(sorted(s4_counts_p.values()) == [1, 4, 4, 8, 18, 32, 64, 128, 258], s4_counts_p)
    require(sorted(s4_counts_q.values()) == [1, 4, 4, 8, 18, 32, 64, 128, 514], s4_counts_q)

    # 3. Verify all 256 doubletons lie over S4-tautology (0,0,0,0) and exact 2 singletons in I_S4
    fibers = {}
    for q_idx, vec in enumerate(elems_q):
        fibers.setdefault(vec[:12], []).append((q_idx, vec[12]))

    doubletons = [pvec for pvec, lst in fibers.items() if len(lst) == 2]
    require(len(doubletons) == 256, len(doubletons))
    require(
        all(tuple(pvec[i] for i in s4_idx) == (0, 0, 0, 0) for pvec in doubletons),
        "doubleton outside I_S4",
    )

    i_s4_singletons = [
        (ids_p[pvec], lst[0][0], lst[0][1])
        for pvec, lst in fibers.items()
        if len(lst) == 1 and tuple(pvec[i] for i in s4_idx) == (0, 0, 0, 0)
    ]
    require(sorted(i_s4_singletons) == [(9, 9, 0), (26, 26, 0)], i_s4_singletons)
    require(deriv_p[9] == (5, 0) and deriv_q[9] == (5, 0), "index 9 deriv mismatch")
    require(deriv_p[26] == (11, 0) and deriv_q[26] == (11, 0), "index 26 deriv mismatch")

    # 4. Verify left-row in Q has 7 values and x -> p in Q has 16 values, and only p_Q is not <= I_Q
    row_g_q = {tuple(t[1][x] for t, x in zip(all13, vec)) for vec in elems_q}
    col_g_q = {tuple(t[x][1] for t, x in zip(all13, vec)) for vec in elems_q}
    not_le_i_q = [i for i, vec in enumerate(elems_q) if not all(t[x][0] == 0 for t, x in zip(all13, vec))]
    require(len(row_g_q) == 7 and len(col_g_q) == 16 and not_le_i_q == [0], "Q row/col/max mismatch")

    # 5. Uniqueness of B over H_B = B \ {1}
    unique_extension_check(n10)

    # 6. Negative controls: corrupted B must fail verify_s3_algebra
    bad_s4 = [list(r) for r in n10]
    bad_s4[1][0] = 0
    failed = False
    try:
        verify_s3_algebra(tuple(tuple(r) for r in bad_s4))
    except RuntimeError:
        failed = True
    require(failed, "negative control bad_s4 unexpectedly passed")

    bad_p4 = [list(r) for r in n10]
    bad_p4[1][5] = 8
    failed_p4 = False
    try:
        verify_s3_algebra(tuple(tuple(r) for r in bad_p4))
    except RuntimeError:
        failed_p4 = True
    require(failed_p4, "negative control bad_p4 unexpectedly passed")

    print(
        "S3_STRUCTURE_104_VERIFIED "
        "row_g=7 col_g=16 s4_P=[1,4,4,8,18,32,64,128,258] "
        "s4_Q=[1,4,4,8,18,32,64,128,514] i_s4_singletons=[9,26] "
        "unique_ext_HB=1 neg_ctrl=2/2"
    )


if __name__ == "__main__":
    main()
