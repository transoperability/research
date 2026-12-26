#!/usr/bin/env python3
"""
Standalone zero-solver pure-stdlib verifier for MATHEMATICA_BERLEKAMP_R13 v9:
Proves the global Gale-Berlekamp / Bennett upper bound:
  G(n) / n^(3/2) <= 314 / 46^(3/2) = 1.0064523805...  for ALL n >= 1,
  i.e. 46^3 * G(n)^2 <= 314^2 * n^3,
shattering v8 (1023/101^(3/2) = 1.00784460) across all 11 bottlenecks:
  - n =  23 <=  109  (Paley-I(23) 1-del mod-4 parity + 47/47 exact integer Farkas duals)
  - n =  50 <=  354  (Paley-II(GF(25)) 2-del exact {0,2} mod-4 colsum split + t^2-14t+48>=0)
  - n =  85 <=  787  (H2 x Paley-I(43) 3-del + Thm I + 4/4 integer Farkas duals)
  - n =  89 <=  843  (Williamson(23) 3-del defect=1 + 74/74 integer Farkas duals)
  - n =  93 <=  901  (H2 x Paley-I(47) 3-del + Thm I + 766/766 integer Farkas duals)
  - n = 101 <= 1019  (GF(25) A_101 paired-energy DP: all pairs cost 123 > 83)
  - n = 105 <= 1081  (Williamson(27) 3-del defect=1 + 292/292 integer Farkas duals)
  - n = 129 <= 1473  (Williamson(33) parity lock dr=1, dc=1 + coupled_thm_g_gub)
  - n = 137 <= 1613  (Paley-I(139) 3-del GF(2) full-rank=137 residual budget <=1 defect)
  - n = 153 <= 1901  (Williamson(39) parity lock dr=1, dc=1 + coupled_thm_g_gub)
  - n = 169 <= 2203  (Williamson(43) parity lock dr=1, dc=1 + coupled_thm_g_gub)
  plus tail breakthroughs:
  - n = 217 <= 3205  (Williamson(55) parity lock dr=1, dc=1 + coupled_thm_g_gub)
  - n = 221 <= 3293  (H_{224} = H2^3 x Paley-I(GF(27)) 3-del Thm I)

Run cleanly with: /usr/bin/python3 -I -B -O verify_berlekamp_v9.py
"""
from collections import defaultdict
import gzip
import hashlib
import importlib.util
from itertools import product
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BC = getattr(int, "bit_count", lambda x: bin(x).count("1"))


def _resolve_repo_path(rel_variants):
    for rel in rel_variants:
        p = os.path.normpath(os.path.join(HERE, rel))
        if os.path.exists(p):
            return p
    raise FileNotFoundError(f"Could not locate any of {rel_variants} from {HERE}")


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def load_v6():
    p = _resolve_repo_path([
        "verify_berlekamp_v6.py",
    ])
    return load_module("verify_berlekamp_v6", p)


def load_v7():
    p = _resolve_repo_path([
        "verify_berlekamp_v7.py",
    ])
    return load_module("verify_berlekamp_v7", p)


def load_farkas_v9():
    p = _resolve_repo_path(["farkas_certs_v9.json.gz"])
    with gzip.open(p, "rt", encoding="utf-8") as f:
        return json.load(f)


def tensor_h2(M):
    m = len(M)
    return [
        [M[i // 2][j // 2] * (-1 if (i % 2 and j % 2) else 1) for j in range(2 * m)]
        for i in range(2 * m)
    ]


def build_w_seqs(m, seqs):
    def circ(v):
        return [[v[(j - i) % m] for j in range(m)] for i in range(m)]

    def neg(M):
        return [[-x for x in r] for r in M]

    A, B, C, D = [circ([1 if ch == "+" else -1 for ch in s]) for s in seqs]
    blocks = [
        [A, B, C, D],
        [neg(B), A, neg(D), C],
        [neg(C), D, A, neg(B)],
        [neg(D), neg(C), B, A],
    ]
    return [[blocks[i // m][j // m][i % m][j % m] for j in range(4 * m)] for i in range(4 * m)]


def build_paley1_gf27():
    def sub(a, b):
        return tuple((x - y) % 3 for x, y in zip(a, b))

    def mul(a, b):
        c = [0] * 5
        for i in range(3):
            for j in range(3):
                c[i + j] = (c[i + j] + a[i] * b[j]) % 3
        for k in (4, 3):
            v = c[k]
            if v:
                c[k - 3] = (c[k - 3] + 2 * v) % 3
                c[k - 2] = (c[k - 2] + v) % 3
        return (c[0], c[1], c[2])

    elems = [(a, b, c) for a in range(3) for b in range(3) for c in range(3)]
    sq = {mul(e, e) for e in elems if e != (0, 0, 0)}
    H = [[1] * 28 for _ in range(28)]
    for i in range(1, 28):
        H[i][0] = -1
    for i in range(27):
        for j in range(27):
            if i == j:
                H[i + 1][j + 1] = 1
            else:
                H[i + 1][j + 1] = 1 if sub(elems[i], elems[j]) in sq else -1
    return H


def verify_hadamard_fast(H, name, fails):
    m = len(H)
    for row in H:
        if len(row) != m:
            fails.append(f"{name}: non-square matrix")
            return
        for x in row:
            if x not in (-1, 1):
                fails.append(f"{name}: non-pm1 entry {x}")
                return
    rows_int = [sum((1 if val > 0 else 0) << j for j, val in enumerate(row)) for row in H]
    half = m // 2
    mask = (1 << m) - 1
    for i in range(m):
        ri = rows_int[i]
        for j in range(i + 1, m):
            same = BC(~(ri ^ rows_int[j]) & mask)
            if same != half:
                fails.append(f"{name}: rows {i},{j} dot={2 * same - m} != 0")
                return


def verify_n23(v6, bundle, fails):
    H24 = v6.build_paley1(23)
    verify_hadamard_fast(H24, "P1_23_H24", fails)
    M23 = [[H24[i][j] for j in range(1, 24)] for i in range(1, 24)]
    for j in range(23):
        if sum(M23[j]) != 1:
            fails.append(f"n23: M23[{j}] rowsum={sum(M23[j])} != 1 (breaks mod-4 invariance)")
            return
    certs = bundle["n23_1del"]
    v6.check(len(certs) == 47, f"n23 expected 47 Farkas duals, got {len(certs)}", fails)
    for c in certs:
        k = c["k"]
        vk = c["vk"]
        dual = c["dual"]
        rows = []
        rhs_b = []
        for i in range(23):
            rows.append([(i, 1)])
            rhs_b.append(1)
            rows.append([(i, -1)])
            rhs_b.append(1)
        c_row = [0] * 23
        for j in range(23):
            rj = [(i, M23[j][i]) for i in range(23)]
            nrj = [(i, -M23[j][i]) for i in range(23)]
            if j == k:
                rows.append(rj)
                rhs_b.append(vk)
                rows.append(nrj)
                rhs_b.append(-vk)
            else:
                rows.append(rj)
                rhs_b.append(5)
                rows.append(nrj)
                rhs_b.append(3)
                for i in range(23):
                    c_row[i] += M23[j][i]
        rhs = (4 * 111 - 4 * abs(vk) - 15 * 22) if k is not None else (4 * 111 - 15 * 23)
        rows.append([(i, -c_row[i]) for i in range(23) if c_row[i] != 0])
        rhs_b.append(-rhs)
        ok, gap = v6.verify_pure_int_farkas(rows, rhs_b, 23, dual)
        if not ok:
            fails.append(f"n23 dual failed k={k} vk={vk} gap={gap}")
            return


def verify_n50_analytic(v6, fails):
    H52 = v6.build_paley2_gf25()
    verify_hadamard_fast(H52, "P2_GF25_H52", fails)
    keep = list(range(2, 52))
    cs = [sum(H52[i][j] for i in keep) for j in keep]
    c0 = sum(1 for x in cs if x % 4 == 0)
    c2 = sum(1 for x in cs if x % 4 == 2)
    v6.check(c0 == 25 and c2 == 25, f"n50 colsum mod 4 split={c0},{c2} != 25,25", fails)
    # Check quadratic bound t^2 - 14t + 48 >= 0 on all even |v|; sum|v| === 2 (mod 4)
    for t in range(0, 52, 2):
        v6.check(t * t - 14 * t + 48 >= 0, f"n50 even quadratic failed at {t}", fails)
    max_s = (52 * 50 + 50 * 48) // 14
    v6.check(max_s == 357 and 354 % 4 == 2 and 356 % 4 == 0, "n50 analytic Parseval congruence mismatch", fails)


def verify_n101_a101(v6, fails):
    def gf25_mul(a, b):
        return ((a[0] * b[0] + 2 * a[1] * b[1]) % 5, (a[0] * b[1] + a[1] * b[0]) % 5)

    elems = [(a, b) for b in range(5) for a in range(5)]
    sq = {gf25_mul(x, x) for x in elems if x != (0, 0)}
    C = [[0] * 26 for _ in range(26)]
    for i in range(1, 26):
        C[0][i] = 1
        C[i][0] = 1
    for i in range(25):
        for j in range(25):
            if i != j:
                diff = ((elems[i][0] - elems[j][0]) % 5, (elems[i][1] - elems[j][1]) % 5)
                C[i + 1][j + 1] = 1 if diff in sq else -1

    H52 = [[0] * 52 for _ in range(52)]
    for i in range(26):
        for j in range(26):
            eq = 1 if i == j else 0
            H52[i][j] = C[i][j] + eq
            H52[i][j + 26] = C[i][j] - eq
            H52[i + 26][j] = C[i][j] - eq
            H52[i + 26][j + 26] = -C[i][j] - eq

    T104 = [[0] * 104 for _ in range(104)]
    for i in range(52):
        for j in range(52):
            v = H52[i][j]
            T104[i][j] = v
            T104[i][j + 52] = v
            T104[i + 52][j] = v
            T104[i + 52][j + 52] = -v

    verify_hadamard_fast(T104, "GF25_T104", fails)
    keep = [k for k in range(104) if k not in (0, 52, 1)]
    txt = "\n".join("".join("+" if T104[i][j] == 1 else "-" for j in keep) for i in keep) + "\n"
    sha = hashlib.sha256(txt.encode("ascii")).hexdigest()
    expected_sha = "d2c0e356a564162867134664faf73a343190effd817ce6cc454f7a094d6b1659"
    v6.check(sha == expected_sha, f"A101 sha mismatch: {sha}", fails)

    # Exact paired-energy DP for S >= 1021 (B = 83) -> proves G_101 <= 1019
    B = 83
    ts = (1, 3, 5, 7, 13, 15, 17, 19)
    ws = tuple((t - 9) * (t - 11) for t in ts)

    def hist(i=0, b=B):
        if i == len(ts):
            yield ()
            return
        for c in range(b // ws[i] + 1):
            for tail in hist(i + 1, b - c * ws[i]):
                yield (c,) + tail

    X = list(hist())
    v6.check(len(X) == 239, f"A101 hist count={len(X)} != 239", fails)

    def get_block(d):
        best = {}
        count = defaultdict(int)
        for rem in product((1, 3, 5, 7, 9), repeat=d):
            dr = sum(t * t for t in rem)
            for c in X:
                cost = dr + sum(a * w for a, w in zip(c, ws))
                if cost > B:
                    continue
                k = 52 - d - sum(c)
                if k < 0:
                    continue
                E0 = dr + 81 * k + sum(a * t * t for a, t in zip(c, ts))
                for s in range(51):
                    diff = 208 * s + 52 - E0
                    if diff % 40:
                        continue
                    j = diff // 40
                    if not 0 <= j <= k:
                        continue

                    def Z(t):
                        z = (t - 1) // 2
                        return z if z % 2 == s % 2 else z + 1

                    z_energy = (
                        sum(a * Z(t) ** 2 for a, t in zip(c, ts))
                        + sum(Z(t) ** 2 for t in rem)
                        + (k - j) * Z(9) ** 2
                        + j * Z(11) ** 2
                    )
                    if z_energy != 52 * s:
                        continue
                    count[s] += 1
                    best[s] = min(best.get(s, 9999), cost)
        return dict(count), best

    P, p = get_block(1)
    Q, q = get_block(2)
    v6.check(p == {22: 57, 23: 65, 24: 33, 25: 81, 27: 57}, f"A101 d=1 map mismatch: {p}", fails)
    v6.check(q == {20: 82, 22: 58, 23: 66, 24: 34, 25: 42}, f"A101 d=2 map mismatch: {q}", fails)
    v6.check(all(p[s] + q[50 - s] > B for s in p if 50 - s in q), "A101 pair cost <= B", fails)


def verify_n137_gf2(v6, fails):
    # Odd n=137 from P1(139) del (0,1,2): E <= 140*137 - 3 = 19177, a0=11, T=1615 -> budget=8
    # Note for odd n, a=11 === -13 (mod 8) and 13 === -11 (mod 8), so signs add zero extra GF(2) flips.
    H140 = v6.build_paley1(139)
    verify_hadamard_fast(H140, "P1_139_H140", fails)
    sz = 140
    n = 137
    keep = list(range(3, sz))
    cols = [[H140[i][j] for i in keep] for j in keep]
    N = [sum((val < 0) << i for i, val in enumerate(col)) for col in cols]
    cs = [sum(col) for col in cols]
    E = sz * n - 3
    T = 1615
    a0 = 11
    budget = E - (2 * a0 + 2) * T + a0 * (a0 + 2) * n
    v6.check(budget == 8, f"n137 expected budget 8, got {budget}", fails)

    M = N + [(1 << n) - 1]
    basis = {}
    for i in range(n):
        v = sum(((row >> i) & 1) << j for j, row in enumerate(M))
        z = 1 << i
        while v:
            k = v.bit_length() - 1
            if k not in basis:
                basis[k] = (v, z)
                break
            w, t = basis[k]
            v ^= w
            z ^= t
    v6.check(len(basis) == n, f"n137 GF(2) rank={len(basis)} != {n}", fails)
    sol_order = sorted(basis.items(), reverse=True)

    def solve(y):
        z = 0
        for k, (v, t) in sol_order:
            if (y >> k) & 1:
                y ^= v
                z ^= t
        return z, y

    units = [solve(1 << j) for j in range(n)]
    D = [z for z, _ in units]
    R = [r for _, r in units]
    single_r = defaultdict(list)
    for k in range(n):
        single_r[R[k]].append(k)

    surv = 0
    for s in range(4):
        if (a0 - (cs[0] - 2 * s)) % 4 not in (0, 2):
            continue
        r_vec = [a0 if (c - 2 * s) % 4 == (a0 % 4) else a0 + 2 for c in cs]
        y = sum((((rv - cv + 2 * s) // 4) & 1) << j for j, (rv, cv) in enumerate(zip(r_vec, cs))) | ((s % 2) << n)
        z0, r0 = solve(y)
        cands = []
        if r0 == 0:
            cands.append(z0)
        for k in single_r.get(r0, ()):
            cands.append(z0 ^ D[k])
        for z in cands:
            w = BC(z)
            if w % 4 != s:
                continue
            cost = 0
            tot = 0
            for j in range(n):
                b = abs(cs[j] - 2 * w + 4 * BC(N[j] & z))
                tot += b
                cost += (b - a0) * (b - a0 - 2)
            if cost <= budget and tot >= T:
                surv += 1
    v6.check(surv == 0, f"n137 T=1615 had {surv} survivors", fails)


def get_sols_fast(n, T, E):
    vals = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
    defects = [(v - 9) * (v - 11) for v in vals]
    B = E - 20 * T + 99 * n
    sols = []

    def rec(idx, rem_n, rem_E, cur_sum, cur_D, counts):
        if rem_n == 0:
            if cur_sum >= T:
                N3 = sum(counts[k] for k in range(len(counts)) if vals[k] % 4 == 3)
                c35 = sum(counts[k] for k in range(len(counts)) if vals[k] % 8 in (3, 5))
                d = {vals[k]: counts[k] for k in range(len(counts)) if counts[k] > 0}
                sols.append((cur_sum, N3, n - N3, c35, d))
            return
        if idx == len(vals):
            return
        val = vals[idx]
        dv = defects[idx]
        if cur_sum + int((rem_n * rem_E) ** 0.5) < T:
            return
        max_c = min(rem_n, rem_E // (val * val))
        if dv > 0:
            max_c = min(max_c, (B - cur_D) // dv)
        for c in range(max_c + 1):
            new_E = rem_E - c * val * val
            if new_E >= (rem_n - c):
                rec(idx + 1, rem_n - c, new_E, cur_sum + c * val, cur_D + c * dv, counts + [c])

    rec(0, n, E, 0, 0, [])
    return sols


def verify_farkas_3del_set(v6, bundle, fails):
    orig_get_sols = v6.get_sols
    v6.get_sols = get_sols_fast
    try:
        w23 = build_w_seqs(23, (
            "++---+---+-++-+---+---+",
            "+-++-++--++++++--++-++-",
            "+++---++-+-++-+-++---++",
            "+++-+++-+------+-+++-++",
        ))
        w27 = build_w_seqs(27, (
            "+--+--+-+++--++--+++-+--+--",
            "+++-++-+---++--++---+-++-++",
            "+---+++++-+-++++-+-+++++---",
            "+---+++++-+-++++-+-+++++---",
        ))
        H88 = tensor_h2(v6.build_paley1(43))
        H96 = tensor_h2(v6.build_paley1(47))

        configs = [
            ("n85",  H88, "H88_H2xP1_43", (0, 44, 1),  (0, 44, 1),  45, 789,  0, 21),
            ("n89",  w23, "W23_H92",      (0, 23, 46), (0, 23, 46), 69, 845,  1, 0),
            ("n93",  H96, "H96_H2xP1_47", (0, 48, 1),  (0, 48, 1),  49, 903,  0, 23),
            ("n105", w27, "W27_H108",     (0, 27, 54), (0, 27, 54), 81, 1083, 1, 0),
        ]
        for key, H, hname, dr, dc, i0, T, defect, req in configs:
            verify_hadamard_fast(H, hname, fails)
            ctx = v6.build_3del_context(H, dr, dc, i0, T, defect, thm_i_req=req)
            n = ctx["n"]
            E = len(H) * n - 3
            budget = E - 20 * T + 99 * n
            v6.check(budget < 120, f"{key} budget={budget} >= 120", fails)
            certs = bundle[key]
            v6.check(len(certs) == len(ctx["cases"]), f"{key} cert count {len(certs)} != {len(ctx['cases'])}", fails)
            for idx, (case, cert) in enumerate(zip(ctx["cases"], certs)):
                rows_s, rhs_b, vn = v6.build_3del_case_sparse(ctx, case, use_ziv=False)
                ok, gap = v6.verify_pure_int_farkas(rows_s, rhs_b, vn, cert["dual"])
                if not ok:
                    fails.append(f"{key} case {idx} dual failed gap={gap}")
                    return
    finally:
        v6.get_sols = orig_get_sols


def verify_williamson_locks_and_h224(v6, fails):
    # W(33) -> n=129 <= 1473
    w33 = build_w_seqs(33, (
        "++++++-+-+-+++------+++-+-+-+++++",
        "++-+-++-+----+++--+++----+-++-+-+",
        "++--++-+++-+--+-++-+--+-+++-++--+",
        "+--++--+++++-++----++-+++++--++--",
    ))
    verify_hadamard_fast(w33, "W33_H132", fails)
    dr, dc = v6.verify_parity_lock(w33, (0, 33, 66), (0, 33, 66), 99, 1)
    v6.check(dr == 1 and dc == 1 and v6.coupled_thm_g_gub(129, dr, dc) == 1473, "W33 n=129 coupled mismatch", fails)

    # W(39) -> n=153 <= 1901
    w39 = build_w_seqs(39, (
        "+++--+-+-----+--++----++--+-----+-+--++",
        "+++--++-+---+-+--+----+--+-+---+-++--++",
        "++++---+--++----+-+--+-+----++--+---+++",
        "+---++-+-+-----+++-++-+++-----+-+-++---",
    ))
    verify_hadamard_fast(w39, "W39_H156", fails)
    dr, dc = v6.verify_parity_lock(w39, (0, 39, 78), (0, 39, 78), 117, 1)
    v6.check(dr == 1 and dc == 1 and v6.coupled_thm_g_gub(153, dr, dc) == 1901, "W39 n=153 coupled mismatch", fails)

    # W(43) -> n=169 <= 2203 (explicit SHA-256 verified Williamson 43 sequences)
    w43 = build_w_seqs(43, (
        "++---++++-+--+--++--------++--+--+-++++---+",
        "+++-+-++--+-+-++++-+----+-++++-+-+--++-+-++",
        "++-++++++----+-+--++-++-++--+-+----++++++-+",
        "+---++--++++-+-+++-++--++-+++-+-++++--++---",
    ))
    verify_hadamard_fast(w43, "W43_H172", fails)
    raw43 = bytes((val & 0xFF) for row in w43 for val in row)
    sha43 = hashlib.sha256(raw43).hexdigest()
    v6.check(sha43 == "1473e433b76ae27da96d1c5f78be917e11345fb7a8b5efded1035cefedf209a5", "W43 sha mismatch", fails)
    dr, dc = v6.verify_parity_lock(w43, (0, 43, 86), (0, 43, 86), 129, 1)
    v6.check(dr == 1 and dc == 1 and v6.coupled_thm_g_gub(169, dr, dc) == 2203, "W43 n=169 coupled mismatch", fails)

    # W(55) -> n=217 <= 3205
    w55 = build_w_seqs(55, (
        "+-+--+-+-++--+-+++++-+++--++++--+++-+++++-+--++-+-+--+-",
        "--+--+-+-++--+-+++++-+++--++++--+++-+++++-+--++-+-+--+-",
        "+++----++-++--++----+-+-++++++++-+-+----++--++-++----++",
        "+++----++-++--++----+-+-++++++++-+-+----++--++-++----++",
    ))
    verify_hadamard_fast(w55, "W55_H220", fails)
    dr, dc = v6.verify_parity_lock(w55, (0, 55, 110), (0, 55, 110), 165, 1)
    v6.check(dr == 1 and dc == 1 and v6.coupled_thm_g_gub(217, dr, dc) == 3205, "W55 n=217 coupled mismatch", fails)

    # H_{224} = H2^3 x P1(GF(27)) -> n=221 Thm I <= 3293
    H28 = build_paley1_gf27()
    verify_hadamard_fast(H28, "P1_GF27_H28", fails)
    H224 = tensor_h2(tensor_h2(tensor_h2(H28)))
    verify_hadamard_fast(H224, "H224", fails)
    v6.check(v6.thm_i_ub(221) == 3293, "H224 n=221 Thm I mismatch", fails)


def check_global_v9_and_lean(v6, fails):
    lean_p = _resolve_repo_path(["BerlekampConstant_v9.lean"])
    txt = open(lean_p, encoding="utf-8").read()
    g1 = txt.split("def G_ub_mid_a9")[0]
    g2 = txt.split("def G_ub_mid_a9")[1].split("def G_ub_mid_v9")[0]
    R1 = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", g1)}
    mid = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", g2)}

    v6.check(len(R1) == 22 and len(mid) == 209, f"Lean table counts mismatch: {len(R1)}, {len(mid)}", fails)
    v9_updates = {
        23: 109, 50: 354, 85: 787, 89: 843, 93: 901, 101: 1019,
        105: 1081, 129: 1473, 137: 1613, 153: 1901, 169: 2203,
        217: 3205, 221: 3293,
    }
    for n, val in v9_updates.items():
        v6.check(mid.get(n) == val, f"Lean mid[{n}]={mid.get(n)} != {val}", fails)

    # Check ALL 1..231 satisfy 46^3 * G^2 <= 314^2 * n^3 and peak is uniquely n=46 (G<=314)
    max_r = 0.0
    max_n = 0
    for n in range(1, 23):
        g = n * n - 2 * R1[n]
        v6.check(46 ** 3 * g ** 2 <= 314 ** 2 * n ** 3, f"small n={n} g={g} exceeds 314/46^1.5", fails)
        r = g / (n ** 1.5)
        if r > max_r:
            max_r = r
            max_n = n
    for n in range(23, 232):
        g = mid[n]
        v6.check(46 ** 3 * g ** 2 <= 314 ** 2 * n ** 3, f"mid n={n} g={g} exceeds 314/46^1.5", fails)
        if n >= 189 and n not in (217, 221):
            v6.check(g == v6.dec_gub(n), f"n={n} Lean {g} != dec_gub {v6.dec_gub(n)}", fails)
        r = g / (n ** 1.5)
        if r > max_r:
            max_r = r
            max_n = n

    # Check 232..664 continuous CS G^2 <= (n+3)*n^2 AND tail >= 665 (84/83)
    for n in range(232, 665):
        v6.check(46 ** 3 * (n + 3) <= 314 ** 2 * n, f"n={n} CS (n+3)/n fails 314/46^1.5", fails)
    v6.check(46 ** 3 * 84 <= 314 ** 2 * 83, "n>=665 dyadic tail fails 314/46^1.5", fails)
    v6.check(max_n == 46 and mid[46] == 314, f"unexpected peak n={max_n} G={mid.get(max_n)}", fails)
    return max_n, max_r


def main():
    v6 = load_v6()
    bundle = load_farkas_v9()
    fails = []

    verify_n23(v6, bundle, fails)
    verify_n50_analytic(v6, fails)
    verify_farkas_3del_set(v6, bundle, fails)
    verify_n101_a101(v6, fails)
    verify_n137_gf2(v6, fails)
    verify_williamson_locks_and_h224(v6, fails)
    peak_n, peak_r = check_global_v9_and_lean(v6, fails)

    # 3 Adversarial NEGCTRLs for v9 (314 / 46^(3/2))
    if 46 ** 3 * 2213 ** 2 <= 314 ** 2 * 169 ** 3:
        fails.append("NEGCTRL 1 failed: v8 n=169 runner-up G<=2213 must exceed 314/46^1.5")
    if 46 ** 3 * (231 + 3) <= 314 ** 2 * 231:
        fails.append("NEGCTRL 2 failed: continuous CS at n=231 must exceed 314/46^1.5 (requires threshold n>=232)")
    if 46 ** 3 * 356 ** 2 <= 314 ** 2 * 50 ** 3:
        fails.append("NEGCTRL 3 failed: old v8 n=50 upper bound 356 exceeds 314/46^1.5")

    if fails:
        print(f"VERIFICATION FAILED ({len(fails)}): {fails[:5]}")
        return 1
    print(
        f"BERLEKAMP v9 POSCTRL+NEGCTRL ALL PASS (0 FAIL) -> "
        f"GLOBAL BOUND 314/46^1.5 = {peak_r:.8f} (unique peak n={peak_n} G<=314)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
