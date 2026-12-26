#!/usr/bin/env python3
"""
Standalone zero-solver pure-stdlib verifier for MATHEMATICA_BERLEKAMP_R13 v10:
Proves the global Gale-Berlekamp / Bennett upper bound:
  G(n) / n^(3/2) <= 433 / 57^(3/2) = 1.0061798434...  for ALL n >= 1,
  i.e. 57^3 * G(n)^2 <= 433^2 * n^3,
shattering all 3 bottlenecks above 433/57^(3/2) in v9 (314/46^(3/2) = 1.00645238):
  - n =  46 <=  310  (0.993631 < 1.000: T_48 = H_2 x P_1(23) del (0,24) paired energy)
  - n = 109 <= 1143  (1.004400: T_112 = H_2 x (H_2 x P_1(GF(27))) del (0,56,1) paired-energy DP)
  - n = 145 <= 1755  (1.005137: P_2(73) order 148 del (0,74,1) GF(2) full-rank=145 MITM <= 3 defects)

Run cleanly with: /usr/bin/python3 -I -B -O verify_berlekamp_v10.py
"""
from collections import defaultdict
import importlib.util
from itertools import product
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


def tensor_h2(M):
    m = len(M)
    return [
        [M[i // 2][j // 2] * (-1 if (i % 2 and j % 2) else 1) for j in range(2 * m)]
        for i in range(2 * m)
    ]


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
            H[i + 1][j + 1] = 1 if (i == j or sub(elems[i], elems[j]) in sq) else -1
    return H


def build_paley2_prime(p):
    sq = {pow(x, 2, p) for x in range(1, p)}
    C = [[0] * (p + 1) for _ in range(p + 1)]
    for i in range(1, p + 1):
        C[0][i] = 1
        C[i][0] = 1
    for i in range(p):
        for j in range(p):
            if i != j:
                C[i + 1][j + 1] = 1 if (i - j) % p in sq else -1
    sz = 2 * (p + 1)
    H = [[0] * sz for _ in range(sz)]
    for i in range(p + 1):
        for j in range(p + 1):
            eq = 1 if i == j else 0
            H[i][j] = C[i][j] + eq
            H[i][j + p + 1] = C[i][j] - eq
            H[i + p + 1][j] = C[i][j] - eq
            H[i + p + 1][j + p + 1] = -C[i][j] - eq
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


def verify_n46_paired_energy(v6, fails):
    # T_48 = [[H24, H24], [H24, -H24]] deleting rows/cols (0, 24) leaves 23 intact pairs, 0 singletons.
    H24 = v6.build_paley1(23)
    T48 = tensor_h2(H24)
    # Also explicitly construct block form [[H24, H24], [H24, -H24]] and verify Hadamard orthogonality
    B48 = [[H24[i % 24][j % 24] * (-1 if (i >= 24 and j >= 24) else 1) for j in range(48)] for i in range(48)]
    verify_hadamard_fast(B48, "B48_H2xP1_23", fails)

    def max_l1(n_half, energy, mod4):
        if mod4 == 0:
            s_val = 0
            rem = energy
            for sc in (16, 48, 80, 112, 144, 176):
                take = min(n_half, rem // sc)
                s_val += 4 * take
                rem -= take * sc
            return s_val
        s_val = 2 * n_half
        rem = energy - 4 * n_half
        if rem < 0:
            return -999
        for sc in (32, 64, 96, 128, 160, 192):
            take = min(n_half, rem // sc)
            s_val += 4 * take
            rem -= take * sc
        return s_val

    best = max(
        max_l1(23, 96 * s, 0) + max_l1(23, 96 * (23 - s) - 4, 2)
        for s in range(0, 24, 2)
    )
    v6.check(best == 310, f"n46 paired-energy max expected 310, got {best}", fails)


def verify_n109_paired_energy(v6, fails):
    # Construct explicit H56 = H2 x P1(GF(27)) and T112 = [[H56, H56], [H56, -H56]] deleting {0, 56, 1}
    H28 = build_paley1_gf27()
    H56 = tensor_h2(H28)
    verify_hadamard_fast(H56, "H56_H2xP1_GF27", fails)
    T112 = [
        [H56[i % 56][j % 56] * (-1 if (i >= 56 and j >= 56) else 1) for j in range(112)]
        for i in range(112)
    ]
    verify_hadamard_fast(T112, "T112_H2xH56", fails)

    # Paired-energy DP at S >= 1145 (B = 112*109 + 99*109 - 20*1145 = 99) -> min pair cost = 139 > 99
    m_h = 56
    T = 1145
    B = m_h * 2 * 109 + 99 * 109 - 20 * T
    v6.check(B == 99, f"n109 expected B=99, got {B}", fails)
    ts = (1, 3, 5, 7, 13, 15, 17, 19, 21)
    ws = tuple((t - 9) * (t - 11) for t in ts)

    def hist(i=0, b=B):
        if i == len(ts):
            yield ()
            return
        for c in range(b // ws[i] + 1):
            for tail in hist(i + 1, b - c * ws[i]):
                yield (c,) + tail

    X = list(hist())

    def dp(d):
        best = {}
        for rem in product((1, 3, 5, 7, 9, 11), repeat=d):
            dr = sum(t * t for t in rem)
            for c in X:
                cost = dr + sum(a * w for a, w in zip(c, ws))
                if cost > B:
                    continue
                k = m_h - d - sum(c)
                if k < 0:
                    continue
                E0 = dr + 81 * k + sum(a * t * t for a, t in zip(c, ts))
                for s in range(m_h - 1):
                    diff = 4 * m_h * s + m_h - E0
                    if diff % 40:
                        continue
                    j = diff // 40
                    if not 0 <= j <= k:
                        continue

                    def Z(t):
                        z = (t - 1) // 2
                        return z if z % 2 == s % 2 else z + 1

                    z_en = (
                        sum(a * Z(t) ** 2 for a, t in zip(c, ts))
                        + sum(Z(t) ** 2 for t in rem)
                        + (k - j) * Z(9) ** 2
                        + j * Z(11) ** 2
                    )
                    if z_en == m_h * s:
                        best[s] = min(best.get(s, 9999), cost)
        return best

    p1 = dp(1)
    p2 = dp(2)
    pair_costs = [p1[s] + p2[54 - s] for s in p1 if (54 - s) in p2]
    v6.check(all(c > B for c in pair_costs), f"n109 surviving pair costs <= {B}: {pair_costs}", fails)
    v6.check(min(pair_costs) == 139, f"n109 expected min pair cost 139, got {min(pair_costs)}", fails)


def verify_n145_gf2_mitm(v6, fails):
    # P2(73) order 148 deleting (0, 74, 1) -> n=145 odd, rank=145, E<=21457, T=1757, a0=11, budget=24 (<=3 defects)
    H148 = build_paley2_prime(73)
    verify_hadamard_fast(H148, "P2_73_H148", fails)
    sz = 148
    n = 145
    keep = [k for k in range(sz) if k not in (0, 74, 1)]
    cols = [[H148[i][j] for i in keep] for j in keep]
    N = [sum((val < 0) << i for i, val in enumerate(col)) for col in cols]
    cs = [sum(col) for col in cols]
    E = sz * n - 3
    T = 1757
    a0 = 11
    budget = E - (2 * a0 + 2) * T + a0 * (a0 + 2) * n
    v6.check(budget == 24, f"n145 expected budget 24, got {budget}", fails)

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
    v6.check(len(basis) == n, f"n145 rank={len(basis)} != {n}", fails)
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
    single_map = defaultdict(list)
    single_map[0].append(0)
    for k in range(n):
        single_map[R[k]].append(D[k])

    surv = 0
    for s in range(4):
        if (a0 - (cs[0] - 2 * s)) % 4 not in (0, 2):
            continue
        r_vec = [a0 if (c - 2 * s) % 4 == (a0 % 4) else a0 + 2 for c in cs]
        y = sum((((rv - cv + 2 * s) // 4) & 1) << j for j, (rv, cv) in enumerate(zip(r_vec, cs))) | ((s % 2) << n)
        z0, r0 = solve(y)
        cands = set()
        if r0 in single_map:
            for dz in single_map[r0]:
                cands.add(z0 ^ dz)
        for i in range(n):
            ri = r0 ^ R[i]
            zi = z0 ^ D[i]
            for j in range(i + 1, n):
                rij = ri ^ R[j]
                zij = zi ^ D[j]
                if rij in single_map:
                    for dz in single_map[rij]:
                        cands.add(zij ^ dz)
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
                if cost > budget:
                    break
            else:
                if tot >= T:
                    surv += 1
    v6.check(surv == 0, f"n145 T=1757 had {surv} survivors", fails)


def check_global_v10_and_lean(v6, fails):
    lean9_p = _resolve_repo_path([
        "BerlekampConstant_v9.lean",
    ])
    lean10_p = _resolve_repo_path(["BerlekampConstant_v10.lean"])
    txt9 = open(lean9_p, encoding="utf-8").read()
    txt10 = open(lean10_p, encoding="utf-8").read()

    g2_9 = txt9.split("def G_ub_mid_a9")[1].split("def G_ub_mid_v9")[0]
    mid9 = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", g2_9)}

    g1 = txt10.split("def G_ub_mid_a10")[0]
    g2 = txt10.split("def G_ub_mid_a10")[1].split("def G_ub_mid_v10")[0]
    R1 = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", g1)}
    mid = {int(k): int(v) for k, v in re.findall(r"\|\s*(\d+)\s*=>\s*(\d+)", g2)}

    v6.check(len(R1) == 22 and len(mid) == 219, f"Lean table counts mismatch: {len(R1)}, {len(mid)}", fails)
    v10_updates = {46: 310, 109: 1143, 145: 1755}
    for n, val in v10_updates.items():
        v6.check(mid.get(n) == val, f"Lean mid[{n}]={mid.get(n)} != {val}", fails)
    for n in range(23, 232):
        if n not in v10_updates:
            v6.check(mid[n] == mid9[n], f"n={n} mismatch vs v9", fails)
    for n in range(232, 242):
        v6.check(mid[n] == v6.dec_gub(n), f"n={n} mismatch vs dec_gub", fails)

    max_r = 0.0
    max_n = 0
    for n in range(1, 23):
        g = n * n - 2 * R1[n]
        v6.check(57 ** 3 * g ** 2 <= 433 ** 2 * n ** 3, f"small n={n} exceeds 433/57^1.5", fails)
        r = g / (n ** 1.5)
        if r > max_r:
            max_r = r
            max_n = n
    for n in range(23, 242):
        g = mid[n]
        v6.check(57 ** 3 * g ** 2 <= 433 ** 2 * n ** 3, f"mid n={n} g={g} exceeds 433/57^1.5", fails)
        r = g / (n ** 1.5)
        if r > max_r:
            max_r = r
            max_n = n

    for n in range(242, 665):
        v6.check(57 ** 3 * (n + 3) <= 433 ** 2 * n, f"n={n} CS (n+3)/n fails 433/57^1.5", fails)
    v6.check(57 ** 3 * 84 <= 433 ** 2 * 83, "n>=665 dyadic tail fails 433/57^1.5", fails)
    v6.check(max_n == 57 and mid[57] == 433, f"unexpected peak n={max_n} G={mid.get(max_n)}", fails)
    return max_n, max_r


def main():
    v6 = load_v6()
    fails = []

    verify_n46_paired_energy(v6, fails)
    verify_n109_paired_energy(v6, fails)
    verify_n145_gf2_mitm(v6, fails)
    peak_n, peak_r = check_global_v10_and_lean(v6, fails)

    # 3 Adversarial NEGCTRLs for v10 (433 / 57^(3/2))
    if 57 ** 3 * 314 ** 2 <= 433 ** 2 * 46 ** 3:
        fails.append("NEGCTRL 1 failed: v9 peak n=46 G<=314 must exceed 433/57^1.5")
    if 57 ** 3 * (241 + 3) <= 433 ** 2 * 241:
        fails.append("NEGCTRL 2 failed: continuous CS at n=241 must exceed 433/57^1.5 (requires threshold n>=242)")
    if 57 ** 3 * 1757 ** 2 <= 433 ** 2 * 145 ** 3:
        fails.append("NEGCTRL 3 failed: old n=145 upper bound 1757 exceeds 433/57^1.5")

    if fails:
        print(f"VERIFICATION FAILED ({len(fails)}): {fails[:5]}")
        return 1
    print(
        f"BERLEKAMP v10 POSCTRL+NEGCTRL ALL PASS (0 FAIL) -> "
        f"GLOBAL BOUND 433/57^1.5 = {peak_r:.8f} (unique peak n={peak_n} G<=433)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
