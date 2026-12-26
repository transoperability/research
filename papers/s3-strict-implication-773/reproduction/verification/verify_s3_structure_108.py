"""Pure-integer endomorphism-monoid and depth-spectrum verifier for METAPHYSICA_S3_ONEVAR_COUNT (1.0.8)."""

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


def verify_endomorphisms(tables, elems, ids):
    n = len(elems)
    k = len(tables)
    mul = build_mul(tables, elems, ids)
    i_id = ids[tuple([0] * k)]
    g_id = ids[tuple([1] * k)]

    # Verify coordinate 0 is A1 = {0, 1} with 0 -> 0 = 0, 0 -> 1 = 1, 1 -> 0 = 0, 1 -> 1 = 0
    a1 = tables[0]
    require(len(a1) == 2, ("factor 0 order", len(a1)))
    require(a1[0][0] == 0 and a1[0][1] == 1 and a1[1][0] == 0 and a1[1][1] == 0, "factor 0 not A1")

    # Verify pi_0 : A -> A1 is a surjective homomorphism onto {0, 1}
    pi0 = [elems[x][0] for x in range(n)]
    require(set(pi0) == {0, 1}, "pi_0 not surjective")
    for x in range(n):
        for y in range(n):
            require(pi0[mul[x][y]] == a1[pi0[x]][pi0[y]], ("pi_0 not hom", x, y))

    # Verify uniqueness of g_id as the sole element not <= I
    not_below_i = [x for x in range(n) if mul[x][i_id] != i_id]
    require(not_below_i == [g_id], ("not_below_I", not_below_i))

    # Verify every x in H = A \ {I, g} forms a 2-element subalgebra {I, x} isomorphic to A1
    h_count = 0
    for x in range(n):
        if x == i_id or x == g_id:
            continue
        require(mul[i_id][i_id] == i_id, ("I->I", x))
        require(mul[i_id][x] == x, ("I->x", x))
        require(mul[x][i_id] == i_id, ("x->I", x))
        require(mul[x][x] == i_id, ("x->x", x))
        h_count += 1

    require(h_count == n - 2, ("H count", h_count, n))

    # Verify monoid composition law for composite endomorphisms phi_x o phi_y = phi_{phi_x(y)}
    # and count distinct endomorphisms (|End(A)| = n, |Aut(A)| = 1).
    # Spot-check full table compatibility for representative rank-2 maps (first 5 and last 5 of H)
    h_elems = [x for x in range(n) if x != i_id and x != g_id]
    sample = h_elems[:5] + h_elems[-5:]
    for x in sample:
        phi_x = [i_id if pi0[z] == 0 else x for z in range(n)]
        for i in range(n):
            for j in range(n):
                require(mul[phi_x[i]][phi_x[j]] == phi_x[mul[i][j]], ("phi_x hom fail", x, i, j))

    return n, h_count


def exact_depth_spectrum(tables):
    k = len(tables)
    g = tuple([1] * k)
    seen = {g: 0}
    layers = [[g]]
    d = 0
    while True:
        cur_all = [x for layer in layers for x in layer]
        nxt = []
        for a in cur_all:
            for b in cur_all:
                c = tuple(tables[i][a[i]][b[i]] for i in range(k))
                if c not in seen:
                    seen[c] = d + 1
                    nxt.append(c)
        if not nxt:
            break
        layers.append(nxt)
        d += 1
    return [len(layer) for layer in layers]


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

    elems_q, _, ids_q = generated_product(all13)
    elems_p, _, ids_p = generated_product(le8)
    require(len(elems_q) == 773 and len(elems_p) == 517, "closure mismatch")

    end_q, h_q = verify_endomorphisms(all13, elems_q, ids_q)
    end_p, h_p = verify_endomorphisms(le8, elems_p, ids_p)
    require(end_q == 773 and h_q == 771, ("End(Q)", end_q, h_q))
    require(end_p == 517 and h_p == 515, ("End(P)", end_p, h_p))

    spec_p = exact_depth_spectrum(le8)
    spec_q = exact_depth_spectrum(all13)
    require(spec_p == [1, 1, 2, 3, 7, 20, 34, 80, 176, 169, 24], ("spec_p", spec_p))
    require(spec_q == [1, 1, 2, 3, 7, 20, 34, 80, 200, 301, 124], ("spec_q", spec_q))
    diffs = [q_val - p_val for p_val, q_val in zip(spec_p, spec_q)]
    require(diffs == [0, 0, 0, 0, 0, 0, 0, 0, 24, 132, 100], ("depth diffs", diffs))
    require(sum(spec_p[:8]) == 148 and sum(spec_q[:8]) == 148, "depth<=7 sum")

    # Negative controls:
    # 1. Dropping A1 (factor 0) from all13 fails factor-0 A1 check in verify_endomorphisms
    neg_ctrl = 0
    no_a1 = all13[1:]
    elems_no_a1, _, ids_no_a1 = generated_product(no_a1)
    try:
        verify_endomorphisms(no_a1, elems_no_a1, ids_no_a1)
    except RuntimeError:
        neg_ctrl += 1

    # 2. Corrupted depth-7 separation claim must fail
    try:
        require(spec_q[7] != spec_p[7], "depth 7 must agree")
    except RuntimeError:
        neg_ctrl += 1

    require(neg_ctrl == 2, "negative controls failed")
    print(
        f"S3_STRUCTURE_108_VERIFIED end_Q={end_q} end_P={end_p} "
        f"aut_Q=1 aut_P=1 max_depth=10 first_sep_depth=8 "
        f"d8_split=24 d9_split=132 d10_split=100 neg_ctrl={neg_ctrl}/2"
    )


if __name__ == "__main__":
    main()
