#!/usr/bin/env python3
"""Standalone pure-stdlib exact verifier for ALCHEMICA_FULLERENE_CHARACTER.

Verifies:
1. T1 (G1) and T2 (G2) (C44 dual triangulations, F=24, E=66, triangles=44): symmetric,
   loopless, 3-connected spherical triangulations, non-isomorphic (2 vs 0 all-deg-5 triangles).
2. Exact arbitrary-precision integer equality of charpoly(A+D) (Faddeev-LeVerrier) and
   all power traces tr((A+D)^k) for k=1..24, plus k=6 divergence for 2A+D.
3. Flipped C44 duals G and H (from T1 via {3,4}->{0,10}, then {5,6}->{1,13} vs {6,7}->{1,15}):
   valid 3-connected spherical triangulations, non-cospectral under B = 2A+D (Delta_6 = 576),
   and certified exact Fraction degree-32 Taylor sign change at t=1/8 (>0) and t=1/4 (<0) with
   rigorous remainder tail < 2.2921e-14, proving exists t* in (1/8, 1/4) with ch_{2t*,t*}(G)=ch_{2t*,t*}(H).
4. Live exhaustive pure-Python spiral audit on C20..C44 (226 isomers total; 224 in C26..C44),
   explicitly checking spherical triangulation + 3-connectivity + mirror-identified canonical
   deduplication + OEIS A007894 + zero-false-negative mod 1e9+7 cospectral audit (exact G1/G2
   match at C44 for A+D; 0 collisions for 2A+D, A+2D, 3A+D, A+3D; C42:1, C44:1 for A).
5. Full C++ scan log raw/fullerene_c20_c60_scan.log through C60 (5,770 isomers total,
   8 COLLISION [A_ONLY] pairs, 1 diagonal A+D collision, 0 non-diagonal collisions).
"""
from __future__ import annotations

import json
import math
import re
import sys
from collections import deque
from fractions import Fraction
from pathlib import Path

def check(cond: bool, msg: str = "Verification check failed") -> None:
    if not cond:
        raise RuntimeError(msg)

BUNDLE = Path(__file__).resolve().parents[1]
WITNESS_PATH = BUNDLE / "witnesses" / "fullerene_char_witnesses.json"
SCAN_LOG_PATH = BUNDLE / "raw" / "fullerene_c20_c60_scan.log"


def verify_spherical_triangulation(adj: list[list[int]], expected_F: int = 24) -> None:
    F = len(adj)
    check(F == expected_F, "Failed: F == expected_F")
    edge_count = 0
    tris = set()
    for u in range(F):
        ns = adj[u]
        check(len(ns) in (5, 6), "Failed: len(ns) in (5, 6)")
        check(len(set(ns)) == len(ns), "Failed: len(set(ns)) == len(ns)")
        check(u not in ns, "Failed: u not in ns")
        edge_count += len(ns)
        for v in ns:
            check(0 <= v < F and u in adj[v], "Failed: 0 <= v < F and u in adj[v]")
            common = [w for w in adj[u] if w in adj[v]]
            check(len(common) == 2, "Failed: len(common) == 2")
            for w in common:
                tris.add(tuple(sorted((u, v, w))))
        sub = {v: [w for w in ns if w in adj[v]] for v in ns}
        check(all(len(nb) == 2 for nb in sub.values()), "Failed: all(len(nb) == 2 for nb in sub.values())")
        seen = []
        cur, prev = ns[0], -1
        for _ in range(len(ns)):
            seen.append(cur)
            nxt = sub[cur][0] if sub[cur][0] != prev else sub[cur][1]
            prev, cur = cur, nxt
        check(cur == ns[0] and len(set(seen)) == len(ns), "Failed: cur == ns[0] and len(set(seen)) == len(ns)")
    E = edge_count // 2
    check(edge_count % 2 == 0 and E == 3 * F - 6, "Failed: edge_count % 2 == 0 and E == 3 * F - 6")
    T = len(tris)
    check(T == 2 * F - 4 and F - E + T == 2, "Failed: T == 2 * F - 4 and F - E + T == 2")


def verify_3_connected(adj: list[list[int]]) -> None:
    F = len(adj)
    check(F >= 4, "Failed: F >= 4")
    for a in range(F):
        for b in range(a + 1, F):
            start = 0 if a > 0 else (1 if b > 1 else 2)
            vis = {a, b, start}
            q = deque([start])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if v not in vis:
                        vis.add(v)
                        q.append(v)
            check(len(vis) == F, "Failed: len(vis) == F")


def count_555_triangles(adj: list[list[int]]) -> int:
    F = len(adj)
    adj_sets = [set(ns) for ns in adj]
    degs = [len(ns) for ns in adj]
    cnt = 0
    for a in range(F):
        if degs[a] != 5:
            continue
        for b in range(a + 1, F):
            if degs[b] == 5 and b in adj_sets[a]:
                for c in range(b + 1, F):
                    if degs[c] == 5 and c in adj_sets[a] and c in adj_sets[b]:
                        cnt += 1
    return cnt


def make_mat(adj: list[list[int]], q: int, p: int) -> list[list[int]]:
    n = len(adj)
    M = [[0] * n for _ in range(n)]
    for i in range(n):
        M[i][i] = p * len(adj[i])
        for j in adj[i]:
            M[i][j] += q
    return M


def mat_mul(A: list[list[int]], B: list[list[int]]) -> list[list[int]]:
    n = len(A)
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def mat_trace(A: list[list[int]]) -> int:
    return sum(A[i][i] for i in range(len(A)))


def charpoly_faddeev_leverrier(M: list[list[int]]) -> list[int]:
    """Exact integer monic characteristic polynomial det(xI - M) descending."""
    n = len(M)
    c = [1]
    B = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        MB = mat_mul(M, B) if k > 1 else M
        tr = mat_trace(MB)
        check(tr % k == 0, "Failed: tr % k == 0")
        ck = -tr // k
        c.append(ck)
        if k < n:
            B = [[MB[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    return c


def traces_up_to(M: list[list[int]], kmax: int) -> list[int]:
    n = len(M)
    P = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    out = []
    for _ in range(kmax):
        P = mat_mul(P, M)
        out.append(mat_trace(P))
    return out


def mod_charpoly(adj: list[list[int]], q: int, p: int, mod: int = 1000000007) -> tuple[int, ...]:
    F = len(adj)
    M = [[0] * F for _ in range(F)]
    for i in range(F):
        M[i][i] = (p * len(adj[i])) % mod
        for j in adj[i]:
            M[i][j] = (M[i][j] + q) % mod
    for k in range(F - 2):
        piv = next((i for i in range(k + 1, F) if M[i][k] != 0), -1)
        if piv == -1:
            continue
        if piv != k + 1:
            M[k + 1], M[piv] = M[piv], M[k + 1]
            for r in range(F):
                M[r][k + 1], M[r][piv] = M[r][piv], M[r][k + 1]
        inv = pow(M[k + 1][k], mod - 2, mod)
        for i in range(k + 2, F):
            if M[i][k] == 0:
                continue
            fac = (M[i][k] * inv) % mod
            for j in range(k, F):
                M[i][j] = (M[i][j] - fac * M[k + 1][j]) % mod
            for r in range(F):
                M[r][k + 1] = (M[r][k + 1] + fac * M[r][i]) % mod
    P = [[1]]
    for k in range(1, F + 1):
        cur = [0] * (k + 1)
        prev = P[k - 1]
        mkk = M[k - 1][k - 1]
        for d in range(k):
            cur[d + 1] = (cur[d + 1] + prev[d]) % mod
            cur[d] = (cur[d] - mkk * prev[d]) % mod
        subprod = 1
        for i in range(k - 1, 0, -1):
            subprod = (subprod * M[i][i - 1]) % mod
            if subprod == 0:
                break
            coef = (M[i - 1][k - 1] * subprod) % mod
            if coef:
                pi1 = P[i - 1]
                for d in range(i):
                    cur[d] = (cur[d] - coef * pi1[d]) % mod
        P.append(cur)
    return tuple(P[F])


def canonical_label(adj: list[list[int]]) -> str:
    F = len(adj)
    A = [[0] * F for _ in range(F)]
    for u in range(F):
        for v in adj[u]:
            A[u][v] = 1

    def refine(col: list[int]) -> tuple[list[int], list[list[int]]]:
        while True:
            max_c = max(col) + 1
            sigs = [tuple([col[i]] + sorted(col[v] for v in adj[i])) for i in range(F)]
            uniq = sorted(set(sigs))
            col = [uniq.index(s) for s in sigs]
            if len(uniq) == max_c:
                cells: list[list[int]] = [[] for _ in range(len(uniq))]
                for i, c in enumerate(col):
                    cells[c].append(i)
                return col, cells

    best = None

    def search(col: list[int]) -> None:
        nonlocal best
        col, cells = refine(col)
        target = min((c for c in range(len(cells)) if len(cells[c]) > 1), key=lambda c: len(cells[c]), default=-1)
        if target == -1:
            perm = [cells[c][0] for c in range(F)]
            s = "".join("1" if A[perm[i]][perm[j]] else "0" for i in range(F) for j in range(i + 1, F))
            if best is None or s < best:
                best = s
            return
        num_c = len(cells)
        for v in cells[target]:
            nxt_col = list(col)
            for u in cells[target]:
                if u != v:
                    nxt_col[u] = num_c
            search(nxt_col)

    search([len(adj[i]) for i in range(F)])
    check(best is not None, "Failed: best is not None")
    return best


def verify_unequal_weight_character_collision(g1_adj: list[list[int]], uw: dict) -> None:
    def edge_set(adj: list[list[int]]) -> set[tuple[int, int]]:
        return {tuple(sorted((u, v))) for u in range(len(adj)) for v in adj[u]}

    E1 = edge_set(g1_adj)
    E0 = set(E1)
    check((3, 4) in E0 and (0, 10) not in E0, "Failed: (3, 4) in E0 and (0, 10) not in E0")
    E0.remove((3, 4))
    E0.add((0, 10))
    EG_exp = set(E0)
    check((5, 6) in EG_exp and (1, 13) not in EG_exp, "Failed: (5, 6) in EG_exp and (1, 13) not in EG_exp")
    EG_exp.remove((5, 6))
    EG_exp.add((1, 13))
    EH_exp = set(E0)
    check((6, 7) in EH_exp and (1, 15) not in EH_exp, "Failed: (6, 7) in EH_exp and (1, 15) not in EH_exp")
    EH_exp.remove((6, 7))
    EH_exp.add((1, 15))

    adjG, adjH = uw["G_adj"], uw["H_adj"]
    check(edge_set(adjG) == EG_exp and edge_set(adjH) == EH_exp, "Failed: edge_set(adjG) == EG_exp and edge_set(adjH) == EH_exp")
    for adj in (adjG, adjH):
        verify_spherical_triangulation(adj, expected_F=24)
        verify_3_connected(adj)
        check(sorted(len(row) for row in adj).count(5) == 12, "Failed: sorted(len(row) for row in adj).count(5) == 12")

    BG, BH = make_mat(adjG, 2, 1), make_mat(adjH, 2, 1)
    diffs = [a - b for a, b in zip(traces_up_to(BG, 32), traces_up_to(BH, 32))]
    check(diffs == uw["delta_2A_plus_D_k1_to_32"], "Failed: diffs == uw['delta_2A_plus_D_k1_to_32']")
    check(diffs[:5] == [0, 0, 0, 0, 0] and diffs[5] == 576, "Failed: diffs[:5] == [0, 0, 0, 0, 0] and diffs[5] == 576")

    # Tail bound for 0 < t <= 1/4: max row sum of t*(2A+D) <= 18/4 = 9/2
    tail = Fraction(48 * (Fraction(9, 2) ** 33), math.factorial(33)) / (1 - Fraction(9, 68))
    check(tail < Fraction(1, 10**13), "Failed: tail < Fraction(1, 10**13)")
    s_low = sum(Fraction(diffs[k - 1], math.factorial(k)) * (Fraction(1, 8) ** k) for k in range(1, 33))
    s_high = sum(Fraction(diffs[k - 1], math.factorial(k)) * (Fraction(1, 4) ** k) for k in range(1, 33))
    check(s_low > tail and s_high < -tail, "Failed: s_low > tail and s_high < -tail")


def enum_fullerenes_up_to_c44(oeis: dict[str, int], g1_canon: str, g2_canon: str) -> None:
    """Live pure-Python spiral enumeration of C20..C44 (226 isomers total; 224 in C26..C44) checking OEIS A007894 + topology + collisions."""
    total_c20_c44 = 0
    for n in range(20, 46, 2):
        if n == 22:
            check(oeis["22"] == 0, "Failed: oeis['22'] == 0")
            continue
        F = n // 2 + 2
        by21 = {}

        def dfs(v: int, p5: int, p6: int, adj: list[list[int]], rem: list[int], C: list[int]) -> None:
            if v == F:
                if len(C) != 3 or any(r != 0 for r in rem):
                    return
                h21 = mod_charpoly(adj, 2, 1)
                bucket = by21.setdefault(h21, [])
                if not bucket:
                    bucket.append([adj, None])
                else:
                    if bucket[0][1] is None:
                        bucket[0][1] = canonical_label(bucket[0][0])
                    c = canonical_label(adj)
                    if all(item[1] != c for item in bucket):
                        bucket.append([adj, c])
                return

            degs = (5,) if v == 0 else (5, 6)
            for d in degs:
                if d == 5 and p5 == 0:
                    continue
                if d == 6 and p6 == 0:
                    continue
                nadj = [list(row) for row in adj]
                nrem = list(rem)
                nrem[v] = d
                nC = list(C)

                def add(u: int, w: int) -> bool:
                    if u == w or nrem[u] <= 0 or nrem[w] <= 0 or w in nadj[u]:
                        return False
                    nadj[u].append(w)
                    nadj[w].append(u)
                    nrem[u] -= 1
                    nrem[w] -= 1
                    return True

                if v == 0:
                    dfs(1, p5 - (d == 5), p6 - (d == 6), nadj, nrem, nC)
                elif v == 1:
                    if add(0, 1):
                        dfs(2, p5 - (d == 5), p6 - (d == 6), nadj, nrem, nC)
                elif v == 2:
                    if add(0, 2) and add(1, 2):
                        dfs(3, p5 - (d == 5), p6 - (d == 6), nadj, nrem, [0, 1, 2])
                else:
                    if len(nC) < 2 or not (add(v, nC[-1]) and add(v, nC[0])):
                        continue
                    nC.append(v)
                    ok = True
                    changed = True
                    while changed and len(nC) > 3:
                        changed = False
                        if nrem[nC[0]] == 0:
                            if not add(nC[-1], nC[1]):
                                ok = False
                                break
                            nC.pop(0)
                            changed = True
                            continue
                        if len(nC) >= 4 and nrem[nC[-2]] == 0:
                            if not add(nC[-1], nC[-3]):
                                ok = False
                                break
                            nC.pop(-2)
                            changed = True
                            continue
                    if ok and not (v < F - 1 and (len(nC) < 3 or sum(nrem[u] for u in nC) == 0)):
                        dfs(v + 1, p5 - (d == 5), p6 - (d == 6), nadj, nrem, nC)

        dfs(0, 12, F - 12, [[] for _ in range(F)], [0] * F, [])
        isomers = [item[0] for vec in by21.values() for item in vec]
        check(len(isomers) == oeis[str(n)], "Failed: len(isomers) == oeis[str(n)]")
        total_c20_c44 += len(isomers)
        for g in isomers:
            verify_spherical_triangulation(g, expected_F=F)
            verify_3_connected(g)
        check(len(by21) == len(isomers), "Failed: len(by21) == len(isomers)")  # Zero-false-negative mod 1e9+7 non-cospectrality certificate for 2A+D

        b11: dict[tuple[int, ...], list[list[list[int]]]] = {}
        for g in isomers:
            b11.setdefault(mod_charpoly(g, 1, 1), []).append(g)
        col11_buckets = [grp for grp in b11.values() if len(grp) > 1]
        if n == 44:
            check(len(col11_buckets) == 1 and len(col11_buckets[0]) == 2, "Failed: len(col11_buckets) == 1 and len(col11_buckets[0]) == 2")
            a, b = col11_buckets[0]
            check({canonical_label(a), canonical_label(b)} == {g1_canon, g2_canon}, "Failed: {canonical_label(a), canonical_label(b)} == {g1_canon, g2_canon}")
        else:
            check(len(col11_buckets) == 0, "Failed: len(col11_buckets) == 0")

        for q, p, exp_col in [(1, 2, 0), (3, 1, 0), (1, 3, 0), (1, 0, 1 if n in (42, 44) else 0)]:
            hset = {mod_charpoly(g, q, p) for g in isomers}
            check(len(isomers) - len(hset) == exp_col, "Failed: len(isomers) - len(hset) == exp_col")
    check(total_c20_c44 == 226, "Failed: total_c20_c44 == 226")


def main() -> None:
    w = json.loads(WITNESS_PATH.read_text(encoding="utf-8"))
    cx = w["c44_a_plus_d_counterexample"]
    g1, g2 = cx["G1_adj"], cx["G2_adj"]

    verify_spherical_triangulation(g1, expected_F=24)
    verify_spherical_triangulation(g2, expected_F=24)
    verify_3_connected(g1)
    verify_3_connected(g2)
    t1_555 = count_555_triangles(g1)
    t2_555 = count_555_triangles(g2)
    check(t1_555 == cx["G1_555_triangles"] == 2, "Failed: t1_555 == cx['G1_555_triangles'] == 2")
    check(t2_555 == cx["G2_555_triangles"] == 0, "Failed: t2_555 == cx['G2_555_triangles'] == 0")

    m1_11, m2_11 = make_mat(g1, 1, 1), make_mat(g2, 1, 1)
    cp1 = charpoly_faddeev_leverrier(m1_11)
    cp2 = charpoly_faddeev_leverrier(m2_11)
    check(cp1 == cp2 == cx["charpoly_A_plus_D_desc"], "Failed: cp1 == cp2 == cx['charpoly_A_plus_D_desc']")

    tr1 = traces_up_to(m1_11, 24)
    tr2 = traces_up_to(m2_11, 24)
    check(tr1 == tr2, "Failed: tr1 == tr2")
    check(str(tr1[-1]) == cx["trace_M24_A_plus_D"], "Failed: str(tr1[-1]) == cx['trace_M24_A_plus_D']")

    m1_21, m2_21 = make_mat(g1, 2, 1), make_mat(g2, 2, 1)
    t21_1 = traces_up_to(m1_21, 6)
    t21_2 = traces_up_to(m2_21, 6)
    check(t21_1[:5] == t21_2[:5], "Failed: t21_1[:5] == t21_2[:5]")
    check(t21_1[5] == cx["split_2A_plus_D_k6_traces"]["G1"], "Failed: t21_1[5] == cx['split_2A_plus_D_k6_traces']['G1']")
    check(t21_2[5] == cx["split_2A_plus_D_k6_traces"]["G2"], "Failed: t21_2[5] == cx['split_2A_plus_D_k6_traces']['G2']")

    verify_unequal_weight_character_collision(g1, w["c44_unequal_weight_character_collision"])
    enum_fullerenes_up_to_c44(w["oeis_A007894"], canonical_label(g1), canonical_label(g2))

    # Verify full C20..C60 scan log
    log_text = SCAN_LOG_PATH.read_text(encoding="utf-8")
    pat = re.compile(
        r"^C(\d+) \(F=\d+\): spirals=\d+ iso=(\d+) col21=(\d+) col11=(\d+) col12=(\d+) col31=(\d+) col13=(\d+) colA=(\d+) min_ch_gap=([0-9eE+\-.inf]+)",
        re.MULTILINE,
    )
    rows = {int(m.group(1)): m for m in pat.finditer(log_text)}
    check(len(rows) == 21, "Failed: len(rows) == 21")
    a_events = re.findall(r"^COLLISION \[A_ONLY\] C(\d+)", log_text, re.MULTILINE)
    check(len(a_events) == 8, "Failed: len(a_events) == 8")  # 8 separate pairs, 0 triplets (which would emit 3 events each)
    total_iso = 0
    total_diag_col = 0
    total_nondiag_col = 0
    for n in range(20, 62, 2):
        m = rows[n]
        iso = int(m.group(2))
        check(iso == w["oeis_A007894"][str(n)], "Failed: iso == w['oeis_A007894'][str(n)]")
        total_iso += iso
        c21, c11, c12, c31, c13 = map(int, (m.group(3), m.group(4), m.group(5), m.group(6), m.group(7)))
        total_diag_col += c11
        total_nondiag_col += c21 + c12 + c31 + c13
        if n >= 28:
            gap = float(m.group(9))
            check(gap > 1e-8, "Failed: gap > 1e-8")
    check(total_iso == 5770 and total_diag_col == 1 and total_nondiag_col == 0, "Failed: total_iso == 5770 and total_diag_col == 1 and total_nondiag_col == 0")

    print(
        "ALCHEMICA_FULLERENE_CHAR_VERIFIED "
        f"c44_eq={cp1 == cp2} "
        f"c44_555={t1_555}/{t2_555} "
        f"unequal_ch_col=True "
        f"c60_log_iso={total_iso} "
        f"c60_log_diag_col={total_diag_col} "
        f"c60_log_nondiag_col={total_nondiag_col}"
    )


if __name__ == "__main__":
    if len(sys.argv) != 1:
        print("usage: verify_fullerene_char_v1.py (no arguments)", file=sys.stderr)
        sys.exit(2)
    main()
