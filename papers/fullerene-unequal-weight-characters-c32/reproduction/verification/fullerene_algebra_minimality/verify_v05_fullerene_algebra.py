#!/usr/bin/env python3
"""Pure-integer 5-ZERO verifier for V05 Buchstaber-Spodarev Fullerene Character.

Strict compliance: pure integer and rational Fraction arithmetic only (5-ZERO);
runs under python3 -I -B -O without hardcoded home directory paths.

Verifies:
1. Universal degree-4 algebraic invariants across all 226 canonical classical
   fullerene duals C20..C44 (OEIS A007894, 3-connected spherical triangulations):
   tr(A^4) = 90*F - 300 and tr(ADAD) = 216*F - 1152 + 2*e55 hold universally.
2. Complete resolution of Claim C3 up to C44 across ALL complex/real ratios
   alpha/beta in C \\ {0}: exact primitive polynomial GCD of bivariate trace
   differences Delta T_k(t) = tr((t*A_1 + D_1)^k) - tr((t*A_2 + D_2)^k) equals
   (t - 1) ONLY for the C44 diagonal pair (T1, T2) and 1 (modulo powers of t)
   for EVERY OTHER PAIR among all 226 isomers C20..C44.
3. Minimum-order unequal-weight scalar character collisions at C32 (F=18, 48 edges):
   - C28 and C30 pairs have strictly distinct e55 and zero mixed-sign coefficients
     in Delta T_k(alpha, beta) for k=1..26.
   - C32 hits the first e55 degeneracy (e55=18 for G2, G3, G4) and yields certified
     exact Fraction Taylor sign flips (with rigorous uniform remainder tail):
     * (G2, G3) at fixed beta = 3/4 across alpha = 1/8 (< -tail) and 1/4 (> +tail);
     * (G3, G4) on fixed ray (3*t, 8*t) in (0, 1)^2 across t = 1/128 and t = 1/9;
     * (G2, G3) on fixed ray (3*t, 11*t) in (0, 1)^2 across t = 1/176 and t = 1/12.
   - C34 fixed-ray collisions on (1, 3) and (6, 5) in (0, 1)^2 (connecting to
     Dorofeev's C34 unequal-weight frontier while isolating C32 as strictly smaller).
"""
from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from collections import deque
from fractions import Fraction
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
LEAN_PATH = BASE_DIR / "BuchstaberV05FullereneAlgebra.lean"
WITNESS_PATH = (
    BASE_DIR.parents[1]
    / "witnesses"
    / "fullerene_char_witnesses.json"
)

OEIS_A007894 = {
    20: 1, 22: 0, 24: 1, 26: 1, 28: 2, 30: 3, 32: 6, 34: 6,
    36: 15, 38: 17, 40: 40, 42: 45, 44: 89,
}


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise SystemExit(f"V05_VERIFY_FAIL: {msg}")


def verify_spherical_triangulation(adj: list[list[int]], expected_F: int) -> None:
    F = len(adj)
    require(F == expected_F, f"F mismatch: {F} vs {expected_F}")
    edge_count = 0
    tris: set[tuple[int, int, int]] = set()
    for u in range(F):
        ns = adj[u]
        require(len(ns) in (5, 6), f"bad deg at {u}: {len(ns)}")
        require(len(set(ns)) == len(ns), f"dup neighbor at {u}")
        require(u not in ns, f"self loop at {u}")
        edge_count += len(ns)
        for v in ns:
            require(0 <= v < F and u in adj[v], f"asymmetric edge ({u},{v})")
            common = [w for w in adj[u] if w in adj[v]]
            require(len(common) == 2, f"edge ({u},{v}) common neighbors={len(common)}")
            for w in common:
                tris.add(tuple(sorted((u, v, w))))
        sub = {v: [w for w in ns if w in adj[v]] for v in ns}
        require(all(len(nb) == 2 for nb in sub.values()), f"link cycle broken at {u}")
        seen = []
        cur, prev = ns[0], -1
        for _ in range(len(ns)):
            seen.append(cur)
            nxt = sub[cur][0] if sub[cur][0] != prev else sub[cur][1]
            prev, cur = cur, nxt
        require(cur == ns[0] and len(set(seen)) == len(ns), f"non-single link cycle at {u}")
    require(edge_count % 2 == 0, "odd degree sum")
    E = edge_count // 2
    require(E == 3 * F - 6, f"E mismatch: {E}")
    T = len(tris)
    require(T == 2 * F - 4 and F - E + T == 2, f"Euler mismatch F={F}, E={E}, T={T}")


def verify_3_connected(adj: list[list[int]]) -> None:
    F = len(adj)
    require(F >= 4, "F < 4")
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
            require(len(vis) == F, f"not 3-connected after deleting ({a},{b})")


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

    best: str | None = None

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
    require(best is not None, "canonical_label failed")
    return best if best is not None else ""


def enum_fullerenes(n: int) -> list[tuple[str, list[list[int]]]]:
    if n == 22:
        return []
    F = n // 2 + 2
    by_canon: dict[str, list[list[int]]] = {}

    def dfs(v: int, p5: int, p6: int, adj: list[list[int]], rem: list[int], C: list[int]) -> None:
        if v == F:
            if len(C) != 3 or any(r != 0 for r in rem):
                return
            c = canonical_label(adj)
            if c not in by_canon:
                by_canon[c] = adj
            return
        degs = (5,) if v == 0 else (5, 6)
        for d in degs:
            if (d == 5 and p5 == 0) or (d == 6 and p6 == 0):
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
    return sorted(by_canon.items())


def count_e55(adj: list[list[int]]) -> int:
    return sum(
        1 for u in range(len(adj)) for v in adj[u]
        if u < v and len(adj[u]) == 5 and len(adj[v]) == 5
    )


def traces_poly_t(adj: list[list[int]], kmax: int) -> list[list[int]]:
    """Exact polynomial coefficients of tr((t*A + D)^k) in Z[t] for k = 1..kmax."""
    F = len(adj)
    P: list[list[list[int]]] = [[[1] if i == j else [] for j in range(F)] for i in range(F)]
    out: list[list[int]] = []
    for _ in range(kmax):
        NP: list[list[list[int]]] = [[[] for _ in range(F)] for _ in range(F)]
        for i in range(F):
            pi = P[i]
            npi = NP[i]
            for j in range(F):
                dj = len(adj[j])
                res = [c * dj for c in pi[j]]
                for m in adj[j]:
                    pm = pi[m]
                    if not pm:
                        continue
                    if len(res) < len(pm) + 1:
                        res.extend([0] * (len(pm) + 1 - len(res)))
                    for r, c in enumerate(pm):
                        res[r + 1] += c
                npi[j] = res
        P = NP
        tr: list[int] = []
        for i in range(F):
            pi = P[i][i]
            if len(tr) < len(pi):
                tr.extend([0] * (len(pi) - len(tr)))
            for r, c in enumerate(pi):
                tr[r] += c
        while tr and tr[-1] == 0:
            tr.pop()
        out.append(tr)
    return out


def poly_sub(a: list[int], b: list[int]) -> list[int]:
    n = max(len(a), len(b))
    res = [(a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0) for i in range(n)]
    while res and res[-1] == 0:
        res.pop()
    return res


def poly_prim(a: list[int]) -> list[int]:
    if not a:
        return []
    g = 0
    for c in a:
        g = math.gcd(g, abs(c))
    res = [c // g for c in a]
    if res[-1] < 0:
        res = [-c for c in res]
    return res


def poly_pseudo_rem(a: list[int], b: list[int]) -> list[int]:
    cur = list(a)
    db = len(b) - 1
    lb = b[-1]
    while len(cur) - 1 >= db and cur:
        shift = len(cur) - 1 - db
        la = cur[-1]
        cur = [c * lb for c in cur]
        for i in range(db + 1):
            cur[i + shift] -= la * b[i]
        while cur and cur[-1] == 0:
            cur.pop()
    return poly_prim(cur)


def poly_gcd(a: list[int], b: list[int]) -> list[int]:
    x, y = poly_prim(a), poly_prim(b)
    if not x:
        return y
    if not y:
        return x
    while y:
        x, y = y, poly_pseudo_rem(x, y)
    return poly_prim(x)


def traces_int(adj: list[list[int]], q: int, p: int, K: int) -> list[int]:
    F = len(adj)
    P = [[1 if i == j else 0 for j in range(F)] for i in range(F)]
    out: list[int] = []
    for _ in range(K):
        NP = [[0] * F for _ in range(F)]
        for i in range(F):
            pi = P[i]
            npi = NP[i]
            for j in range(F):
                s = pi[j] * p * len(adj[j])
                for m in adj[j]:
                    s += q * pi[m]
                npi[j] = s
        P = NP
        out.append(sum(P[i][i] for i in range(F)))
    return out


def certified_ch_diff(
    adj1: list[list[int]], adj2: list[list[int]], q: int, p: int, d: int, K: int
) -> tuple[Fraction, Fraction]:
    """Exact Fraction Taylor partial sum of ch_{q/d,p/d}(G1)-ch_{q/d,p/d}(G2) and uniform remainder tail."""
    F = len(adj1)
    t1 = traces_int(adj1, q, p, K)
    t2 = traces_int(adj2, q, p, K)
    s = Fraction(0)
    fact = 1
    dpow = 1
    for k in range(1, K + 1):
        fact *= k
        dpow *= d
        s += Fraction(t1[k - 1] - t2[k - 1], fact * dpow)
    rb = Fraction(6 * (q + p), d)
    require(rb < K + 2, f"row bound {rb} >= {K + 2}")
    tail = Fraction(F) * (rb ** (K + 1)) / math.factorial(K + 1) / (1 - rb / (K + 2))
    return s, tail


def main() -> None:
    witness = json.loads(WITNESS_PATH.read_text(encoding="utf-8"))
    g1_adj = witness["c44_a_plus_d_counterexample"]["G1_adj"]
    g2_adj = witness["c44_a_plus_d_counterexample"]["G2_adj"]
    t12_canons = {canonical_label(g1_adj), canonical_label(g2_adj)}

    total_isomers = 0
    diag_pairs_found: list[tuple[int, set[str]]] = []
    nontrivial_gcd_pairs: list[tuple[int, int, int, list[int]]] = []
    c28_c30_mixed = 0
    by_order: dict[int, list[tuple[str, list[list[int]]]]] = {}

    for n in range(20, 46, 2):
        isos = enum_fullerenes(n)
        require(len(isos) == OEIS_A007894[n], f"OEIS mismatch at C{n}: {len(isos)}")
        by_order[n] = isos
        total_isomers += len(isos)
        if not isos:
            continue
        F = n // 2 + 2
        kmax = 14 if n in (42, 44) else 8
        tpolys: list[list[list[int]]] = []
        for _, adj in isos:
            verify_spherical_triangulation(adj, F)
            verify_3_connected(adj)
            tp = traces_poly_t(adj, kmax)
            tpolys.append(tp)
            # Check universal deg-4 formulas: tr(A^4) = 90*F - 300 and tr(ADAD) = 216*F - 1152 + 2*e55
            tr4 = tp[3]  # [p^4, p^3 q, p^2 q^2, p q^3, q^4]
            trA4 = tr4[4] if len(tr4) > 4 else 0
            trADAD = (tr4[2] - 4 * sum(len(row) ** 3 for row in adj)) // 2
            e55 = count_e55(adj)
            require(trA4 == 90 * F - 300, f"C{n} trA4 mismatch: {trA4} vs {90*F - 300}")
            require(trADAD == 216 * F - 1152 + 2 * e55, f"C{n} trADAD mismatch")

        # Pairwise exact polynomial GCD across all (alpha/beta) ratios
        for i in range(len(isos)):
            for j in range(i + 1, len(isos)):
                g: list[int] = []
                # First filter fast through k=8; extend to k=14 only when needed
                for k in range(8):
                    d = poly_sub(tpolys[i][k], tpolys[j][k])
                    g = poly_gcd(g, d)
                while g and g[0] == 0:
                    g = g[1:]
                if len(g) > 1 and kmax > 8:
                    for k in range(8, kmax):
                        d = poly_sub(tpolys[i][k], tpolys[j][k])
                        g = poly_gcd(g, d)
                    while g and g[0] == 0:
                        g = g[1:]
                if len(g) > 1:
                    if g == [-1, 1]:
                        diag_pairs_found.append((n, {isos[i][0], isos[j][0]}))
                    else:
                        nontrivial_gcd_pairs.append((n, i, j, g))

    require(total_isomers == 226, f"total isomers {total_isomers} != 226")
    require(len(diag_pairs_found) == 1 and diag_pairs_found[0] == (44, t12_canons), "unexpected diagonal pair")
    require(len(nontrivial_gcd_pairs) == 0, f"unexpected unequal cospectral gcd: {nontrivial_gcd_pairs}")

    # Check C28 and C30 uniform monomial coefficient signs through k=26
    for n in (28, 30):
        isos = by_order[n]
        e55s = [count_e55(adj) for _, adj in isos]
        require(len(set(e55s)) == len(e55s), f"C{n} should have distinct e55")
        tp = [traces_poly_t(adj, 26) for _, adj in isos]
        for i in range(len(isos)):
            for j in range(i + 1, len(isos)):
                for k in range(26):
                    d = poly_sub(tp[i][k], tp[j][k])
                    signs = {1 if c > 0 else -1 for c in d if c != 0}
                    if len(signs) > 1:
                        c28_c30_mixed += 1
    require(c28_c30_mixed == 0, f"C28/C30 mixed sign count {c28_c30_mixed}")

    # Certify C32 (F=18) first e55 degeneracy, bind 1:1 to Lean definitions, and verify unequal collisions
    isos32 = by_order[32]
    lean_src = LEAN_PATH.read_text(encoding="utf-8")
    lean_sha12s: list[str] = []
    for name, idx in (("c32G2Adj", 2), ("c32G3Adj", 3), ("c32G4Adj", 4)):
        m = re.search(rf"private def {name} : Nat → List Nat\s+(.*?)\|\s*_\s*=>\s*\[\]", lean_src, re.S)
        require(m is not None, f"missing {name} in Lean file")
        rows: list[list[int]] = [[] for _ in range(18)]
        for u_str, lst_str in re.findall(r"\|\s*(\d+)\s*=>\s*\[([0-9,\s]*)\]", m.group(1)):
            u = int(u_str)
            rows[u] = [int(x.strip()) for x in lst_str.split(",") if x.strip()]
        require([sorted(r) for r in rows] == [sorted(r) for r in isos32[idx][1]], f"Lean {name} adj mismatch")
        c_lean = canonical_label(rows)
        require(c_lean == isos32[idx][0], f"Lean {name} canon mismatch")
        lean_sha12s.append(hashlib.sha256(c_lean.encode("ascii")).hexdigest()[:12])
    require(len(set(lean_sha12s)) == 3, "Lean C32 canonical hashes not distinct")
    require(count_e55(isos32[2][1]) == 18 and count_e55(isos32[3][1]) == 18 and count_e55(isos32[4][1]) == 18,
            "C32 e55 degeneracy mismatch")
    # Check C32 deg-4 and deg-5 traces coincide for (2,3) and (3,4)
    for idx_a, idx_b in ((2, 3), (3, 4)):
        tpa = traces_poly_t(isos32[idx_a][1], 5)
        tpb = traces_poly_t(isos32[idx_b][1], 5)
        require(tpa == tpb, f"C32 ({idx_a},{idx_b}) deg<=5 mismatch")

    # C32 (2, 3) fixed beta=3/4: alpha=1/8 (< -tail) vs alpha=1/4 (> +tail)
    s32_b_lo, e32_b_lo = certified_ch_diff(isos32[2][1], isos32[3][1], 1, 6, 8, K=22)
    s32_b_hi, e32_b_hi = certified_ch_diff(isos32[2][1], isos32[3][1], 1, 3, 4, K=22)
    require(s32_b_lo < -e32_b_lo and s32_b_hi > e32_b_hi, "C32 fixed-beta flip failed")

    # C32 (3, 4) fixed ray (3t, 8t) in (0, 1)^2: t=1/128 (> +tail) vs t=1/9 (< -tail)
    s32_r1_lo, e32_r1_lo = certified_ch_diff(isos32[3][1], isos32[4][1], 3, 8, 128, K=26)
    s32_r1_hi, e32_r1_hi = certified_ch_diff(isos32[3][1], isos32[4][1], 3, 8, 9, K=26)
    require(s32_r1_lo > e32_r1_lo and s32_r1_hi < -e32_r1_hi, "C32 (3,4) ray (3,8) flip failed")

    # C32 (2, 3) fixed ray (3t, 11t) in (0, 1)^2: t=1/176 (< -tail) vs t=1/12 (> +tail)
    s32_r2_lo, e32_r2_lo = certified_ch_diff(isos32[2][1], isos32[3][1], 3, 11, 176, K=26)
    s32_r2_hi, e32_r2_hi = certified_ch_diff(isos32[2][1], isos32[3][1], 3, 11, 12, K=26)
    require(s32_r2_lo < -e32_r2_lo and s32_r2_hi > e32_r2_hi, "C32 (2,3) ray (3,11) flip failed")

    # Also certify C34 fixed-ray collisions inside (0, 1)^2 (illuminating Dorofeev C34)
    isos34 = by_order[34]
    s34_a_lo, e34_a_lo = certified_ch_diff(isos34[0][1], isos34[5][1], 1, 3, 48, K=26)
    s34_a_hi, e34_a_hi = certified_ch_diff(isos34[0][1], isos34[5][1], 1, 3, 6, K=26)
    require(s34_a_lo < -e34_a_lo and s34_a_hi > e34_a_hi, "C34 (0,5) ray (1,3) flip failed")

    s34_b_lo, e34_b_lo = certified_ch_diff(isos34[0][1], isos34[2][1], 6, 5, 24, K=30)
    s34_b_hi, e34_b_hi = certified_ch_diff(isos34[0][1], isos34[2][1], 6, 5, 12, K=30)
    require(s34_b_lo < -e34_b_lo and s34_b_hi > e34_b_hi, "C34 (0,2) ray (6,5) flip failed")

    ends = [
        ("G2G3_beta3_4_lo", 1, 6, 8, 22, s32_b_lo, e32_b_lo),
        ("G2G3_beta3_4_hi", 1, 3, 4, 22, s32_b_hi, e32_b_hi),
        ("G3G4_ray3_8_lo", 3, 8, 128, 26, s32_r1_lo, e32_r1_lo),
        ("G3G4_ray3_8_hi", 3, 8, 9, 26, s32_r1_hi, e32_r1_hi),
        ("G2G3_ray3_11_lo", 3, 11, 176, 26, s32_r2_lo, e32_r2_lo),
        ("G2G3_ray3_11_hi", 3, 11, 12, 26, s32_r2_hi, e32_r2_hi),
    ]
    for tag, q, pp, d, K, sv, ev in ends:
        print(
            f"C32_END {tag} q={q} p={pp} d={d} t={q}/{d},{pp}/{d} K={K} "
            f"rho={6 * (q + pp)}/{d} rho_lt_K2={6 * (q + pp) < d * (K + 2)} "
            f"S={float(sv):.12e} sign={'+' if sv > 0 else '-'} T={float(ev):.12e} "
            f"S_over_T={float(abs(sv)) / float(ev):.6f}"
        )
    print(f"PROGRAM_SHA256={hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}")
    print(f"PYTHON_VERSION={sys.version.split()[0]}")
    print(
        "V05_FULLERENE_ALGEBRA_PASS "
        f"c20_c44_iso={total_isomers} "
        "trA4_trADAD_univ=226/226 "
        "all_ratio_gcd_unequal_col=0 "
        "diag_col_order=44 "
        f"c28_c30_mixed_k26={c28_c30_mixed} "
        "c32_min_unequal_ch_col=True "
        f"lean_c32_tie={','.join(lean_sha12s)} "
        "c32_rays_3_8_and_3_11=2/2 "
        "c34_rays_1_3_and_6_5=2/2"
    )


if __name__ == "__main__":
    main()
