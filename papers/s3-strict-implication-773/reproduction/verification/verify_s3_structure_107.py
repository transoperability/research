"""Pure-integer structural verifier for METAPHYSICA_S3_ONEVAR_COUNT (1.0.7)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def require(cond, msg="verification failed"):
    if not cond:
        raise RuntimeError(str(msg))


def build_mul(tables, elems, ids):
    k = len(tables)
    n = len(elems)
    mul = [[0] * n for _ in range(n)]
    for i, a in enumerate(elems):
        for j, b in enumerate(elems):
            mul[i][j] = ids[tuple(tables[c][a[c]][b[c]] for c in range(k))]
    return mul


def analyze_poset_and_coatoms(tables, elems, ids, non_s4_idx, verify_s3_algebra):
    n = len(elems)
    k = len(tables)
    mul = build_mul(tables, elems, ids)
    i_id = ids[tuple([0] * k)]
    g_id = ids[tuple([1] * k)]

    leq = [[mul[x][y] == i_id for y in range(n)] for x in range(n)]
    not_below_i = [x for x in range(n) if not leq[x][i_id]]
    require(not_below_i == [g_id], ("not_below_I", not_below_i))

    # Minimal elements
    mins = [x for x in range(n) if sum(1 for y in range(n) if leq[y][x]) == 1]
    require(len(mins) == 2, ("minimal count", len(mins)))
    m1, m2 = mins[0], mins[1]
    up1 = {y for y in range(n) if leq[m1][y]}
    up2 = {y for y in range(n) if leq[m2][y]}
    require(len(up1 | up2) == n, "minimal upsets do not cover algebra")

    # Coatoms of H = A \ {I, g}
    below_i = [x for x in range(n) if x != i_id and leq[x][i_id]]
    coatoms = [
        x for x in below_i
        if not any(x != y and leq[x][y] for y in below_i)
    ]

    # Single-coordinate monolith atoms e_j for j in non_s4_idx
    monolith_atoms = {}
    for j in non_s4_idx:
        mono, _ = verify_s3_algebra(tables[j])
        require(len(mono) == 1, ("non-minimal monolith", j, mono))
        pair = mono[0]
        atom = pair[1] if pair[0] == 0 else pair[0]
        require(atom != 0, ("zero monolith atom", j, mono))
        vec = [0] * k
        vec[j] = atom
        vec_t = tuple(vec)
        require(vec_t in ids, ("monolith atom missing", j))
        monolith_atoms[j] = ids[vec_t]

    require(set(coatoms) == set(monolith_atoms.values()), "coatom-factor bijection failed")
    require(all(c in (up1 & up2) for c in coatoms), "coatom not above both minimals")

    return mul, i_id, g_id, mins, len(up1), len(up2), len(up1 & up2), coatoms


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

    non_s4_q_idx = (1, 3, 4, 6, 7, 9, 10, 11, 12)
    non_s4_p_idx = (1, 3, 4, 6, 7, 9, 10, 11)

    elems_q, _, ids_q = generated_product(all13)
    elems_p, _, ids_p = generated_product(le8)
    require(len(elems_q) == 773 and len(elems_p) == 517, "closure mismatch")

    mul_q, _, _, mins_q, uq1, uq2, uq12, coatoms_q = analyze_poset_and_coatoms(
        all13, elems_q, ids_q, non_s4_q_idx, verify_s3_algebra
    )
    require((uq1, uq2, uq12) == (393, 764, 384), ("Q minimal upsets", uq1, uq2, uq12))
    require(len(coatoms_q) == 9, ("Q coatoms", len(coatoms_q)))

    _, _, _, _, up1, up2, up12, coatoms_p = analyze_poset_and_coatoms(
        le8, elems_p, ids_p, non_s4_p_idx, verify_s3_algebra
    )
    require((up1, up2, up12) == (265, 508, 256), ("P minimal upsets", up1, up2, up12))
    require(len(coatoms_p) == 8, ("P coatoms", len(coatoms_p)))

    # Right-implication image dichotomy in Q: |{x -> a : x in Q}| in {2^r, 2^r + 1}
    pow2_set = {1, 2, 4, 8, 16, 32, 64, 128, 256, 512}
    pow2_plus1_set = {p + 1 for p in pow2_set}
    count_pow2 = 0
    count_pow2_plus1 = 0
    max_img = 0
    for a in range(len(elems_q)):
        sz = len({mul_q[x][a] for x in range(len(elems_q))})
        if sz in pow2_set:
            count_pow2 += 1
        elif sz in pow2_plus1_set:
            count_pow2_plus1 += 1
        else:
            raise RuntimeError(f"Unexpected right-implication image size {sz} at a={a}")
        if sz > max_img:
            max_img = sz

    require(count_pow2 == 8 and count_pow2_plus1 == 765, ("image dichotomy counts", count_pow2, count_pow2_plus1))
    require(max_img == 512, ("max right-implication image", max_img))

    # Negative controls:
    # 1. Injecting an S4-> factor index (0 = A1) into non_s4_q_idx must fail coatom bijection
    neg_ctrl = 0
    try:
        analyze_poset_and_coatoms(
            all13, elems_q, ids_q, (0,) + non_s4_q_idx, verify_s3_algebra
        )
    except RuntimeError:
        neg_ctrl += 1

    # 2. Dropping B (index 12) from non_s4_q_idx must fail coatom bijection on Q
    try:
        analyze_poset_and_coatoms(
            all13, elems_q, ids_q, non_s4_p_idx, verify_s3_algebra
        )
    except RuntimeError:
        neg_ctrl += 1

    require(neg_ctrl == 2, "negative controls failed")
    print(
        f"S3_STRUCTURE_107_VERIFIED coatoms_Q={len(coatoms_q)} coatoms_P={len(coatoms_p)} "
        f"mins_Q={len(mins_q)} img_pow2={count_pow2} img_pow2_p1={count_pow2_plus1} "
        f"max_img={max_img} neg_ctrl={neg_ctrl}/2"
    )


if __name__ == "__main__":
    main()
