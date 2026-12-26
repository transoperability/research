#!/usr/bin/env python3
"""Independent stdlib-only (-O immune, pure-computation) verifier for:
1) Monotone submodular EF1+PO counterexamples at m=6,7,8 across all 2^m subsets,
2) Exact R>=0 unbounded Farkas dual certificates and CNF consistency for all 13 refutations.
"""

from fractions import Fraction
import itertools
import json
from pathlib import Path
import sys


EXPECTED_WITNESSES = {
    "m6_123_po_min": ((1, 2, 3), False),
    "m6_222_po_min": ((2, 2, 2), False),
    "m7_34_po_min": ((3, 4), False),
    "m8_35_weak_pareto_example": ((3, 5), True),
}

EXPECTED_SYSTEMS = {
    "m4_general_po": ((1, 1, 1, 1), False),
    "m4_13_po": ((1, 3), False),
    "m4_22_po": ((2, 2), False),
    "m5_14_po": ((1, 4), False),
    "m5_23_po": ((2, 3), False),
    "m6_15_po": ((1, 5), False),
    "m6_24_po": ((2, 4), False),
    "m6_33_po": ((3, 3), False),
    "m7_16_po": ((1, 6), False),
    "m7_25_po": ((2, 5), False),
    "m7_16_wpo": ((1, 6), True),
    "m7_25_wpo": ((2, 5), True),
    "m7_34_wpo": ((3, 4), True),
}


def fail(msg):
    """Exit with status 1 regardless of -O."""
    print("VERIFICATION_FAIL: " + msg, file=sys.stderr)
    sys.exit(1)


def parse_args(argv):
    if len(argv) == 1:
        return 0
    if argv[1] == "--negative" and len(argv) == 2:
        return 1
    if argv[1] == "--mutate" and len(argv) == 3 and argv[2] in ("1", "2"):
        return int(argv[2])
    print("usage: verify_submod_ef1_po.py [--negative | --mutate 1|2]", file=sys.stderr)
    sys.exit(2)


def eval_grid(grid_str_dict, dims, mask):
    tup = []
    offset = 0
    for d in dims:
        cnt = 0
        for b in range(d):
            if (mask >> (offset + b)) & 1:
                cnt += 1
        tup.append(cnt)
        offset += d
    return grid_str_dict[str(tup)]


def verify_raw_witness(name, rec, require_fail=True):
    dims = rec["dims"]
    weak_po = rec["weak_po"]
    m = sum(dims)
    N = 1 << m
    full = N - 1
    u = {k: int(v) for k, v in rec["u"].items()}
    w = {k: int(v) for k, v in rec["w"].items()}

    v1 = [eval_grid(u, dims, s) for s in range(N)]
    v2 = [eval_grid(w, dims, s) for s in range(N)]
    if v1[0] != 0 or v2[0] != 0:
        fail(f"{name}: non-zero empty set")

    for s in range(N):
        for t in range(N):
            if (s & t) == s:
                if v1[s] > v1[t] or v2[s] > v2[t]:
                    fail(f"{name}: monotonicity violation {s} <= {t}")
            if v1[s] + v1[t] < v1[s | t] + v1[s & t]:
                fail(f"{name}: v1 submodularity violation ({s}, {t})")
            if v2[s] + v2[t] < v2[s | t] + v2[s & t]:
                fail(f"{name}: v2 submodularity violation ({s}, {t})")

    ef1_cnt = 0
    surviving = 0
    for s in range(N):
        t = full ^ s
        ok1 = (t == 0) or any(v1[s] >= v1[t ^ (1 << g)] for g in range(m) if (t >> g) & 1)
        ok2 = (s == 0) or any(v2[t] >= v2[s ^ (1 << h)] for h in range(m) if (s >> h) & 1)
        if not (ok1 and ok2):
            continue
        ef1_cnt += 1
        dominated = False
        for b in range(N):
            tb = full ^ b
            if weak_po:
                if v1[b] > v1[s] and v2[tb] > v2[t]:
                    dominated = True
                    break
            else:
                if v1[b] >= v1[s] and v2[tb] >= v2[t] and (v1[b] > v1[s] or v2[tb] > v2[t]):
                    dominated = True
                    break
        if not dominated:
            surviving += 1

    if require_fail and surviving != 0:
        fail(f"{name}: expected 0 surviving EF1+{'wPO' if weak_po else 'PO'}, got {surviving}")
    return ef1_cnt, surviving


def build_base_system(dims, weak_po):
    ranges = [range(d + 1) for d in dims]
    pts = list(itertools.product(*ranges))
    idx = {p: i for i, p in enumerate(pts)}
    k = len(dims)
    N = len(pts)
    zero = (0,) * k
    top = tuple(dims)
    nu = N - 1

    def uid(p):
        return None if p == zero else idx[p] - 1

    def wid(p):
        return None if p == zero else nu + idx[p] - 1

    nvars = 2 * nu
    base_A, base_b = [], []

    def add_le(terms, rhs):
        row = [0] * nvars
        for vid, c in terms:
            if vid is not None:
                row[vid] += c
        base_A.append(row)
        base_b.append(int(rhs))

    for p in pts:
        for i in range(k):
            if p[i] < dims[i]:
                pi = list(p); pi[i] += 1; pi = tuple(pi)
                add_le([(uid(p), 1), (uid(pi), -1)], 0)
                add_le([(wid(p), 1), (wid(pi), -1)], 0)
                for j in range(i, k):
                    if (j == i and p[i] + 2 <= dims[i]) or (j != i and p[j] < dims[j]):
                        pj = list(p); pj[j] += 1; pj = tuple(pj)
                        pij = list(pi); pij[j] += 1; pij = tuple(pij)
                        add_le([(uid(pij), 1), (uid(p), 1), (uid(pi), -1), (uid(pj), -1)], 0)
                        add_le([(wid(pij), 1), (wid(p), 1), (wid(pi), -1), (wid(pj), -1)], 0)

    nxt = 1
    e1 = {p: nxt + i for i, p in enumerate(pts)}; nxt += N
    e2 = {p: nxt + i for i, p in enumerate(pts)}; nxt += N
    d = {(p, bb): (nxt + i * N + j) for i, p in enumerate(pts) for j, bb in enumerate(pts) if p != bb}
    nxt += N * N
    n_bvars = nxt - 1

    clauses = [[-e1[top]], [-e2[zero]]]
    for p in pts:
        for i in range(k):
            if p[i] < dims[i]:
                pi = list(p); pi[i] += 1; pi = tuple(pi)
                if pi != top:
                    clauses.append([-e1[pi], e1[p]])
                if p != zero:
                    clauses.append([-e2[p], e2[pi]])
        doms = []
        for bb in pts:
            if bb == p:
                continue
            v = d[(p, bb)]
            doms.append(v)
            clauses.append([-v, e1[bb], e2[bb]])
        clauses.append([e1[p], e2[p]] + doms)

    lit_rows = {}
    for p in pts:
        q = tuple(dims[i] - p[i] for i in range(k))
        rows1 = []
        for i in range(k):
            if q[i] > 0:
                qm = list(q); qm[i] -= 1
                row = [0] * nvars
                if uid(p) is not None: row[uid(p)] += 1
                if uid(tuple(qm)) is not None: row[uid(tuple(qm))] -= 1
                rows1.append((row, -1))
        lit_rows[e1[p]] = rows1

        rows2 = []
        for i in range(k):
            if p[i] > 0:
                pm = list(p); pm[i] -= 1
                row = [0] * nvars
                if wid(q) is not None: row[wid(q)] += 1
                if wid(tuple(pm)) is not None: row[wid(tuple(pm))] -= 1
                rows2.append((row, -1))
        lit_rows[e2[p]] = rows2

        for bb in pts:
            if bb == p:
                continue
            qb = tuple(dims[i] - bb[i] for i in range(k))
            r_dom = []
            if weak_po:
                r1 = [0] * nvars
                if uid(p) is not None: r1[uid(p)] += 1
                if uid(bb) is not None: r1[uid(bb)] -= 1
                r_dom.append((r1, -1))
                r2 = [0] * nvars
                if wid(q) is not None: r2[wid(q)] += 1
                if wid(qb) is not None: r2[wid(qb)] -= 1
                r_dom.append((r2, -1))
            else:
                r1 = [0] * nvars
                if uid(p) is not None: r1[uid(p)] += 1
                if uid(bb) is not None: r1[uid(bb)] -= 1
                r_dom.append((r1, 0))
                r2 = [0] * nvars
                if wid(q) is not None: r2[wid(q)] += 1
                if wid(qb) is not None: r2[wid(qb)] -= 1
                r_dom.append((r2, 0))
                r3 = [0] * nvars
                if uid(p) is not None: r3[uid(p)] += 1
                if wid(q) is not None: r3[wid(q)] += 1
                if uid(bb) is not None: r3[uid(bb)] -= 1
                if wid(qb) is not None: r3[wid(qb)] -= 1
                r_dom.append((r3, -1))
            lit_rows[d[(p, bb)]] = r_dom

    return nvars, base_A, base_b, n_bvars, clauses, lit_rows


def verify_farkas_refutation(here, rec, mutate_farkas=False):
    here_path = Path(here)
    name = rec["name"]
    dims = tuple(rec["dims"])
    weak_po = rec["weak_po"]
    nvars, base_A, base_b, n_bvars, base_clauses, lit_rows = build_base_system(dims, weak_po)

    expected_clauses = list(base_clauses)
    for c_idx, conf in enumerate(rec["conflicts"]):
        kept = conf["kept_lits"]
        if conf["clause"] != [-l for l in kept]:
            fail(f"{name}: clause mismatch")
        expected_clauses.append(conf["clause"])

        A_min = list(base_A)
        b_min = list(base_b)
        for l in kept:
            if l not in lit_rows:
                fail(f"{name}: invalid literal {l}")
            for r, bv in lit_rows[l]:
                A_min.append(r)
                b_min.append(bv)

        col_sums = [Fraction(0)] * nvars
        rhs_sum = Fraction(0)
        for m_idx, (row_idx, y_str) in enumerate(conf["farkas"]):
            y = Fraction(y_str)
            if mutate_farkas and c_idx == 0 and m_idx == 0:
                y = -y
            if y <= 0:
                fail(f"{name}: non-positive Farkas multiplier {y}")
            row = A_min[row_idx]
            for j in range(nvars):
                if row[j]:
                    col_sums[j] += y * row[j]
            if b_min[row_idx]:
                rhs_sum += y * b_min[row_idx]
        if any(c < 0 for c in col_sums) or rhs_sum >= 0:
            fail(f"{name}: exact Fraction Farkas check failed")

    # Verify CNF file clause-by-clause and terminator agreement
    cnf_name = Path(rec["cnf"]).name
    cnf_candidates = [
        here_path / rec["cnf"],
        here_path / "certificates" / cnf_name,
        here_path.parent / "certificates" / cnf_name,
    ]
    cnf_path = None
    for cand in cnf_candidates:
        if cand.exists():
            cnf_path = cand
            break
    if cnf_path is None:
        fail(f"{name}: missing CNF file {rec['cnf']}")

    lines = [
        ln.strip()
        for ln in cnf_path.read_text(encoding="utf-8").splitlines()
        if ln.strip() and not ln.lstrip().startswith("c")
    ]
    header = lines[0].split()
    if header != ["p", "cnf", str(n_bvars), str(len(expected_clauses))]:
        fail(f"{name}: CNF header mismatch {header}")
    parsed = []
    for ln in lines[1:]:
        toks = ln.split()
        if not toks or toks[-1] != "0":
            fail(f"{name}: CNF clause missing 0 terminator: {ln}")
        parsed.append([int(x, 10) for x in toks[:-1]])
    if parsed != expected_clauses:
        fail(f"{name}: CNF clause mismatch")
    return len(rec["conflicts"])


def main():
    mutate_id = parse_args(sys.argv)
    here = Path(__file__).resolve().parent
    w_path = here / "submod_witnesses.json"
    if not w_path.exists():
        w_path = here.parent / "witnesses" / "submod_witnesses.json"
    f_path = here / "submod_farkas_certs.json"
    wits = json.loads(w_path.read_text(encoding="utf-8"))
    fark = json.loads(f_path.read_text(encoding="utf-8"))

    if set(wits.keys()) != set(EXPECTED_WITNESSES.keys()):
        fail(f"witness set mismatch: {sorted(wits.keys())}")

    res_w = {}
    for nm, (exp_dims, exp_wpo) in EXPECTED_WITNESSES.items():
        rec = dict(wits[nm])
        if tuple(rec["dims"]) != exp_dims or rec["weak_po"] is not exp_wpo:
            fail(f"{nm}: witness metadata mismatch")
        if mutate_id == 1 and nm == "m6_123_po_min":
            rec = dict(rec, weak_po=True)
        ef1, _ = verify_raw_witness(nm, rec, require_fail=True)
        res_w[nm] = ef1

    if res_w["m6_123_po_min"] != 23:
        fail(f"m6_123_po_min expected 23 EF1 splits, got {res_w['m6_123_po_min']}")

    # Built-in wPO control: m6_123_po_min under weak_po=True has exactly 17 surviving EF1+wPO splits
    tamper_rec = dict(wits["m6_123_po_min"], weak_po=True)
    _, surv_wpo = verify_raw_witness("m6_123_as_wpo_ctrl", tamper_rec, require_fail=False)
    if surv_wpo != 17:
        fail(f"m6_123_as_wpo_ctrl expected 17 surviving EF1+wPO splits, got {surv_wpo}")

    refs = fark["refutations"]
    seen_systems = {}
    total_conf = 0
    for idx_r, rec in enumerate(refs):
        nm = rec["name"]
        if nm in seen_systems:
            fail(f"duplicate refutation system: {nm}")
        seen_systems[nm] = (tuple(rec["dims"]), rec["weak_po"])
        total_conf += verify_farkas_refutation(
            here, rec, mutate_farkas=(mutate_id == 2 and idx_r == 0)
        )

    if seen_systems != EXPECTED_SYSTEMS:
        fail("refutation system identity set mismatch")
    if total_conf != 2064:
        fail(f"expected 2064 exact Farkas duals, got {total_conf}")

    print(
        f"ALL SUBMODULAR EF1+PO CHECKS PASSED (-O IMMUNE): "
        f"witnesses=4/4(m6_123_EF1={res_w['m6_123_po_min']},surv_under_wPO={surv_wpo}) "
        f"farkas_refutations={len(refs)}/13 total_exact_duals={total_conf}"
    )


if __name__ == "__main__":
    main()
