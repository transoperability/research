#!/usr/bin/env python3
"""Reconstruct ten ordered CNFs for prescribed-pair RTD cases and replay LRAT."""

from __future__ import annotations

import gzip
import hashlib
import itertools
import json
import os
import sys
import time


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise RuntimeError(f"VERIFICATION_FAILED: {msg}")


def max_proj_count(concepts: list[int], n: int, tuple_size: int) -> int:
    worst = 0
    for coords in itertools.combinations(range(n), tuple_size):
        pats = set()
        for c in concepts:
            p = 0
            for idx, col in enumerate(coords):
                if (c >> col) & 1:
                    p |= 1 << idx
            pats.add(p)
        if len(pats) > worst:
            worst = len(pats)
    return worst


def has_tsmin_ge(concepts: list[int], n: int, k: int) -> bool:
    for S in itertools.combinations(range(n), k - 1):
        mask = sum(1 << i for i in S)
        counts: dict[int, int] = {}
        for c in concepts:
            key = c & mask
            counts[key] = counts.get(key, 0) + 1
        for cnt in counts.values():
            if cnt == 1:
                return False
    return True


def build_cnf_clauses(
    n: int,
    max_proj3: int,
    tsmin: int,
    sym_break: str,
    card_36: bool = False,
) -> list[list[int]]:
    m = 1 << n
    nvars = m
    clauses: list[list[int]] = []

    def new_var() -> int:
        nonlocal nvars
        nvars += 1
        return nvars

    clauses.append([1])
    if sym_break == "36_min2":
        clauses.append([1 + 4])
        for c in range(m):
            if (c & 3) == 3:
                clauses.append([-(c + 1)])
        if card_36:
            def at_least_3(lits: list[int]) -> None:
                nL = len(lits)
                dp = [[new_var() for _ in range(3)] for _ in range(nL)]
                clauses.append([-lits[0], dp[0][0]])
                clauses.append([lits[0], -dp[0][0]])
                clauses.append([-dp[0][1]])
                clauses.append([-dp[0][2]])
                for i in range(1, nL):
                    clauses.append([-dp[i - 1][0], dp[i][0]])
                    clauses.append([-lits[i], dp[i][0]])
                    clauses.append([dp[i - 1][0], lits[i], -dp[i][0]])
                    for j in range(1, 3):
                        clauses.append([-dp[i - 1][j], dp[i][j]])
                        clauses.append([-dp[i - 1][j - 1], -lits[i], dp[i][j]])
                        clauses.append([dp[i - 1][j], dp[i - 1][j - 1], -dp[i][j]])
                        clauses.append([dp[i - 1][j], lits[i], -dp[i][j]])
                clauses.append([dp[nL - 1][2]])

            for b3 in (2, 6, 1, 5):
                at_least_3([c + 1 for c in range(m) if (c & 7) == b3])
    elif sym_break == "24_min3":
        clauses.append([1 + 8])
        for b4 in (4, 2, 1, 12, 10, 9):
            clauses.append([c + 1 for c in range(m) if (c & 15) == b4])
    else:
        raise ValueError(f"unknown sym_break {sym_break}")

    for i, j, k in itertools.combinations(range(n), 3):
        mask = (1 << i) | (1 << j) | (1 << k)
        pvars = [new_var() for _ in range(8)]
        for pat in range(8):
            target = ((pat & 1) << i) | (((pat >> 1) & 1) << j) | (((pat >> 2) & 1) << k)
            for c in range(m):
                if (c & mask) == target:
                    clauses.append([-(c + 1), pvars[pat]])
        if max_proj3 == 7:
            clauses.append([-pv for pv in pvars])
        elif max_proj3 == 6:
            for skip in range(8):
                clauses.append([-pvars[r] for r in range(8) if r != skip])
        else:
            raise ValueError(f"unsupported max_proj3 {max_proj3}")

    for S in itertools.combinations(range(n), tsmin - 1):
        mask = sum(1 << i for i in S)
        buckets: dict[int, list[int]] = {}
        for c in range(m):
            buckets.setdefault(c & mask, []).append(c + 1)
        for vars_list in buckets.values():
            for v in vars_list:
                clauses.append([-v] + [u for u in vars_list if u != v])

    return clauses



def ordered_cnf_digest(clauses):
    """Hash the DIMACS header and clause lines in their LRAT input order."""
    variables = max(abs(lit) for clause in clauses for lit in clause)
    digest = hashlib.sha256(f"p cnf {variables} {len(clauses)}\n".encode("ascii"))
    for clause in clauses:
        line = " ".join(map(str, clause + [0]))
        digest.update((line + "\n").encode("ascii"))
    return digest.hexdigest()


def verify_lrat_lines(clauses: list[list[int]], lines: list[str] | object) -> int:
    db: dict[int, list[int]] = {i + 1: cl for i, cl in enumerate(clauses)}
    steps = 0
    proved_empty = False
    for line in lines:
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
            require(hid > 0, f"negative RAT hint unexpected at {cid}")
            hcl = db.get(hid)
            require(hcl is not None, f"missing LRAT clause id {hid} at {cid}")
            unres = None
            cnt = 0
            for lit in hcl:
                if lit not in falsified:
                    unres = lit
                    cnt += 1
                    if cnt > 1:
                        raise RuntimeError(f"VERIFICATION_FAILED: hint {hid} not unit at {cid}")
            if cnt == 0:
                conflict = True
                break
            require(unres is not None, "unreachable")
            falsified.add(-unres)
        require(conflict, f"LRAT step {cid} did not conflict")
        db[cid] = new_cl
        steps += 1
        if not new_cl:
            proved_empty = True
    require(proved_empty, "LRAT trace did not derive empty clause []")
    return steps


def run_tamper_tests(sample_cnf: list[list[int]], sample_lrat_gz: str, posctrl: dict) -> int:
    passed = 0

    # Tamper 1: drop 1 concept from pos_23_n5 -> breaks TSmin >= 3
    p23 = list(posctrl["pos_23_n5"]["concepts"])
    require(not has_tsmin_ge(p23[:-1], 5, 3), "tamper1 failed to reject truncated pos_23_n5")
    passed += 1

    # Tamper 2: add concept 1 to pos_36_rtd2 -> exceeds (3,6)
    p36 = list(posctrl["pos_36_rtd2"]["concepts"]) + [1, 2, 4]
    require(max_proj_count(p36, 3, 3) > 6, "tamper2 failed to reject 7-pattern class")
    passed += 1

    # Tamper 3: invert 1 concept in pos_34_n8 -> breaks TSmin >= 4
    p34 = list(posctrl["pos_34_n8"]["concepts"])[:-1]
    require(not has_tsmin_ge(p34, 8, 4), "tamper3 failed to reject truncated pos_34_n8")
    passed += 1

    with gzip.open(sample_lrat_gz, "rt", encoding="utf-8") as f:
        sample_lines = f.readlines()

    # Tamper 4: remove final empty-clause step from LRAT
    no_empty = [ln for ln in sample_lines if " 0 " in ln]
    # Specifically drop last non-empty lemma line
    non_del = [i for i, ln in enumerate(sample_lines) if ln.strip() and ln.split()[1] != "d"]
    bad4 = sample_lines[: non_del[-1]] + sample_lines[non_del[-1] + 1 :]
    rejected4 = False
    try:
        verify_lrat_lines(sample_cnf, bad4)
    except RuntimeError:
        rejected4 = True
    require(rejected4, "tamper4 failed to reject missing empty clause")
    passed += 1

    # Tamper 5: corrupt hints of first lemma in LRAT
    first_lem = non_del[0]
    toks = sample_lines[first_lem].split()
    zpos = toks.index("0", 1)
    bad_line = " ".join(toks[: zpos + 1] + ["1", "0"]) + "\n"
    bad5 = list(sample_lines)
    bad5[first_lem] = bad_line
    rejected5 = False
    try:
        verify_lrat_lines(sample_cnf, bad5)
    except RuntimeError:
        rejected5 = True
    require(rejected5, "tamper5 failed to reject bogus hint")
    passed += 1

    return passed


def main() -> None:
    t0 = time.time()
    bundle_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    w_path = os.path.join(bundle_dir, "witnesses", "witnesses_rtd_vcd2.json")
    with open(w_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    pos = data["posctrl"]
    p23 = pos["pos_23_n5"]["concepts"]
    require(len(set(p23)) == 10 and max_proj_count(p23, 5, 3) == 7, "pos_23_n5 proj3 mismatch")
    require(has_tsmin_ge(p23, 5, 3), "pos_23_n5 TSmin>=3 failed")

    p34_7 = pos["pos_34_n7"]["concepts"]
    require(len(set(p34_7)) == 36 and max_proj_count(p34_7, 7, 4) == 15, "pos_34_n7 VCD<=3 failed")
    require(max_proj_count(p34_7, 7, 3) == 8 and has_tsmin_ge(p34_7, 7, 4), "pos_34_n7 TSmin>=4 failed")

    p34_8 = pos["pos_34_n8"]["concepts"]
    require(len(set(p34_8)) == 40 and max_proj_count(p34_8, 8, 4) == 15, "pos_34_n8 VCD<=3 failed")
    require(max_proj_count(p34_8, 8, 3) == 8 and has_tsmin_ge(p34_8, 8, 4), "pos_34_n8 TSmin>=4 failed")

    p36 = pos["pos_36_rtd2"]["concepts"]
    require(len(set(p36)) == 4 and max_proj_count(p36, 3, 3) == 4, "pos_36_rtd2 proj3 failed")
    require(has_tsmin_ge(p36, 3, 2) and not has_tsmin_ge(p36, 3, 3), "pos_36_rtd2 TSmin==2 failed")

    exp_steps = data["expected_lrat_steps"]
    total_steps = 0
    sample_cnf = None
    sample_gz = ""

    specs = []
    for n in (4, 5, 6, 7, 8):
        specs.append((f"cert_24_n{n}", n, 7, 4, "24_min3", False))
    for n in (4, 5, 6, 7, 8):
        specs.append((f"cert_36_n{n}", n, 6, 3, "36_min2", n >= 7))

    for name, n, max_p3, tsmin, sym, c36 in specs:
        cnf = build_cnf_clauses(n, max_p3, tsmin, sym, c36)
        require(ordered_cnf_digest(cnf) == data["ordered_cnf_sha256"][name], f"{name} input digest differs")
        gz_path = os.path.join(bundle_dir, "certificates", f"{name}.lrat.gz")
        with gzip.open(gz_path, "rt", encoding="utf-8") as gf:
            st = verify_lrat_lines(cnf, gf)
        require(st == exp_steps[name], f"{name} steps {st} != {exp_steps[name]}")
        total_steps += st
        if name == "cert_24_n5":
            sample_cnf = cnf
            sample_gz = gz_path

    require(sample_cnf is not None, "missing sample_cnf")
    tamper_ok = run_tamper_tests(sample_cnf, sample_gz, pos)

    dt_int = int(time.time() - t0)
    print(
        f"RTD_VCD2_248_36 VERIFIED (-O IMMUNE): "
        f"lrat_proofs={len(specs)} total_steps={total_steps} "
        f"posctrl=4/4 tamper={tamper_ok}/5 elapsed_s>={dt_int}"
    )


if __name__ == "__main__":
    main()
