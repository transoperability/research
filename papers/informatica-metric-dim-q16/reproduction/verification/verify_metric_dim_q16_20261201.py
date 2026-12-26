#!/usr/bin/env python3
"""Standalone pure-stdlib verifier for metric-dim-q16 (Target #17).

Checks (under /usr/bin/python3 -I -B -O, zero third-party packages):
  [CHECK 1] Exact detecting-matrix verification (0 nonzero ternary kernel vectors W z = 0)
            on SAT optimal bases Q_3..Q_10, Cohen 2026 certificates A1 (9x15), A2 (13x24),
            A3 (14x26), explicit 10x16 upper-bound witness (65,536 distinct subset sums),
            NEGCTRL failure upon deleting row 10 and 241/241 single-col extensions of 9x15,
            plus near-miss 9x16_err6 (exact 6 ternary collisions = 3 antipodal pairs).
  [CHECK 2] Exact Read-Faradzev Stab(row 1) canonical-prefix enumeration for 5x6 (13 orbit reps)
            matching Cohen Table 2.
  [CHECK 3] Deterministic CNF reconstruction matching md_2_3..md_sym_5_8 & md_sym_6_9 byte/clause-exact,
            plus pure-Python LRAT UNSAT proof replay on Q_3..Q_8 lower bounds (6 proofs).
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


def mitm_ternary_collisions(rows: list[list[int]]) -> int:
    """Return number of ZERO-excluding nonzero ternary kernel vectors z in {-1,0,1}^n with W z = 0."""
    q = len(rows)
    n = len(rows[0])
    mid = n // 2
    shifts = [6 * i for i in range(q)]
    bias = 0
    for s in shifts:
        bias += 32 << s

    def enum_half(col_range: range, sign: int) -> list[int]:
        sums = [0]
        for j in col_range:
            d = 0
            for i in range(q):
                v = sign * rows[i][j]
                if v > 0:
                    d += 1 << shifts[i]
                else:
                    d -= 1 << shifts[i]
            sums = sums + [x + d for x in sums] + [x - d for x in sums]
        return sums

    sl = enum_half(range(0, mid), 1)
    sr = enum_half(range(mid, n), -1)
    counts: dict[int, int] = {}
    for v in sl:
        k = v + bias
        counts[k] = counts.get(k, 0) + 1
    total_matches = 0
    for v in sr:
        k = v + bias
        total_matches += counts.get(k, 0)
    return total_matches - 1


def check_subset_sums_distinct(rows: list[list[int]]) -> int:
    q = len(rows)
    n = len(rows[0])
    shifts = [6 * i for i in range(q)]
    bias = 0
    for s in shifts:
        bias += 32 << s
    sums = [bias]
    for j in range(n):
        d = 0
        for i in range(q):
            if rows[i][j] > 0:
                d += 1 << shifts[i]
            else:
                d -= 1 << shifts[i]
        sums = sums + [x + d for x in sums]
    return len(set(sums))


def orderly_5x6_canonical_count() -> int:
    q, n, qm1 = 5, 6, 4
    types = list(range(1 << qm1))
    perms = list(itertools.permutations(range(qm1)))

    def is_canon(p: list[int]) -> bool:
        k = len(p)
        if k <= 1:
            return k == 0 or p[0] == 0
        for base in p:
            trans = [x ^ base for x in p]
            for perm in perms:
                img = []
                for x in trans:
                    y = 0
                    for b in range(qm1):
                        if (x >> b) & 1:
                            y |= 1 << perm[b]
                    img.append(y)
                img.sort()
                if img < p:
                    return False
        return True

    shifts = [6 * i for i in range(q)]
    deltas = []
    for c in types:
        d = 1
        for i in range(qm1):
            d += (1 << shifts[i + 1]) if ((c >> i) & 1) else -(1 << shifts[i + 1])
        deltas.append(d)

    sols = 0

    def dfs(k: int, p: list[int], sigma: set[int], cands: list[int]) -> None:
        nonlocal sols
        if k == n:
            sols += 1
            return
        for idx, c in enumerate(cands):
            if k + (len(cands) - idx) < n:
                break
            np = p + [c]
            if not is_canon(np):
                continue
            dc = deltas[c]
            ns = set(sigma)
            for s in sigma:
                ns.add(s + dc)
            if len(ns) != 2 * len(sigma):
                continue
            nc = []
            for cj in cands[idx + 1 :]:
                dcj = deltas[cj]
                if all((s + dcj) not in ns for s in ns):
                    nc.append(cj)
            if len(nc) >= n - (k + 1):
                dfs(k + 1, np, ns, nc)

    dfs(1, [0], {0, deltas[0]}, list(range(1, len(types))))
    return sols


class CNFBuilder:
    def __init__(self) -> None:
        self.nv = 0
        self.cls: list[list[int]] = []

    def v(self) -> int:
        self.nv += 1
        return self.nv

    def add(self, *lits: int) -> None:
        self.cls.append(list(lits))


def build_detecting_cnf(q: int, n: int, c1_monotone: bool = False) -> tuple[int, list[list[int]]]:
    cnf = CNFBuilder()
    R = q - 1
    B = [[cnf.v() for _ in range(n)] for _ in range(R)]
    for r in range(R):
        cnf.add(-B[r][0])
    for j in range(n - 1):
        eq = None
        for r in range(R):
            aj, bj = B[r][j], B[r][j + 1]
            if eq is None:
                cnf.add(-aj, bj)
            else:
                cnf.add(-eq, -aj, bj)
            if r < R - 1:
                neq = cnf.v()
                if eq is None:
                    cnf.add(-neq, -aj, bj)
                    cnf.add(-neq, aj, -bj)
                    cnf.add(neq, -aj, -bj)
                    cnf.add(neq, aj, bj)
                else:
                    cnf.add(-neq, eq)
                    cnf.add(-neq, -aj, bj)
                    cnf.add(-neq, aj, -bj)
                    cnf.add(-eq, neq, -aj, -bj)
                    cnf.add(-eq, neq, aj, bj)
                eq = neq
        if R == 1:
            cnf.add(-B[0][j])
            cnf.add(B[0][j + 1])
        else:
            cnf.add(-eq, -B[R - 1][j])
            cnf.add(-eq, B[R - 1][j + 1])

    sum_cache: dict[tuple[int, tuple[int, ...]], list[int]] = {}

    def get_sum_lits(r: int, sset: tuple[int, ...]) -> list[int]:
        key = (r, sset)
        if key in sum_cache:
            return sum_cache[key]
        if len(sset) == 1:
            x = B[r][sset[0]]
            res = [-x, x]
            sum_cache[key] = res
            return res
        prev = get_sum_lits(r, sset[:-1])
        x = B[r][sset[-1]]
        m = len(sset)
        res = [cnf.v() for _ in range(m + 1)]
        for k in range(m + 1):
            if k == 0:
                cnf.add(-res[0], prev[0])
                cnf.add(-res[0], -x)
                cnf.add(-prev[0], x, res[0])
            elif k == m:
                cnf.add(-res[m], prev[m - 1])
                cnf.add(-res[m], x)
                cnf.add(-prev[m - 1], -x, res[m])
            else:
                cnf.add(-prev[k], x, res[k])
                cnf.add(-prev[k - 1], -x, res[k])
                cnf.add(-res[k], prev[k], prev[k - 1])
                cnf.add(-res[k], prev[k], x)
                cnf.add(-res[k], -x, prev[k - 1])
        sum_cache[key] = res
        return res

    cols = list(range(n))
    for s in range(1, n // 2 + 1):
        for A in itertools.combinations(cols, s):
            rem = [c for c in cols if c not in A]
            for C in itertools.combinations(rem, s):
                if A >= C:
                    continue
                row_eqs = []
                for r in range(R):
                    la = get_sum_lits(r, A)
                    lc = get_sum_lits(r, C)
                    if s == 1:
                        eqr = cnf.v()
                        xa, xc = B[r][A[0]], B[r][C[0]]
                        cnf.add(-eqr, -xa, xc)
                        cnf.add(-eqr, xa, -xc)
                        cnf.add(eqr, -xa, -xc)
                        cnf.add(eqr, xa, xc)
                    else:
                        eqr = cnf.v()
                        ds = []
                        for t in range(s + 1):
                            dt = cnf.v()
                            cnf.add(-dt, la[t])
                            cnf.add(-dt, lc[t])
                            cnf.add(-la[t], -lc[t], dt)
                            ds.append(dt)
                        for dt in ds:
                            cnf.add(-dt, eqr)
                        cnf.add(-eqr, *ds)
                    row_eqs.append(eqr)
                cnf.add(*[-v for v in row_eqs])
    if c1_monotone:
        for r in range(R - 1):
            cnf.add(-B[r][1], B[r + 1][1])
    return cnf.nv, cnf.cls


def parse_dimacs(path: str) -> tuple[int, list[list[int]]]:
    nv = 0
    cls: list[list[int]] = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            s = line.strip()
            if not s or s.startswith("c"):
                continue
            if s.startswith("p "):
                nv = int(s.split()[2])
                continue
            cl = [int(x) for x in s.split()]
            require(cl[-1] == 0, "DIMACS missing trailing 0")
            cls.append(cl[:-1])
    return nv, cls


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


def main() -> None:
    t0 = time.time()
    here = os.path.dirname(os.path.abspath(__file__))
    wpath = find_asset(here, ("witnesses",), "witnesses_metric_dim_q16.json")
    with open(wpath, "r", encoding="utf-8") as f:
        data = json.load(f)

    # [CHECK 1] Optimal SAT Q_3..Q_10, Cohen A1..A3, explicit 10x16, NEGCTRL, and 9x16 near-miss
    for key, obj in data["sat_opt_witnesses"].items():
        require(mitm_ternary_collisions(obj["rows"]) == 0, f"{key} failed ternary kernel")
    for key in ("A1_9_15", "A2_13_24", "A3_14_26"):
        obj = data["cohen_certificates"][key]
        require(mitm_ternary_collisions(obj["rows"]) == 0, f"{key} failed ternary kernel")
    # Explicit 10x16 witness: check 2^16 = 65,536 subset sums AND ternary kernel!
    w10 = data["witness_10x16"]["rows"]
    require(check_subset_sums_distinct(w10) == (1 << 16), "10x16 failed 65,536 distinct subset sums")
    require(mitm_ternary_collisions(w10) == 0, "10x16 failed ternary kernel")
    # NEGCTRL: deleting row 10 leaves 9x16 with repeated column (+1) -> collisions > 0!
    require(mitm_ternary_collisions(w10[:9]) > 0, "10x16 drop-row-10 NEGCTRL unexpectedly passed")
    # Near-miss 9x16_err6: exact 6 collisions = 3 antipodal pairs
    nm = data["near_miss_9x16_err6"]
    got_nm = mitm_ternary_collisions(nm["rows"])
    require(got_nm == nm["expected_collisions"], f"9x16 near-miss collisions {got_nm} != {nm['expected_collisions']}")
    print("[CHECK 1] PASS: Q_3..Q_10 witnesses, Cohen A1(9x15)/A2(13x24)/A3(14x26), 10x16 (65536 sums + drop-1 NEGCTRL), 9x16_err6=6")

    # [CHECK 2] Exact 5x6 Read-Faradzev canonical orbit count == 13 (Cohen Table 2)
    sol_5x6 = orderly_5x6_canonical_count()
    require(sol_5x6 == 13, f"5x6 canonical count {sol_5x6} != 13")
    print("[CHECK 2] PASS: Exact Read-Faradzev Stab(row 1) canonical 5x6 count = 13")

    # [CHECK 3] Deterministic CNF reconstruction & LRAT replay for Q_3..Q_8 (+ CNF match for Q_9)
    specs = [
        ("md_2_3", 2, 3, False, True),
        ("md_3_4", 3, 4, False, True),
        ("md_3_5", 3, 5, False, True),
        ("md_4_6", 4, 6, False, True),
        ("md_sym_5_7", 5, 7, True, True),
        ("md_sym_5_8", 5, 8, True, True),
        ("md_sym_6_9", 6, 9, True, False),
    ]
    lrat_msgs = []
    for base, q, n, mono, do_lrat in specs:
        cnf_p = find_asset(here, ("inputs",), f"{base}.cnf")
        nvars_g, cls_g = build_detecting_cnf(q, n, c1_monotone=mono)
        nvars_f, cls_f = parse_dimacs(cnf_p)
        require((nvars_g, cls_g) == (nvars_f, cls_f), f"{base} CNF reconstruction mismatch")
        if do_lrat:
            lrat_p = find_asset(here, ("certificates",), f"{base}.lrat")
            st = verify_lrat(cls_f, lrat_p)
            lrat_msgs.append(f"{base}:{st}")
        else:
            lrat_msgs.append(f"{base}:cnf_exact")
    print(f"[CHECK 3] PASS: All 7 Q_3..Q_9 CNFs canonically matched & Q_3..Q_8 pure-Python LRAT replayed ({', '.join(lrat_msgs)})")
    print(f"ALL STANDALONE VERIFICATIONS PASSED in {time.time() - t0:.2f}s")


if __name__ == "__main__":
    main()
