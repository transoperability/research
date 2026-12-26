#!/usr/bin/env python3
"""
Standalone Zero-External-Solver Verifier for INFORMATICA_SHANNON_CAPACITY_20261201.
Run cleanly with: /usr/bin/python3 -I -B -O verification/verify_shannon_20261201.py
(Pure Python stdlib only; no asserts; exact arbitrary-precision integer comparisons.)
"""
import hashlib
import json
import pathlib
import re
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
from decimal import Decimal, getcontext

getcontext().prec = 80

HERE = pathlib.Path(__file__).resolve()
ROOT = HERE.parent.parent
WDIR = ROOT / "witnesses"
CDIR = (ROOT / "cnfs") if (ROOT / "cnfs").is_dir() else (ROOT / "raw")
LDIR = (ROOT / "lrat") if (ROOT / "lrat").is_dir() else (ROOT / "raw")

L2I = {"B": 0, "N": 1, "A": 2, "D": 3, "O": 4, "H": 5, "V": 6}
# Symmetric separation table from PortRealisation.lean (Letter.sep)
SEP_PAIRS = {
    (0, 4), (0, 5), (0, 6),
    (1, 2), (1, 3), (1, 4), (1, 5), (1, 6),
    (2, 1), (2, 3), (2, 5),
    (3, 1), (3, 2), (3, 6),
    (4, 0), (4, 1),
    (5, 0), (5, 1), (5, 2),
    (6, 0), (6, 1), (6, 3),
}


def fail(msg):
    sys.stderr.write(f"FAIL: {msg}\n")
    sys.exit(1)


def check_cond(cond, msg):
    if not cond:
        fail(msg)


def verify_cycle_4d_indep(n, pts, label):
    V = n ** 4
    check_cond(len(pts) == len(set(pts)), f"{label}: duplicate vertices")
    check_cond(all(0 <= u < V for u in pts), f"{label}: vertex out of range [0, {V})")
    inS = bytearray(V)
    for u in pts:
        inS[u] = 1
    n2 = n * n
    n3 = n2 * n
    for u in pts:
        c0 = u % n
        c1 = (u // n) % n
        c2 = (u // n2) % n
        c3 = u // n3
        for a in (-1, 0, 1):
            r0 = (c0 + a) % n
            for b in (-1, 0, 1):
                r1 = (c1 + b) % n
                for e in (-1, 0, 1):
                    r2 = (c2 + e) % n
                    for f in (-1, 0, 1):
                        if a == 0 and b == 0 and e == 0 and f == 0:
                            continue
                        w = r0 + n * r1 + n2 * r2 + n3 * ((c3 + f) % n)
                        if inS[w]:
                            fail(f"{label}: edge between {u} and {w}")
    return inS


def closed_nbrs_4d(n, u):
    n2 = n * n
    n3 = n2 * n
    c0 = u % n
    c1 = (u // n) % n
    c2 = (u // n2) % n
    c3 = u // n3
    res = []
    for a in (-1, 0, 1):
        r0 = (c0 + a) % n
        for b in (-1, 0, 1):
            r1 = (c1 + b) % n
            for e in (-1, 0, 1):
                r2 = (c2 + e) % n
                for f in (-1, 0, 1):
                    res.append(r0 + n * r1 + n2 * r2 + n3 * ((c3 + f) % n))
    return res


def verify_rich_port_system(wfile, expected_w0):
    data = json.loads((WDIR / wfile).read_text())
    n = data["n"]
    I = data["I"]
    X = data["X"]
    ports = data["ports"]
    inI = verify_cycle_4d_indep(n, I, f"C{n}^4 I")
    inX = verify_cycle_4d_indep(n, X, f"C{n}^4 X")

    # Verify ports: r in I, alt not in I, N[alt] & I == {r}, unique centers, H indep, V indep, hsep
    r_list = [p[0] for p in ports]
    alt_list = [p[1] for p in ports]
    check_cond(len(r_list) == len(set(r_list)), f"C{n}^4: duplicate port centers")
    check_cond(len(alt_list) == len(set(alt_list)), f"C{n}^4: duplicate port alts")

    PH = []
    PV = []
    for r, alt, sd in ports:
        check_cond(inI[r] == 1, f"C{n}^4: port center {r} not in I")
        check_cond(inI[alt] == 0, f"C{n}^4: port alt {alt} is in I")
        nbrs_alt = closed_nbrs_4d(n, alt)
        hits = [v for v in nbrs_alt if inI[v]]
        check_cond(hits == [r], f"C{n}^4: port ({r},{alt}) not private (hits={hits})")
        if sd:
            PH.append(alt)
            PV.append(r)
        else:
            PH.append(r)
            PV.append(alt)

    # Check PH and PV independence!
    verify_cycle_4d_indep(n, PH, f"C{n}^4 PH")
    verify_cycle_4d_indep(n, PV, f"C{n}^4 PV")

    # Check Xc(false), Xc(true), and hsep!
    V = n ** 4
    in_NH = bytearray(V)
    in_NV = bytearray(V)
    for u in PH:
        for v in closed_nbrs_4d(n, u):
            in_NH[v] = 1
    for u in PV:
        for v in closed_nbrs_4d(n, u):
            in_NV[v] = 1

    A_cnt = 0
    D_cnt = 0
    N_cnt = 0
    for x in X:
        hf = in_NH[x] == 1
        ht = in_NV[x] == 1
        check_cond(not (hf and ht), f"C{n}^4: X vertex {x} hits both PH and PV!")
        if hf:
            A_cnt += 1
        elif ht:
            D_cnt += 1
        else:
            N_cnt += 1

    d = len(ports)
    B_cnt = len(I) - d
    w0 = [B_cnt, N_cnt, A_cnt, D_cnt, d, d, d]
    check_cond(w0 == expected_w0, f"C{n}^4: w0={w0} != expected {expected_w0}")
    return w0


def parse_subst_tables():
    sub_txt = (WDIR / "Substitutions_bpz.lean.txt").read_text()
    term_txt = (WDIR / "TerminalCodes_bpz.lean.txt").read_text()
    S_all = {}
    for name in ["S2a", "S2b", "S3a", "S3b", "S3c", "S3d", "S3e", "S3f", "S3g", "S3h"]:
        arity = int(name[1])
        tag = "T" + name[1:]
        m = re.search(rf"def {tag}\s*:[^\n]*\n(.*?)(?=\ndef S{name[1:]}|\n/-- `{tag}`)", sub_txt, re.S)
        check_cond(m is not None, f"Could not parse {tag}")
        res = [[] for _ in range(7)]
        cur = None
        for line in m.group(1).splitlines():
            mm = re.match(r"\s*\|\s*\.?([A-Z])\s*=>\s*(.*)", line)
            if mm:
                cur = L2I[mm.group(1)]
                rest = mm.group(2)
            else:
                rest = line
            if cur is not None:
                for w in re.findall(r"!\[([^\]]+)\]", rest):
                    res[cur].append(tuple(L2I[x.strip().lstrip(".")] for x in w.split(",")))
        # Verify substitution admissibility under SEP_PAIRS!
        # 1. Each letter image F_a is an independent set under strong product of sep
        for a in range(7):
            words = res[a]
            check_cond(len(words) == len(set(words)), f"{name}[{a}] duplicate word")
            for i in range(len(words)):
                for j in range(i + 1, len(words)):
                    w1, w2 = words[i], words[j]
                    sep_ok = any((w1[t], w2[t]) in SEP_PAIRS for t in range(arity))
                    check_cond(sep_ok, f"{name}[{a}] internal conflict {w1} vs {w2}")
        # 2. If (a, b) in SEP_PAIRS, every word in F_a separates from every word in F_b
        for a, b in SEP_PAIRS:
            for w1 in res[a]:
                for w2 in res[b]:
                    sep_ok = any((w1[t], w2[t]) in SEP_PAIRS for t in range(arity))
                    check_cond(sep_ok, f"{name} cross conflict ({a},{b}) {w1} vs {w2}")
        S_all[name] = (arity, res)

    K_all = {}
    for name in ["K3a", "K4a", "K4b"]:
        tag = "C" + name[1:]
        m = re.search(rf"def {tag}\s*:[^=]*:=\s*\{{([^}}]+)\}}", term_txt, re.S)
        check_cond(m is not None, f"Could not parse {tag}")
        words = [tuple(L2I[x.strip().lstrip(".")] for x in w.split(",")) for w in re.findall(r"!\[([^\]]+)\]", m.group(1))]
        ka = len(words[0])
        check_cond(len(words) == len(set(words)), f"{name} duplicate word")
        for i in range(len(words)):
            for j in range(i + 1, len(words)):
                w1, w2 = words[i], words[j]
                sep_ok = any((w1[t], w2[t]) in SEP_PAIRS for t in range(ka))
                check_cond(sep_ok, f"{name} conflict {w1} vs {w2}")
        K_all[name] = words
    return S_all, K_all


def replay_dag(dag_file, S_all, K_all, w0, bpz_num, bpz_den):
    d = json.loads((WDIR / dag_file).read_text())
    check_cond(d["w0"] == w0, f"{dag_file}: w0 mismatch")
    memo = {}
    nodes_map = {nid: (exp, rec) for nid, exp, rec in d["nodes"]}

    def eval_node(nid):
        if nid in memo:
            return memo[nid]
        exp, rec = nodes_map[nid]
        if rec[0] == "leaf":
            if rec[1]:
                val = [w0[0], w0[1], w0[3], w0[2], w0[4], w0[6], w0[5]]
            else:
                val = list(w0)
            check_cond(exp == 1, f"{dag_file}: leaf exp != 1")
        elif rec[0] == "sub":
            sn, ch = rec[1], rec[2]
            ar, tbl = S_all[sn]
            check_cond(len(ch) == ar, f"{dag_file}: arity mismatch")
            ch_vals = [eval_node(c) for c in ch]
            check_cond(exp == sum(nodes_map[c][0] for c in ch), f"{dag_file}: exp mismatch")
            val = [0] * 7
            if ar == 2:
                v0, v1 = ch_vals
                for k in range(7):
                    s = 0
                    for a, b in tbl[k]:
                        s += v0[a] * v1[b]
                    val[k] = s
            else:
                v0, v1, v2 = ch_vals
                for k in range(7):
                    s = 0
                    for a, b, c in tbl[k]:
                        s += v0[a] * v1[b] * v2[c]
                    val[k] = s
        else:
            fail(f"{dag_file}: unknown rec {rec}")
        memo[nid] = val
        return val

    top_id = d["top_id"]
    top_v = eval_node(top_id)
    kt = K_all[d["K"]]
    ka = len(kt[0])
    M = 0
    if ka == 3:
        for a, b, c in kt:
            M += top_v[a] * top_v[b] * top_v[c]
    else:
        for a, b, c, dd in kt:
            M += top_v[a] * top_v[b] * top_v[c] * top_v[dd]
    E = d["dims"] * nodes_map[top_id][0] * ka
    check_cond(E == d["E"], f"{dag_file}: E mismatch")
    check_cond(str(M) == d["M_str"], f"{dag_file}: M mismatch")
    # Exact arbitrary-precision integer proof: M * bpz_den^E > bpz_num^E !
    lhs = M * (bpz_den ** E)
    rhs = bpz_num ** E
    check_cond(lhs > rhs, f"{dag_file}: integer inequality failed against {bpz_num}/{bpz_den}")
    exact_root = (Decimal(M).ln() / Decimal(E)).exp()
    return E, len(str(M)), str(exact_root)[:18]


def load_cnf(cnf_path):
    clauses = []
    for raw in pathlib.Path(cnf_path).read_text().splitlines():
        s = raw.strip()
        if not s or s[0] in ("c", "p"):
            continue
        lits = [int(x) for x in s.split() if int(x) != 0]
        clauses.append(lits)
    return clauses


def replay_lrat(cnf_path, lrat_path):
    orig = load_cnf(cnf_path)
    active = {i + 1: cl for i, cl in enumerate(orig)}
    derived_empty = False
    for raw in pathlib.Path(lrat_path).read_text().splitlines():
        s = raw.strip()
        if not s or s[0] == "c":
            continue
        toks = s.split()
        step_id = int(toks[0])
        if toks[1] == "d":
            for tok in toks[2:]:
                cid = int(tok)
                if cid == 0:
                    break
                active.pop(cid, None)
            continue
        nums = [int(x) for x in toks[1:]]
        z1 = nums.index(0)
        new_clause = nums[:z1]
        z2 = nums.index(0, z1 + 1)
        hints = nums[z1 + 1 : z2]
        assign = {}
        for l in new_clause:
            assign[l] = False
            assign[-l] = True
        check_cond(all(h > 0 for h in hints), f"{lrat_path.name} step {step_id}: negative hints unexpected")
        conflict = False
        for hid in hints:
            cl = active[hid]
            sat = False
            undef = []
            for l in cl:
                v = assign.get(l)
                if v is True:
                    sat = True
                    break
                if v is None:
                    undef.append(l)
            if sat:
                continue
            if not undef:
                conflict = True
                break
            check_cond(len(undef) == 1, f"{lrat_path.name} step {step_id}: hint {hid} not unit")
            u = undef[0]
            assign[u] = True
            assign[-u] = False
        check_cond(conflict, f"{lrat_path.name} step {step_id}: RUP failed")
        active[step_id] = new_clause
        if not new_clause:
            derived_empty = True
            break
    check_cond(derived_empty, f"{lrat_path.name}: no empty clause")


def main():
    w15 = verify_rich_port_system("c15_4_witness.json", [2839, 2833, 6, 3, 3, 3, 3])
    w19 = verify_rich_port_system("c19_4_witness.json", [7664, 7661, 3, 2, 2, 2, 2])
    w23 = verify_rich_port_system("c23_4_witness.json", [16451, 16282, 74, 145, 50, 50, 50])

    # Also check BPZ C23 witness difference for provenance
    d23 = json.loads((WDIR / "c23_4_witness.json").read_text())
    check_cond(len(d23["X"]) == len(d23["X_bpz"]) == 16501, "C23 X size mismatch")
    check_cond(d23["X"] != d23["X_bpz"], "C23 X equals BPZ X")

    S_all, K_all = parse_subst_tables()
    # Live BPZ targets (from CapCertC*.lean, checked against Lean literals):
    # C15: 7.301628695930103 < 7301628695930104 / 10^15
    # C19: 9.357200030000796 < 9357200030000797 / 10^15
    # C23: 11.334557922754518 < 11334557922754519 / 10^15
    e15, md15, r15 = replay_dag("dag_C15.json", S_all, K_all, w15, 7301628695930104, 10 ** 15)
    e19, md19, r19 = replay_dag("dag_C19.json", S_all, K_all, w19, 9357200030000797, 10 ** 15)
    e23, md23, r23 = replay_dag("dag_C23.json", S_all, K_all, w23, 11334557922754519, 10 ** 15)

    replay_lrat(CDIR / "c5_2_ge6.cnf", LDIR / "c5_2_ge6.lrat")
    replay_lrat(CDIR / "c7_2_ge11.cnf", LDIR / "c7_2_ge11.lrat")

    print(
        f"INFORMATICA_SHANNON_CAPACITY_PASS "
        f"c15={r15}@{e15} c19={r19}@{e19} c23={r23}@{e23} "
        f"witness_systems=3/3 lrat_replays=2/2"
    )


if __name__ == "__main__":
    main()
