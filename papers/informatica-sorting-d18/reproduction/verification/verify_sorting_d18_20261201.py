#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for sorting-network-d18 (Target #16).

Checks (under /usr/bin/python3 -I -B -O, zero third-party packages):
  [CHECK 1] Exhaustive 0-1 Principle evaluation across all 2^17=131,072 and 2^18=262,144
            binary vectors for Dobbelaere benchmarks (N17L74D10, N18L77D12, N18L78D11),
            drop-last-gate NEGCTRL failures, and near-miss witnesses (opt_77_11_err18,
            g18_b_d10_720vec).
  [CHECK 2] Exact canonical G_2 2-layer equivalence census (n=4,5,6) and Ehlers-Muller
            prefix window census |out(P)| / unsorted / sum(n-a-b) for L3..L8 and Green
            filters.
  [CHECK 3] Exact deterministic CNF reconstruction + pure-Python LRAT UNSAT proof replay
            for POSCTRL (n=5..8) and n=18 structural barriers (L6_d10, L5_d10,
            L7_d11_sz77, L8_d12_sz76).
"""
from __future__ import annotations

import itertools
import json
import os
import time


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION FAILURE: {msg}")


def find_asset(here: str, subdirs: tuple[str, ...], fname: str) -> str:
    p1 = os.path.join(here, fname)
    if os.path.isfile(p1):
        return p1
    parent = os.path.dirname(here)
    for sd in subdirs:
        p2 = os.path.join(parent, sd, fname)
        if os.path.isfile(p2):
            return p2
    raise RuntimeError(f"Missing asset {fname} near {here}")


def bitcount(x: int) -> int:
    # Python 3.9 safe (no int.bit_count())
    return bin(x).count("1")


def all_2n_masks(n: int) -> tuple[list[int], int]:
    full = (1 << (1 << n)) - 1
    wires = []
    for i in range(n):
        w = ((1 << (1 << i)) - 1) << (1 << i)
        cur = 1 << (i + 1)
        while cur < (1 << n):
            w |= (w << cur)
            cur <<= 1
        wires.append(w & full)
    return wires, full


def eval_unsorted_count(n: int, layers: list[list[list[int]]]) -> int:
    wires, _ = all_2n_masks(n)
    for lay in layers:
        used = 0
        for a, b in lay:
            require(0 <= a < b < n, f"invalid comparator ({a},{b}) on n={n}")
            bit_ab = (1 << a) | (1 << b)
            require((used & bit_ab) == 0, f"wire collision in layer {lay}")
            used |= bit_ab
            va, vb = wires[a], wires[b]
            wires[a] = va & vb
            wires[b] = va | vb
    bad = 0
    for i in range(n - 1):
        bad |= wires[i] & ~wires[i + 1]
    return bitcount(bad)


def window_stats(n: int, layers: list[list[list[int]]]) -> tuple[int, int, int]:
    wires, _ = all_2n_masks(n)
    for lay in layers:
        for a, b in lay:
            va, vb = wires[a], wires[b]
            wires[a] = va & vb
            wires[b] = va | vb
    # Fast per-byte vector assembly across 2^n entries
    total = 1 << n
    vals = [0] * total
    for i in range(n):
        wi = wires[i]
        bit = 1 << i
        # chunked extraction speeds pure Python significantly
        for base in range(0, total, 64):
            word = (wi >> base) & 0xFFFFFFFFFFFFFFFF
            while word:
                lsb = word & -word
                vals[base + lsb.bit_length() - 1] |= bit
                word ^= lsb
    seen = set(vals)
    tot_win = 0
    unsorted = 0
    full_w = (1 << n) - 1
    for m in seen:
        # leading 0s (from bit 0 upward)
        a = n if m == 0 else (m & -m).bit_length() - 1
        # trailing 1s (from bit n-1 downward)
        inv = full_w ^ m
        b = n if inv == 0 else (n - inv.bit_length())
        win = max(0, n - a - b)
        tot_win += win
        if win > 0:
            unsorted += 1
    return len(seen), unsorted, tot_win


def canonical_g2_counts(n: int) -> tuple[int, int]:
    l1 = tuple((2 * i, 2 * i + 1) for i in range(n // 2))
    l1_set = set(l1)

    def gen_matchings(wires: tuple[int, ...]):
        yield ()
        for i in range(len(wires)):
            for j in range(i + 1, len(wires)):
                e = (wires[i], wires[j])
                rem = wires[i + 1 : j] + wires[j + 1 :]
                for m in gen_matchings(rem):
                    yield (e,) + m

    max_m2 = [
        m
        for m in gen_matchings(tuple(range(n)))
        if len(m) == n // 2 and not (set(m) & l1_set)
    ]
    perm_cls = set()
    refl_cls = set()
    for m2 in max_m2:
        outs = set()
        for bits in range(1 << n):
            v = [(bits >> i) & 1 for i in range(n)]
            for l in (l1, m2):
                for a, b in l:
                    if v[a] > v[b]:
                        v[a], v[b] = v[b], v[a]
            outs.add(tuple(v))
        best = None
        best_r = None
        for p in itertools.permutations(range(n)):
            po = tuple(sorted(tuple(v[p[i]] for i in range(n)) for v in outs))
            if best is None or po < best:
                best = po
            ro = tuple(sorted(tuple(1 - v[p[i]] for i in range(n)) for v in outs))
            if best_r is None or ro < best_r:
                best_r = ro
        perm_cls.add(best)
        refl_cls.add(min(best, best_r))
    return len(perm_cls), len(refl_cls)


class CNFBuilder:
    def __init__(self) -> None:
        self.nvars = 0
        self.clauses: list[list[int]] = []

    def new_var(self) -> int:
        self.nvars += 1
        return self.nvars

    def add(self, *lits: int) -> None:
        self.clauses.append(list(lits))


def add_sequential_at_most_k(cnf: CNFBuilder, lits: list[int], k: int) -> None:
    n = len(lits)
    if k >= n:
        return
    if k == 0:
        for l in lits:
            cnf.add(-l)
        return
    s = [[cnf.new_var() for _ in range(k)] for _ in range(n)]
    cnf.add(-lits[0], s[0][0])
    for j in range(1, k):
        cnf.add(-s[0][j])
    for i in range(1, n - 1):
        cnf.add(-lits[i], s[i][0])
        cnf.add(-s[i - 1][0], s[i][0])
        for j in range(1, k):
            cnf.add(-lits[i], -s[i - 1][j - 1], s[i][j])
            cnf.add(-s[i - 1][j], s[i][j])
        cnf.add(-lits[i], -s[i - 1][k - 1])
    cnf.add(-lits[n - 1], -s[n - 2][k - 1])


def build_cnf(
    n: int,
    d: int,
    fixed_layers: list[list[list[int]]],
    active_vecs: list[tuple[int, ...]],
    max_rem_gates: int | None = None,
) -> tuple[int, list[list[int]]]:
    cnf = CNFBuilder()
    sk = len(fixed_layers)
    g = [{} for _ in range(d)]
    for k in range(sk, d):
        for i in range(n):
            for j in range(i + 1, n):
                g[k][(i, j)] = cnf.new_var()
        for w in range(n):
            inc = [g[k][(min(w, u), max(w, u))] for u in range(n) if u != w]
            m = len(inc)
            if m <= 1:
                continue
            s = [cnf.new_var() for _ in range(m - 1)]
            cnf.add(-inc[0], s[0])
            for idx in range(1, m - 1):
                cnf.add(-inc[idx], s[idx])
                cnf.add(-s[idx - 1], s[idx])
                cnf.add(-inc[idx], -s[idx - 1])
            cnf.add(-inc[m - 1], -s[m - 2])
    if max_rem_gates is not None:
        all_g = [g[k][e] for k in range(sk, d) for e in sorted(g[k])]
        add_sequential_at_most_k(cnf, all_g, max_rem_gates)
    one_down = [{} for _ in range(d)]
    one_up = [{} for _ in range(d)]
    for k in range(sk, d):
        for i in range(n):
            for hi in range(i + 1, n):
                if hi == i + 1:
                    one_down[k][(i, hi)] = g[k][(i, hi)]
                else:
                    v = cnf.new_var()
                    p, gk = one_down[k][(i, hi - 1)], g[k][(i, hi)]
                    cnf.add(-p, v)
                    cnf.add(-gk, v)
                    cnf.add(-v, p, gk)
                    one_down[k][(i, hi)] = v
        for i in range(n):
            for lo in range(i - 1, -1, -1):
                if lo == i - 1:
                    one_up[k][(lo, i)] = g[k][(lo, i)]
                else:
                    v = cnf.new_var()
                    p, gk = one_up[k][(lo + 1, i)], g[k][(lo, i)]
                    cnf.add(-p, v)
                    cnf.add(-gk, v)
                    cnf.add(-v, p, gk)
                    one_up[k][(lo, i)] = v
    for vs in active_vecs:
        if all(vs[i] <= vs[i + 1] for i in range(n - 1)):
            continue
        a = 0
        while a < n and vs[a] == 0:
            a += 1
        b = 0
        while b < n - a and vs[n - 1 - b] == 1:
            b += 1
        ones = sum(vs)
        y = [bool(0)] * (n - ones) + [bool(1)] * ones
        prev = {i: bool(vs[i]) for i in range(a, n - b)}
        for k in range(sk, d):
            cur = {
                i: (bool(y[i]) if k == d - 1 else cnf.new_var())
                for i in range(a, n - b)
            }
            for i in range(a, n - b):
                pv, cv = prev[i], cur[i]

                def emit(c_lits):
                    out = []
                    for lit in c_lits:
                        if lit is True:
                            return
                        if lit is False:
                            continue
                        out.append(lit)
                    cnf.add(*out)

                def bvar(val, pos=True):
                    if isinstance(val, int) and not isinstance(val, bool):
                        return val if pos else -val
                    return val if pos else (not val)

                od = one_down[k].get((i, n - b - 1), False)
                ou = one_up[k].get((a, i), False)
                emit([bvar(pv, False), od, bvar(cv, True)])
                emit([bvar(pv, True), ou, bvar(cv, False)])
                for j in range(i + 1, n - b):
                    gk, pj = g[k][(i, j)], prev[j]
                    emit([-gk, bvar(pv, True), bvar(cv, False)])
                    emit([-gk, bvar(pj, True), bvar(cv, False)])
                    emit([-gk, bvar(pv, False), bvar(pj, False), bvar(cv, True)])
                for j in range(a, i):
                    gk, pj = g[k][(j, i)], prev[j]
                    emit([-gk, bvar(pv, False), bvar(cv, True)])
                    emit([-gk, bvar(pj, False), bvar(cv, True)])
                    emit([-gk, bvar(pv, True), bvar(pj, True), bvar(cv, False)])
            prev = cur
    return cnf.nvars, cnf.clauses


def parse_dimacs(path: str) -> tuple[int, list[list[int]]]:
    nvars = 0
    clauses: list[list[int]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("c"):
                continue
            if s.startswith("p "):
                toks = s.split()
                nvars = int(toks[2])
                continue
            cl = [int(x) for x in s.split()]
            require(cl[-1] == 0, "DIMACS line missing 0")
            clauses.append(cl[:-1])
    return nvars, clauses


def verify_lrat(clauses: list[list[int]], lrat_path: str) -> int:
    db = {i + 1: cl for i, cl in enumerate(clauses)}
    steps = 0
    proved_empty = False
    with open(lrat_path, "r", encoding="utf-8") as f:
        for line in f:
            toks = line.split()
            if not toks:
                continue
            if toks[1] == "d":
                for x in toks[2:]:
                    if x == "0":
                        break
                    db.pop(int(x), None)
                continue
            cid = int(toks[0])
            zpos = toks.index("0", 1)
            new_cl = [int(x) for x in toks[1:zpos]]
            hints = [int(x) for x in toks[zpos + 1 : -1]]
            require(toks[-1] == "0", f"LRAT missing trailing 0 at {cid}")
            falsified = set(new_cl)
            conflict = False
            for hid in hints:
                require(hid > 0, f"unexpected negative RAT hint {hid}")
                hcl = db.get(hid)
                require(hcl is not None, f"missing LRAT clause id {hid}")
                unres = [lit for lit in hcl if lit not in falsified]
                if not unres:
                    conflict = True
                    break
                require(len(unres) == 1, f"hint {hid} not unit under RUP at {cid}")
                falsified.add(-unres[0])
            require(conflict, f"LRAT step {cid} did not conflict")
            db[cid] = new_cl
            steps += 1
            if not new_cl:
                proved_empty = True
    require(proved_empty, f"LRAT {os.path.basename(lrat_path)} did not prove []")
    return steps


def unsorted_canon_vecs(n: int, prefix: list[list[list[int]]], max_take: int) -> list[tuple[int, ...]]:
    wires, _ = all_2n_masks(n)
    for lay in prefix:
        for a, b in lay:
            va, vb = wires[a], wires[b]
            wires[a] = va & vb
            wires[b] = va | vb
    bad = 0
    for i in range(n - 1):
        bad |= wires[i] & ~wires[i + 1]
    seen = {}
    for off in range(0, 1 << n, 64):
        word = (bad >> off) & 0xFFFFFFFFFFFFFFFF
        while word:
            lsb = word & -word
            v_idx = off + lsb.bit_length() - 1
            vec = tuple((wires[w] >> v_idx) & 1 for w in range(n))
            if vec not in seen:
                a = 0
                while a < n and vec[a] == 0:
                    a += 1
                b = 0
                while b < n - a and vec[n - 1 - b] == 1:
                    b += 1
                seen[vec] = n - a - b
            word ^= lsb
    return sorted(seen.keys(), key=lambda v: (seen[v], sum(v), v))[:max_take]


def main() -> None:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = find_asset(here, ("witnesses",), "witnesses_sorting_d18.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # [CHECK 1] Exhaustive 0-1 Principle checks on benchmarks & near-misses
    bms = data["benchmarks"]
    bm_msgs = []
    for name in ("N17L74D10", "N18L77D12", "N18L78D11"):
        bm = bms[name]
        nn, sz, dp, lays = bm["n"], bm["size"], bm["depth"], bm["layers"]
        require(len(lays) == dp and sum(len(l) for l in lays) == sz, f"{name} shape mismatch")
        require(eval_unsorted_count(nn, lays) == 0, f"{name} failed 0-1 check")
        # NEGCTRL: drop final comparator
        neg_lays = lays[:-1] + ([lays[-1][:-1]] if len(lays[-1]) > 1 else [])
        neg_cnt = eval_unsorted_count(nn, neg_lays)
        require(neg_cnt > 0, f"{name} NEGCTRL unexpectedly sorted all vectors")
        bm_msgs.append(f"{name}=0/{1 << nn}(neg={neg_cnt})")

    for nm_key in ("opt_77_11_err18", "g18_b_d10_720vec"):
        nm = data["near_misses"][nm_key]
        cnt = eval_unsorted_count(nm["n"], nm["layers"])
        require(cnt == nm["expected_unsorted_2n"], f"{nm_key} unsorted {cnt} != {nm['expected_unsorted_2n']}")
        bm_msgs.append(f"{nm_key}={cnt}/{1 << nm['n']}")
    print(f"[CHECK 1] PASS: 0-1 Principle benchmarks & near-misses ({', '.join(bm_msgs)})")

    # [CHECK 2] Canonical G_2 counts & Prefix Output Window Census
    for n_str, exp in data["expected_g2_small"].items():
        p_cnt, r_cnt = canonical_g2_counts(int(n_str))
        require(p_cnt == exp["perm"] and r_cnt == exp["perm_refl"], f"G_2 mismatch at n={n_str}")

    cen = data["expected_window_census"]
    for bname in ("N18L78D11", "N18L77D12"):
        lays = bms[bname]["layers"]
        for k_str, exp_arr in cen[bname].items():
            got = list(window_stats(18, lays[: int(k_str)]))
            require(got == exp_arr, f"{bname} L{k_str} window mismatch: {got} != {exp_arr}")
    for gkey, nn in (("n17_green16", 17), ("n18_green16_p16_17", 18), ("n18_green16_p0_17", 18)):
        pref_map = {
            "n17_green16": data["n17_green16_prefix"],
            "n18_green16_p16_17": data["g18_a_prefix"],
            "n18_green16_p0_17": data["g18_b_prefix"],
        }
        d_cnt, u_cnt, w_sum = window_stats(nn, pref_map[gkey])
        exp_g = cen[gkey]
        require(
            [d_cnt, u_cnt, w_sum] == [exp_g["out"], exp_g["unsorted"], exp_g["win_sum"]],
            f"{gkey} window mismatch: {(d_cnt, u_cnt, w_sum)}",
        )
    print("[CHECK 2] PASS: G_2 small census (n=4..6) and Ehlers-Muller window sums (L3..L8, Green16)")

    # [CHECK 3] Exact deterministic CNF reconstruction + Pure-Python LRAT UNSAT Replay (8 proofs!)
    lrat_summary = []
    # 3a. Small POSCTRL (n=5..8)
    for nn, dd in ((5, 4), (6, 4), (7, 5), (8, 5)):
        base = f"sort_n{nn}_d{dd}"
        cnf_p = find_asset(here, ("inputs",), f"{base}.cnf")
        lrat_p = find_asset(here, ("certificates",), f"{base}.lrat")
        bz1 = [[(i, nn - 1 - i) for i in range(nn // 2)]]
        # Clean deterministic prefix outputs:
        seen_vs = set()
        for raw in itertools.product((0, 1), repeat=nn):
            v = list(raw)
            for a, b in bz1[0]:
                if v[a] > v[b]:
                    v[a], v[b] = v[b], v[a]
            seen_vs.add(tuple(v))
        nvars_g, cls_g = build_cnf(nn, dd, bz1, sorted(seen_vs), max_rem_gates=None)
        nvars_f, cls_f = parse_dimacs(cnf_p)
        require((nvars_g, cls_g) == (nvars_f, cls_f), f"{base} CNF mismatch")
        st = verify_lrat(cls_f, lrat_p)
        lrat_summary.append(f"{base}:{st}")

    # 3b. Exact n=18 barrier certificates (L6_d10, L5_d10, L7_d11_sz77, L8_d12_sz76)
    n18_specs = [
        ("L6_d10", 10, bms["N18L78D11"]["layers"][:6], None, 224),
        ("L5_d10", 10, bms["N18L78D11"]["layers"][:5], None, 200),
        ("L7_d11_sz77", 11, bms["N18L78D11"]["layers"][:7], 24, 109),
        ("L8_d12_sz76", 12, bms["N18L77D12"]["layers"][:8], 24, 102),
    ]
    for base, td, pref, mrem, scnt in n18_specs:
        cnf_p = find_asset(here, ("inputs",), f"{base}.cnf")
        lrat_p = find_asset(here, ("certificates",), f"{base}.lrat")
        vecs = unsorted_canon_vecs(18, pref, scnt)
        require(len(vecs) == scnt, f"{base} vec count {len(vecs)} != {scnt}")
        nvars_g, cls_g = build_cnf(18, td, pref, vecs, max_rem_gates=mrem)
        nvars_f, cls_f = parse_dimacs(cnf_p)
        require((nvars_g, cls_g) == (nvars_f, cls_f), f"{base} CNF mismatch vs regenerated exact formula")
        st = verify_lrat(cls_f, lrat_p)
        lrat_summary.append(f"{base}:{st}")

    print(f"[CHECK 3] PASS: All 8 DIMACS CNFs canonically matched & pure-Python LRAT replayed ({', '.join(lrat_summary)})")
    print(f"ALL STANDALONE VERIFICATIONS PASSED in {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
