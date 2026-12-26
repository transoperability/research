"""Exact integer verification of the C44 line-graph cospectrality and non-isomorphism extension."""

import json
import sys
import os


def check(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def mat_mul(A, B):
    rows = len(A)
    inner = len(A[0])
    cols = len(B[0])
    out = [[0] * cols for _ in range(rows)]
    for i in range(rows):
        ai = A[i]
        oi = out[i]
        for k in range(inner):
            aik = ai[k]
            if aik:
                bk = B[k]
                for j in range(cols):
                    oi[j] += aik * bk[j]
    return out


def transpose(A):
    rows = len(A)
    cols = len(A[0])
    return [[A[r][c] for r in range(rows)] for c in range(cols)]


def trace(A):
    return sum(A[i][i] for i in range(len(A)))


def charpoly_faddeev(M):
    """Exact integer coefficients [c_0, c_1, ..., c_n] of det(xI - M) = sum c_k x^k."""
    n = len(M)
    c = [0] * (n + 1)
    c[n] = 1
    P = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        if k == 1:
            MP = [row[:] for row in M]
        else:
            MP = mat_mul(M, P)
        ck = -trace(MP) // k
        check(trace(MP) + k * ck == 0, f"Non-integer Faddeev step at k={k}")
        c[n - k] = ck
        if k < n:
            P = [[MP[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return c


def poly_mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                out[i + j] += a * b
    return out


def poly_shift_plus2(p):
    """Given p(x) = sum c_k x^k, return p(x + 2)."""
    res = [0]
    lin = [2, 1]
    pow_lin = [1]
    for ck in p:
        if ck:
            for i, v in enumerate(pow_lin):
                while len(res) <= i:
                    res.append(0)
                res[i] += ck * v
        pow_lin = poly_mul(pow_lin, lin)
    return res


def build_incidence_and_matrices(adj):
    n = len(adj)
    edges = []
    for u in range(n):
        for v in adj[u]:
            check(0 <= v < n and v != u, "Invalid neighbour")
            if u < v:
                edges.append((u, v))
    m = len(edges)
    A = [[0] * n for _ in range(n)]
    D = [[0] * n for _ in range(n)]
    B = [[0] * m for _ in range(n)]
    for u in range(n):
        D[u][u] = len(adj[u])
        for v in adj[u]:
            A[u][v] = 1
    for e_idx, (u, v) in enumerate(edges):
        B[u][e_idx] = 1
        B[v][e_idx] = 1
    AL = [[0] * m for _ in range(m)]
    for i in range(m):
        u1, v1 = edges[i]
        for j in range(i + 1, m):
            u2, v2 = edges[j]
            if u1 == u2 or u1 == v2 or v1 == u2 or v1 == v2:
                AL[i][j] = 1
                AL[j][i] = 1
    return A, D, B, AL, edges


def count_deg8_triangles(AL):
    m = len(AL)
    degs = [sum(AL[i]) for i in range(m)]
    deg8 = [i for i in range(m) if degs[i] == 8]
    tris = 0
    for ia, a in enumerate(deg8):
        for ib in range(ia + 1, len(deg8)):
            b = deg8[ib]
            if not AL[a][b]:
                continue
            for ic in range(ib + 1, len(deg8)):
                c = deg8[ic]
                if AL[a][c] and AL[b][c]:
                    tris += 1
    return degs, deg8, tris


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = os.path.join(os.path.dirname(here), "witnesses", "fullerene_char_witnesses.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    c44 = data["c44_a_plus_d_counterexample"]
    polys_Q = []
    polys_L = []
    deg_hist_L = []
    deg8_tris_L = []

    for key in ("G1_adj", "G2_adj"):
        adj = c44[key]
        check(len(adj) == 24, f"{key}: expected 24 vertices")
        degs_X = sorted(len(row) for row in adj)
        check(degs_X == [5] * 12 + [6] * 12, f"{key}: expected 12x5 + 12x6 degrees")

        A, D, B, AL, edges = build_incidence_and_matrices(adj)
        check(len(edges) == 66, f"{key}: expected 66 edges")

        BBt = mat_mul(B, transpose(B))
        Q = [[A[i][j] + D[i][j] for j in range(24)] for i in range(24)]
        check(BBt == Q, f"{key}: B B^T != A + D")

        BtB = mat_mul(transpose(B), B)
        twoI_AL = [[AL[i][j] + (2 if i == j else 0) for j in range(66)] for i in range(66)]
        check(BtB == twoI_AL, f"{key}: B^T B != 2I + A(L)")

        pQ = charpoly_faddeev(Q)
        pL = charpoly_faddeev(AL)

        # Sylvester identity: pL(x) = (x + 2)^42 * pQ(x + 2)
        pQ_shifted = poly_shift_plus2(pQ)
        pow42 = [1]
        for _ in range(42):
            pow42 = poly_mul(pow42, [2, 1])
        expected_pL = poly_mul(pow42, pQ_shifted)
        check(pL == expected_pL, f"{key}: Sylvester identity failed")

        polys_Q.append(pQ)
        polys_L.append(pL)

        degs_L, deg8_verts, tris = count_deg8_triangles(AL)
        hist = tuple(sorted((d, degs_L.count(d)) for d in set(degs_L)))
        check(hist == ((8, 9), (9, 42), (10, 15)), f"{key}: unexpected L degree hist {hist}")
        deg_hist_L.append(hist)
        deg8_tris_L.append(tris)

    check(polys_Q[0] == polys_Q[1], "T1 and T2 Q=A+D charpolys differ")
    check(polys_L[0] == polys_L[1], "L(T1) and L(T2) charpolys differ")
    check(deg_hist_L[0] == deg_hist_L[1], "Degree sequences of L(T1), L(T2) should match")
    check(deg8_tris_L == [2, 0], f"Expected deg8 triangles [2, 0], got {deg8_tris_L}")

    # Negative control: G and H (the 2:1 crossing pair) have distinct A+D and L(X) spectra
    gh = data["c44_unequal_weight_character_collision"]
    gh_Q_polys = []
    for key in ("G_adj", "H_adj"):
        A, D, B, AL, _ = build_incidence_and_matrices(gh[key])
        Q = [[A[i][j] + D[i][j] for j in range(24)] for i in range(24)]
        gh_Q_polys.append(charpoly_faddeev(Q))
    check(gh_Q_polys[0] != gh_Q_polys[1], "Negative control: G and H should not be Q-cospectral")

    print(
        "LINE_GRAPH_EXTENSION_VERIFIED",
        "n=24",
        "m=66",
        "sylvester_deg=66",
        "L_cospectral=True",
        f"L_deg8_tris={deg8_tris_L[0]}/{deg8_tris_L[1]}",
        "distinct_control_pair=True",
    )


if __name__ == "__main__":
    if len(sys.argv) != 1:
        print("usage: verify_line_graph_extension.py (no arguments)", file=sys.stderr)
        sys.exit(2)
    main()
