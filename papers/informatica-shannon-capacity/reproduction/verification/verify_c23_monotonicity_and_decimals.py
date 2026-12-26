"""Pure-integer verifier for C23 monotonicity, increment propagation, and 16-decimal integer brackets."""

import json
import pathlib
import re
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

ROOT = pathlib.Path(__file__).resolve().parents[1]
WDIR = ROOT.joinpath("witnesses")
LETTERS = "BNADOHV"
L2I = {ch: idx for idx, ch in enumerate(LETTERS)}


def require(cond, msg):
    if not cond:
        raise ValueError(msg)


def parse_tables():
    sub_txt = WDIR.joinpath("Substitutions_bpz.lean.txt").read_text(encoding="utf-8")
    term_txt = WDIR.joinpath("TerminalCodes_bpz.lean.txt").read_text(encoding="utf-8")
    subst = {}
    for name in ("S2a", "S3a", "S3h"):
        tag = "T" + name[1:]
        m = re.search(rf"def {tag}\s*:[^\n]*\n(.*?)(?=\ndef S{name[1:]}|\n/-- `{tag}`)", sub_txt, re.S)
        require(m is not None, f"Could not parse {tag}")
        rows = [[] for _ in range(7)]
        cur = None
        for line in m.group(1).splitlines():
            mm = re.match(r"\s*\|\s*\.?([A-Z])\s*=>\s*(.*)", line)
            if mm:
                cur = L2I[mm.group(1)]
                rest = mm.group(2)
            else:
                rest = line
            if cur is not None:
                for word in re.findall(r"!\[([^\]]+)\]", rest):
                    rows[cur].append(tuple(L2I[x.strip().lstrip(".")] for x in word.split(",")))
        subst[name] = rows
    m = re.search(r"def C4a\s*:[^=]*:=\s*\{([^}]+)\}", term_txt, re.S)
    require(m is not None, "Could not parse C4a")
    k4a = [tuple(L2I[x.strip().lstrip(".")] for x in w.split(",")) for w in re.findall(r"!\[([^\]]+)\]", m.group(1))]
    return subst, k4a


def eval_c23_dag(dag, subst, k4a, w0):
    memo = {}
    for nid, _exp, rec in dag["nodes"]:
        if rec[0] == "leaf":
            memo[nid] = list(w0)
        elif rec[0] == "sub":
            sn, ch = rec[1], rec[2]
            tbl = subst[sn]
            ch_vals = [memo[c] for c in ch]
            val = [0] * 7
            for k in range(7):
                s = 0
                for tup in tbl[k]:
                    prod = 1
                    for pos, letter_idx in enumerate(tup):
                        prod = prod * ch_vals[pos][letter_idx]
                    s = s + prod
                val[k] = s
            memo[nid] = val
        else:
            raise ValueError(f"Unknown node record: {rec}")
    top_v = memo[dag["top_id"]]
    total = 0
    for a, b, c, d in k4a:
        total = total + top_v[a] * top_v[b] * top_v[c] * top_v[d]
    return memo, total


def check_nonnegative_polynomials(subst, k4a):
    # Every substitution row and K4a is a sum of monomials with unit (+1) coefficients.
    for name, rows in subst.items():
        require(len(rows) == 7, f"{name}: expected 7 rows")
        for idx, row in enumerate(rows):
            require(all(len(w) in (2, 3) for w in row), f"{name}[{idx}]: invalid word arity")
    # Count N-containing monomials in S3a, S2a, S3h, K4a
    n_idx = L2I["N"]
    s3a_n = [sum(1 for w in row if n_idx in w) for row in subst["S3a"]]
    s2a_n = [sum(1 for w in row if n_idx in w) for row in subst["S2a"]]
    s3h_n = [sum(1 for w in row if n_idx in w) for row in subst["S3h"]]
    k4a_n = sum(1 for w in k4a if n_idx in w)
    require(s3a_n == [8, 13, 3, 3, 0, 3, 3], f"Unexpected S3a N-monomial counts: {s3a_n}")
    require(s2a_n == [0, 1, 2, 2, 2, 2, 2], f"Unexpected S2a N-monomial counts: {s2a_n}")
    require(s3h_n == [8, 6, 2, 2, 0, 3, 3], f"Unexpected S3h N-monomial counts: {s3h_n}")
    require(k4a_n == 24, f"Unexpected K4a N-monomial count: {k4a_n}")
    return s3a_n, s2a_n, s3h_n, k4a_n


def verify_c23_monotonicity(subst, k4a):
    dag = json.loads(WDIR.joinpath("dag_C23.json").read_text(encoding="utf-8"))
    w_coset = [16451, 16279, 76, 146, 50, 50, 50]
    w_pure = [16451, 16282, 76, 146, 50, 50, 50]
    w_repl = [16451, 16282, 74, 145, 50, 50, 50]
    require(dag["w0"] == w_repl, "dag_C23.json w0 mismatch")

    m_coset, total_coset = eval_c23_dag(dag, subst, k4a, w_coset)
    m_pure, total_pure = eval_c23_dag(dag, subst, k4a, w_pure)
    m_repl, total_repl = eval_c23_dag(dag, subst, k4a, w_repl)

    require(str(total_repl) == dag["M_str"], "C23 replacement M_str mismatch")
    require(total_pure > total_repl > total_coset, "Expected M_pure > M_repl > M_coset")

    # Verify coordinatewise nondecreasing monotonicity for pure +3 in N across every node
    for nid, _exp, _rec in dag["nodes"]:
        vc = m_coset[nid]
        vp = m_pure[nid]
        require(all(vp[i] >= vc[i] for i in range(7)), f"Node {nid}: pure monotonicity violated")
        if nid == 2:
            # First S3a step: O has 0 N-terms so delta O == 0, all other 6 > 0
            require(vp[L2I["O"]] == vc[L2I["O"]], "Node 2: expected delta O == 0")
            require(all(vp[i] > vc[i] for i in range(7) if i != L2I["O"]), "Node 2: expected strict increase except O")
        elif nid in (3, 4, 5, 6, 7):
            require(all(vp[i] > vc[i] for i in range(7)), f"Node {nid}: expected strict increase in all 7 coordinates")
        elif nid == 8:
            # Top S3h step: O-row is empty (0), all other 6 > 0
            require(vp[L2I["O"]] == 0 and vc[L2I["O"]] == 0, "Node 8: expected O == 0")
            require(all(vp[i] > vc[i] for i in range(7) if i != L2I["O"]), "Node 8: expected strict increase except O")

    # Verify actual replacement signs at top node (nid=8): B and D are negative, O is 0, N,A,H,V are positive
    top_c = m_coset[8]
    top_r = m_repl[8]
    for ch in ("B", "D"):
        require(top_r[L2I[ch]] < top_c[L2I[ch]], f"Node 8: expected delta {ch} < 0 under (-2,-1) in (A,D)")
    require(top_r[L2I["O"]] == 0 and top_c[L2I["O"]] == 0, "Node 8: expected O == 0")
    for ch in ("N", "A", "H", "V"):
        require(top_r[L2I[ch]] > top_c[L2I[ch]], f"Node 8: expected delta {ch} > 0")

    return total_coset, total_repl, total_pure


def verify_exact_16_decimal_brackets():
    cases = (
        ("C15", "dag_C15.json", 3952, 73016321229901536, 7301628695930103),
        ("C19", "dag_C19.json", 15664, 93572026638546072, 9357200030000796),
        ("C23", "dag_C23.json", 3040, 113345658842713553, 11334557922754518),
    )
    results = []
    for label, fname, exp_e, q_num, bpz_num in cases:
        d = json.loads(WDIR.joinpath(fname).read_text(encoding="utf-8"))
        require(d["E"] == exp_e, f"{label}: exponent mismatch")
        m_val = int(d["M_str"])
        lhs_16 = m_val * (10 ** (16 * exp_e))
        lo_16 = q_num ** exp_e
        hi_16 = (q_num + 1) ** exp_e
        require(lo_16 < lhs_16, f"{label}: lower 16-decimal bracket failed")
        require(lhs_16 < hi_16, f"{label}: upper 16-decimal bracket failed")
        lhs_15 = m_val * (10 ** (15 * exp_e))
        bpz_next = (bpz_num + 1) ** exp_e
        require(lhs_15 > bpz_next, f"{label}: improvement over BPZ 15-decimal benchmark failed")
        results.append(f"{label}:E={exp_e}:16dec_bracket=PASS")
    return results


def main():
    subst, k4a = parse_tables()
    s3a_n, s2a_n, s3h_n, k4a_n = check_nonnegative_polynomials(subst, k4a)
    total_coset, total_repl, total_pure = verify_c23_monotonicity(subst, k4a)
    bracket_results = verify_exact_16_decimal_brackets()
    require(total_repl > total_coset and total_pure > total_repl, "Ordering check failed")
    print(
        "C23_MONOTONICITY_AND_DECIMALS_PASS "
        + f"S3a_N={s3a_n} S2a_N={s2a_n} S3h_N={s3h_n} K4a_N={k4a_n} "
        + " ".join(bracket_results)
    )


if __name__ == "__main__":
    main()
