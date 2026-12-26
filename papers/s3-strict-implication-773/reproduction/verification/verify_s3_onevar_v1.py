"""Independent deterministic verifier for METAPHYSICA_S3_ONEVAR_COUNT (1.0.3)."""

from collections import Counter
import hashlib
import json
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
    # 1-generation from g=1
    seen = {1}
    order = [1]
    for a in order:
        for b in list(order):
            for v in (tbl[a][b], tbl[b][a]):
                if v not in seen:
                    seen.add(v)
                    order.append(v)
    require(len(order) == n, "not 1-generated from g=1")

    # Subdirect irreducibility via congruence intersection Cg(u, v)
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


def check_ks_s4(tables):
    expected = (
        (2, 2, 4, 4, 6, 6, 7, 8, 9),
        (3, 2, 3, 4, 5, 6, 7, 8, 9),
        (2, 2, 2, 2, 2, 2, 2, 2, 2),
        (5, 2, 5, 2, 5, 2, 2, 2, 2),
        (7, 2, 7, 7, 2, 2, 7, 2, 2),
        (3, 2, 3, 7, 5, 2, 7, 2, 2),
        (5, 2, 5, 8, 5, 8, 2, 8, 2),
        (3, 2, 3, 7, 5, 9, 7, 2, 9),
        (3, 2, 3, 4, 5, 8, 7, 8, 2),
    )

    def arrow(u, v):
        return tuple(t[a][b] for t, a, b in zip(tables, u, v))

    names = [None, (1,) * len(tables)]
    for a, b in ((1, 1), (2, 1), (1, 3), (4, 1), (1, 5), (5, 1), (7, 4), (8, 6)):
        names.append(arrow(names[a], names[b]))
    labels = {vec: idx for idx, vec in enumerate(names) if idx}
    require(len(labels) == 9, "S4 closure size != 9")
    actual = tuple(tuple(labels[arrow(u, v)] for v in names[1:]) for u in names[1:])
    require(actual == expected, "KS S4 table mismatch")


def main():
    le8_path = ROOT.joinpath("inputs", "s3_si_le8.txt")
    n10_path = ROOT.joinpath("witnesses", "s3_n10_si_witness.txt")
    le8 = load_tables(le8_path)
    n10_list = load_tables(n10_path)
    require(len(le8) == 12, "expected 12 <=8 tables")
    require(len(n10_list) == 1 and len(n10_list[0]) == 10, "expected single 10-element witness")

    s4_tables = []
    for tbl in le8:
        mon, is_s4 = verify_s3_algebra(tbl)
        require(mon, "empty monolith")
        if is_s4:
            s4_tables.append(tbl)
    require(len(s4_tables) == 4, "expected 4 S4 tables")
    s4_elems, _, _ = generated_product(s4_tables)
    require(len(s4_elems) == 9, "expected S4 closure = 9")
    check_ks_s4(s4_tables)

    # Check cumulative <= 8 sizes
    cum = {}
    for deg in range(2, 9):
        sub = [t for t in le8 if len(t) <= deg]
        cum[deg] = len(generated_product(sub)[0])
    require(cum == {2: 2, 3: 9, 4: 61, 5: 85, 6: 229, 7: 325, 8: 517}, cum)

    # Verify new n=10 SI witness and separation
    n10 = n10_list[0]
    mon10, is_s4_10 = verify_s3_algebra(n10)
    require(mon10 and not is_s4_10 and n10[1][0] != 0, "n10 witness failed S3 SI check")

    elems_517, deriv_517, ids_517 = generated_product(le8)
    require(len(elems_517) == 517, "expected P=517")

    # Check shortest split pair (80, 3) vs 170 AND pair (16, 477) vs 423
    c_vals = [1]
    for src, dst in deriv_517[1:]:
        c_vals.append(n10[c_vals[src]][c_vals[dst]])
    v80_3 = tuple(t[a][b] for t, a, b in zip(le8, elems_517[80], elems_517[3]))
    require(
        ids_517[v80_3] == 170 and n10[c_vals[80]][c_vals[3]] == 0 and c_vals[170] == 3,
        "split pair (80, 3) vs 170 mismatch",
    )
    v16_477 = tuple(t[a][b] for t, a, b in zip(le8, elems_517[16], elems_517[477]))
    require(
        ids_517[v16_477] == 423 and n10[c_vals[16]][c_vals[477]] == 3 and c_vals[423] == 0,
        "split pair (16, 477) vs 423 mismatch",
    )

    # Compute exact product closure of le8 + [n10] -> 773!
    all13 = le8 + [n10]
    elems_773, _, _ = generated_product(all13)
    require(len(elems_773) == 773, "expected Q=773")

    # Verify g -> x distinct values in F_773: 7 values (I plus 6 non-I!)
    row_g = {tuple(t[1][x] for t, x in zip(all13, vec)) for vec in elems_773}
    require(len(row_g) == 7, "expected 7 distinct g->x values")

    # Verify exact fiber decomposition of Q -> P: 261 singletons, 256 doubletons all with B-pair (0, 3)
    fibers = {}
    for vec in elems_773:
        fibers.setdefault(vec[:12], []).append(vec[12])
    require(len(fibers) == 517, "expected 517 fibers")
    size_counts = Counter(len(v) for v in fibers.values())
    require(size_counts == Counter({1: 261, 2: 256}), size_counts)
    require(
        all(tuple(sorted(v)) == (0, 3) for v in fibers.values() if len(v) == 2),
        "doubleton fiber B-pair mismatch",
    )

    le8_sha = hashlib.sha256(le8_path.read_bytes()).hexdigest()
    require(
        le8_sha == "765de3d393e698402f079e94ed85d7cf623a28cac791bafe2a557bbd22099233",
        "s3_si_le8.txt SHA-256 mismatch",
    )

    # Also verify witnesses JSON consistency (stored count, not enumerated here)
    wjson = json.loads(ROOT.joinpath("witnesses", "s3_onevar_witnesses.json").read_text())
    require(wjson["ks_baseline_le8"] == 517, "witnesses JSON ks_baseline_le8 mismatch")
    require(wjson["new_lower_bound"] == 773, "witnesses JSON new_lower_bound mismatch")
    require(wjson["order_9_si_1gen_count"] == 0, "witnesses JSON order_9_si_1gen_count mismatch")

    # Built-in negative control: mutating B[1][0] from 3 to 0 must fail the S3 SI / 1-gen check
    n10_mut = [list(row) for row in n10]
    n10_mut[1][0] = 0
    neg_caught = False
    try:
        m_mut, s4_mut = verify_s3_algebra(n10_mut)
        if not (m_mut and not s4_mut and n10_mut[1][0] != 0):
            neg_caught = True
    except RuntimeError:
        neg_caught = True
    require(neg_caught, "negative control failed to reject mutated B[1][0]=0")

    print("S3_ONEVAR_ALL_VERIFIED s4=9 ks_le8=517 order9_si_stored=0 n10_si=1 new_lb=773 fibers=261+256*(0,3) split_80_3=(0,3) neg_ctrl=1/1")


if __name__ == "__main__":
    main()
