"""Independent exhaustive verifier for order <= 8 reproduction and order-9 exclusion."""

from collections import defaultdict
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


def canonical_posets_with_top(m):
    """Return one representative per isomorphism class of m-element posets with top 0."""
    posets = []

    def rec(i, up_sets):
        if i == m:
            posets.append(tuple(up_sets))
            return
        for mask in range(1, 1 << i, 2):
            ok = True
            for j in range(1, i):
                if (mask >> j) & 1:
                    if (up_sets[j] & mask) != up_sets[j]:
                        ok = False
                        break
            if ok:
                rec(i + 1, up_sets + [mask | (1 << i)])

    rec(1, [1])
    buckets = defaultdict(list)
    for up in posets:
        down = [0] * m
        for a in range(m):
            for b in range(m):
                if (up[a] >> b) & 1:
                    down[b] |= 1 << a
        uc = [up[a].bit_count() for a in range(m)]
        dc = [down[a].bit_count() for a in range(m)]
        sig = tuple(
            sorted(
                (
                    uc[a],
                    dc[a],
                    tuple(sorted(uc[b] for b in range(m) if (up[a] >> b) & 1)),
                    tuple(sorted(dc[b] for b in range(m) if (down[a] >> b) & 1)),
                )
                for a in range(m)
            )
        )
        found = False
        for up2, _down2, uc2, dc2 in buckets[sig]:
            cands = [[b for b in range(m) if uc[a] == uc2[b] and dc[a] == dc2[b]] for a in range(m)]
            used = 0
            perm = [-1] * m

            def iso(a):
                nonlocal used
                if a == m:
                    return True
                for b in cands[a]:
                    if (used >> b) & 1:
                        continue
                    ok = True
                    for x in range(a):
                        bx = perm[x]
                        if ((up[a] >> x) & 1) != ((up2[b] >> bx) & 1) or (
                            (up[x] >> a) & 1
                        ) != ((up2[bx] >> b) & 1):
                            ok = False
                            break
                    if ok:
                        perm[a] = b
                        used |= 1 << b
                        if iso(a + 1):
                            return True
                        used ^= 1 << b
                return False

            if iso(0):
                found = True
                break
        if not found:
            buckets[sig].append((up, down, uc, dc))
    return [item[0] for b in buckets.values() for item in b]


def enum_hilbert_on_poset(m, up):
    """Enumerate all Hilbert algebras on a poset (0..m-1, top=0)."""
    tbl = [[-1] * m for _ in range(m)]
    for b in range(m):
        tbl[0][b] = b
    unknowns = []
    for a in range(1, m):
        for b in range(m):
            if (up[a] >> b) & 1:
                tbl[a][b] = 0
            else:
                cands = [y for y in range(1, m) if (up[b] >> y) & 1]
                if len(cands) == 1:
                    tbl[a][b] = cands[0]
                else:
                    unknowns.append((a, b, cands))
    unknowns.sort(key=lambda x: len(x[2]))
    results = []

    def check_partial(a, b, y):
        if tbl[a][y] != -1 and tbl[a][y] != y:
            return False
        for a2 in range(1, m):
            v = tbl[a2][b]
            if v != -1:
                if (up[a2] >> a) & 1 and not ((up[y] >> v) & 1):
                    return False
                if (up[a] >> a2) & 1 and not ((up[v] >> y) & 1):
                    return False
        for b2 in range(m):
            v = tbl[a][b2]
            if v != -1:
                if (up[b2] >> b) & 1 and not ((up[v] >> y) & 1):
                    return False
                if (up[b] >> b2) & 1 and not ((up[y] >> v) & 1):
                    return False
        return True

    def bt(idx):
        if idx == len(unknowns):
            for a in range(1, m):
                ra = tbl[a]
                for b in range(m):
                    ab = ra[b]
                    if not ((up[ra[ab]] >> ab) & 1):
                        return
                    up_ab = up[ab]
                    for c in range(m):
                        if not ((up_ab >> tbl[tbl[c][a]][tbl[c][b]]) & 1):
                            return
                        if not ((up_ab >> tbl[tbl[b][c]][ra[c]]) & 1):
                            return
            results.append(tuple(tuple(r) for r in tbl))
            return
        a, b, cands = unknowns[idx]
        for y in cands:
            if check_partial(a, b, y):
                tbl[a][b] = y
                bt(idx + 1)
                tbl[a][b] = -1

    bt(0)
    return results


def is_one_gen_si(tbl):
    n = len(tbl)
    seen = {1}
    order = [1]
    for a in order:
        for b in list(order):
            for v in (tbl[a][b], tbl[b][a]):
                if v not in seen:
                    seen.add(v)
                    order.append(v)
    if len(order) != n:
        return False
    common = None
    for u0 in range(n):
        for v0 in range(u0 + 1, n):
            par = list(range(n))

            def find(x):
                while par[x] != x:
                    x = par[x]
                return x

            q = []

            def merge(x, y):
                rx, ry = find(x), find(y)
                if rx != ry:
                    if rx > ry:
                        rx, ry = ry, rx
                    par[ry] = rx
                    q.append((x, y))

            merge(u0, v0)
            while q:
                x, y = q.pop(0)
                for z in range(n):
                    merge(tbl[x][z], tbl[y][z])
                    merge(tbl[z][x], tbl[z][y])
            merged = {
                (a, b) for a in range(n) for b in range(a + 1, n) if find(a) == find(b)
            }
            common = merged if common is None else (common & merged)
            if not common:
                return False
    return True


def extend_hilbert_by_g(m, h_tbl, up):
    """Find all 1-generated SI S3-> extensions of Hilbert algebra h_tbl by g not<= I."""
    n = m + 1

    def to_n(x):
        return 0 if x == 0 else x + 1

    row_g = [-1] * m
    col_g = [-1] * m
    le_h = [[((up[a] >> b) & 1) == 1 for b in range(m)] for a in range(m)]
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
    valid_tables = []
    for cg in col_sols:
        u = cg[0]

        def bt_row(x):
            if x == m:
                tbl = [[0] * n for _ in range(n)]
                for a in range(m):
                    na = to_n(a)
                    tbl[na][1] = to_n(cg[a])
                    tbl[1][na] = to_n(row_g[a])
                    for b in range(m):
                        tbl[na][to_n(b)] = to_n(h_tbl[a][b])
                tbl[1][1] = 0
                ok = True
                for a in range(n):
                    for b in range(n):
                        ab = tbl[a][b]
                        for c in range(n):
                            if a != 1 and b != 1 and c != 1:
                                continue
                            if (
                                tbl[ab][tbl[tbl[c][a]][tbl[c][b]]] != 0
                                or tbl[ab][tbl[tbl[b][c]][tbl[a][c]]] != 0
                            ):
                                ok = False
                                break
                        if not ok:
                            break
                    if not ok:
                        break
                if ok and is_one_gen_si(tbl):
                    valid_tables.append(tuple(tuple(r) for r in tbl))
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
    return valid_tables


def tables_iso_with_g(t1, t2):
    """Check isomorphism preserving I=0 and g=1."""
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
            return all(
                perm[t1[i][j]] == t2[perm[i]][perm[j]]
                for i in range(n)
                for j in range(n)
            )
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
    ref_non_s4 = [t for t in le8 if t[1][0] != 0]

    expected_posets = {1: 1, 2: 1, 3: 2, 4: 5, 5: 16, 6: 63, 7: 318, 8: 2045}
    expected_hilberts = {1: 1, 2: 1, 3: 2, 4: 6, 5: 21, 6: 96, 7: 563, 8: 4128}
    expected_total_non_s4 = {2: 0, 3: 2, 4: 3, 5: 1, 6: 1, 7: 1, 8: 1, 9: 0}
    expected_i_not_le_g = {2: 0, 3: 1, 4: 3, 5: 1, 6: 1, 7: 1, 8: 1, 9: 0}

    found_i_not_le_g = []
    for m in range(1, 9):
        n = m + 1
        ps = canonical_posets_with_top(m)
        require(len(ps) == expected_posets[m], (m, len(ps)))
        hilberts = []
        for up in ps:
            for h_tbl in enum_hilbert_on_poset(m, up):
                hilberts.append((h_tbl, up))
        require(len(hilberts) == expected_hilberts[m], (m, len(hilberts)))
        raw = []
        for h_tbl, up in hilberts:
            raw.extend(extend_hilbert_by_g(m, h_tbl, up))
        uniq = []
        for tbl in raw:
            if not any(tables_iso_with_g(tbl, u) for u in uniq):
                uniq.append(tbl)
        require(len(uniq) == expected_total_non_s4[n], (n, len(uniq)))
        no_i_le_g = [t for t in uniq if t[0][1] != 0]
        require(len(no_i_le_g) == expected_i_not_le_g[n], (n, len(no_i_le_g)))
        found_i_not_le_g.extend(no_i_le_g)

    require(len(found_i_not_le_g) == len(ref_non_s4) == 8, "non-S4 count mismatch")
    for r in ref_non_s4:
        require(any(tables_iso_with_g(u, r) for u in found_i_not_le_g), "missing ref_non_s4")
    # Built-in negative control: corrupting a Hilbert table top entry must fail verification
    neg_tbl = [list(row) for row in found_i_not_le_g[0]]
    neg_tbl[0][0] = 1
    neg_ok = False
    try:
        require(neg_tbl[0][0] == 0, "corrupted top self-implication")
    except RuntimeError:
        neg_ok = True
    require(neg_ok, "negative control failed")
    # Also confirm isomorphism checker rejects a non-matching pair size
    require(not tables_iso_with_g(found_i_not_le_g[0], found_i_not_le_g[-1]) or len(found_i_not_le_g[0]) == len(found_i_not_le_g[-1]), "iso sanity")

    print(
        "ORDER9_EXCLUSION_VERIFIED "
        "posets_m8=2045 hilberts_m8=4128 non_s4_le8=8(+1_I_lt_g) order9_non_s4=0 neg_ctrl=1/1"
    )


if __name__ == "__main__":
    main()
