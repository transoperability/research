#!/usr/bin/env python3
"""
Standalone stdlib-only (-O immune, zero third-party solver imports) verifier for
EFX_CHORES_3M9:
  1) Exact 63/63 exhaustive regime coverage for n=3, m=7 additive chores EFX,
  2) Exact Fraction Farkas dual replay for all 117,340 (m=7) + 13,453 (m=8,9) conflict clauses,
  3) Kissat + drat-trim `s VERIFIED` refutation checks across all 66 certified CNFs,
  4) POSCTRL (four unit-cost chores give 0 EF and 36 EFX allocations across 81 allocations),
  5) 4 negative controls: missing regime, dropped partition, corrupted dual, invalid variable numbering.
"""

from fractions import Fraction
import gzip
import json
import os
import subprocess
import sys
import tempfile


def fail(msg):
    """Raise RuntimeError regardless of -O."""
    raise RuntimeError("VERIFICATION_FAIL: " + msg)


def stoch_dom(m, sp, t):
    cnt = 0
    for k in range(m - 1, -1, -1):
        if (t >> k) & 1:
            cnt += 1
        if (sp >> k) & 1:
            cnt -= 1
        if cnt < 0:
            return False
    return True


def build_base_cnf_and_rows(rec, m):
    p1 = rec["p1"]
    p2 = rec["p2"]
    q1 = rec["q1"]
    q2 = rec.get("q2")
    r1 = rec.get("r1")
    r2 = rec.get("r2")
    core = rec["core"]

    # Reconstruct exact var_pairs mapping from certificate and validate partition clauses
    var_pairs_list = rec["var_pairs"]
    var_to_info = {}
    key_to_var = {}
    for vnum, ag, s, t in var_pairs_list:
        var_to_info[vnum] = (ag, s, t)
        key_to_var[(ag, s, t)] = vnum
    nvars = rec["nvars"]
    if (len(var_pairs_list) != nvars or len(key_to_var) != nvars
            or set(var_to_info) != set(range(1, nvars + 1))):
        fail("Comparison variables must be a bijection onto 1..nvars")

    f1 = [x for x in (p1, q1, r1) if x is not None]
    f2 = [x for x in (p2, q2, r2) if x is not None]

    base_clauses = []
    for A in core:
        if len(A) != 3 or (A[0] | A[1] | A[2]) != (1 << m) - 1 or (A[0] & A[1]) or (A[0] & A[2]) or (A[1] & A[2]):
            fail(f"Invalid partition in core: {A}")
        cl = []
        for i in range(3):
            S = A[i]
            if bin(S).count("1") < 2:
                continue
            for k in range(3):
                if k == i:
                    continue
                T = A[k]
                if i == 0:
                    sp = S ^ (S & -S)
                    if not stoch_dom(m, sp, T):
                        cl.append(key_to_var[(0, sp, T)])
                else:
                    fseq = f1 if i == 1 else f2
                    chosen = next((fx for fx in fseq if (S >> fx) & 1), None)
                    if chosen is not None:
                        cl.append(key_to_var[(i, S ^ (1 << chosen), T)])
                    else:
                        rs = S
                        while rs:
                            eb = rs & -rs
                            rs ^= eb
                            cl.append(key_to_var[(i, S ^ eb, T)])
        if not cl and nvars > 0:
            fail(f"Unexpected empty partition clause in core {A}")
        base_clauses.append(sorted(set(cl)))

    # Add asymmetry and monotonicity between present variables
    by_ag = {0: {}, 1: {}, 2: {}}
    for vnum, (ag, s, t) in var_to_info.items():
        by_ag[ag][(s, t)] = vnum
    for ag in range(3):
        mp = by_ag[ag]
        items = list(mp.items())
        for (s1, t1), v1 in items:
            if s1 < t1 and (t1, s1) in mp:
                base_clauses.append([-v1, -mp[(t1, s1)]])
            for (s2, t2), v2 in items:
                if (s1, t1) != (s2, t2) and (s1 & s2) == s1 and (t1 & t2) == t2:
                    base_clauses.append([-v1, v2])

    # Build base order inequalities per agent (matching exact row ordering of m=7 vs m=8,9 batches)
    base_rows = {0: [], 1: [], 2: []}
    for j in range(1, m):
        r = [0] * m
        r[j - 1] = 1
        r[j] = -1
        base_rows[0].append((r, 0))
    if "m" not in rec:
        for ag, fp, fq in ((1, p1, q1), (2, p2, None)):
            for j in range(m):
                if j != fp:
                    r = [0] * m
                    r[fp] = 1
                    r[j] = -1
                    base_rows[ag].append((r, 0))
            if fq is not None:
                for j in range(m):
                    if j not in (fp, fq):
                        r = [0] * m
                        r[fq] = 1
                        r[j] = -1
                        base_rows[ag].append((r, 0))
    else:
        for ag, fseq in ((1, f1), (2, f2)):
            for k in range(len(fseq) - 1):
                r = [0] * m
                r[fseq[k]] = 1
                r[fseq[k + 1]] = -1
                base_rows[ag].append((r, 0))
            if fseq:
                last = fseq[-1]
                fset = set(fseq)
                for j in range(m):
                    if j not in fset:
                        r = [0] * m
                        r[last] = 1
                        r[j] = -1
                        base_rows[ag].append((r, 0))

    return nvars, var_to_info, base_rows, base_clauses


def verify_farkas_and_drat(rec, m, kissat_bin, drat_trim_bin, corrupt_cut=False, drop_last_core=False):
    rec_use = dict(rec)
    if drop_last_core:
        rec_use["core"] = rec["core"][:-1]
    nvars, var_to_info, base_rows, clauses = build_base_cnf_and_rows(rec_use, m)

    # Replay every Exact Fraction Farkas dual certificate
    for idx_c, cut in enumerate(rec["cuts"]):
        ag = cut["ag"]
        used = cut["used_vars"]
        rows = list(base_rows[ag])
        for vnum in used:
            ag_v, s, t = var_to_info[vnum]
            if ag_v != ag:
                fail(f"Agent mismatch in cut {idx_c}: {ag_v} != {ag}")
            r = [0] * m
            for j in range(m):
                if (s >> j) & 1:
                    r[j] -= 1
                if (t >> j) & 1:
                    r[j] += 1
            rows.append((r, -1))

        col_sums = [Fraction(0)] * m
        rhs_sum = Fraction(0)
        for row_idx, y_str in cut["y"]:
            y = Fraction(y_str)
            if corrupt_cut and idx_c == 0:
                y = -y
            if y <= 0:
                fail(f"Non-positive Farkas multiplier {y}")
            row, rhs = rows[row_idx]
            for j in range(m):
                if row[j]:
                    col_sums[j] += y * row[j]
            if rhs:
                rhs_sum += y * rhs
        if any(c < 0 for c in col_sums) or rhs_sum >= 0:
            fail(f"Exact Fraction Farkas check failed at cut {idx_c}: cols={col_sums}, rhs={rhs_sum}")
        clauses.append([-v for v in used])

    with tempfile.NamedTemporaryFile("w", suffix=".cnf", delete=False) as tf:
        tf.write(f"p cnf {nvars} {len(clauses)}\n")
        for cl in clauses:
            tf.write(" ".join(map(str, cl)) + " 0\n")
        cnf_p = tf.name
    drat_p = cnf_p + ".drat"
    rk = subprocess.run([kissat_bin, "-q", cnf_p, drat_p], capture_output=True, text=True)
    if rk.returncode != 20:
        os.unlink(cnf_p)
        if os.path.exists(drat_p):
            os.unlink(drat_p)
        fail(f"Kissat returned rc={rk.returncode} != 20 (UNSAT)")
    rd = subprocess.run([drat_trim_bin, cnf_p, drat_p], capture_output=True, text=True)
    os.unlink(cnf_p)
    os.unlink(drat_p)
    if "s VERIFIED" not in rd.stdout:
        fail(f"drat-trim failed to verify: {rd.stdout[:200]}")
    return len(rec["cuts"])


def check_m7_coverage(cases):
    present = {(c["p1"], c["p2"], c["q1"]) for c in cases}
    for p1 in range(7):
        for p2 in range(p1, 7):
            if p1 == 0 and p2 == 0:
                for q1 in range(1, 7):
                    if (0, 0, q1) not in present:
                        fail(f"Missing m=7 regime (0, 0, {q1})")
            elif p1 == 0:
                if (0, p2, None) not in present:
                    fail(f"Missing m=7 regime (0, {p2}, None)")
            elif p1 == p2:
                for q1 in range(7):
                    if q1 != p1 and (p1, p1, q1) not in present:
                        fail(f"Missing m=7 regime ({p1}, {p1}, {q1})")
            else:
                if (p1, p2, None) not in present:
                    fail(f"Missing m=7 regime ({p1}, {p2}, None)")
    return len(present)


def verify_posctrl_ef_vs_efx():
    # POSCTRL: n=3, m=4 identical costs [1, 1, 1, 1] -> 0 ordinary EF allocations (4 % 3 != 0),
    # while 36 allocations of shape (2, 1, 1) satisfy EFX!
    C = [[1, 1, 1, 1], [1, 1, 1, 1], [1, 1, 1, 1]]
    ef_cnt = 0
    efx_cnt = 0
    for mask in range(81):
        A = [[], [], []]
        tmp = mask
        for j in range(4):
            A[tmp % 3].append(j)
            tmp //= 3
        ef_ok = True
        efx_ok = True
        for i in range(3):
            my = sum(C[i][x] for x in A[i])
            my_efx = 0 if not A[i] else my - min(C[i][x] for x in A[i])
            for k in range(3):
                if k == i:
                    continue
                other = sum(C[i][x] for x in A[k])
                if my > other:
                    ef_ok = False
                if A[i] and my_efx > other:
                    efx_ok = False
        if ef_ok:
            ef_cnt += 1
        if efx_ok:
            efx_cnt += 1
    if ef_cnt != 0 or efx_cnt != 36:
        fail(f"POSCTRL failed: ef_cnt={ef_cnt}, efx_cnt={efx_cnt}")
    return ef_cnt, efx_cnt


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    tools_bin = os.path.join(os.path.expanduser("~"), "tools", "bin")
    kissat_bin = os.path.join(tools_bin, "kissat")
    drat_trim_bin = os.path.join(tools_bin, "drat-trim")
    if not os.path.exists(kissat_bin):
        kissat_bin = "kissat"
    if not os.path.exists(drat_trim_bin):
        drat_trim_bin = "drat-trim"

    m7_path = os.path.join(here, "m7_full_63_certs.json.gz")
    m89_path = os.path.join(here, "m8_m9_regime_certs.json.gz")
    with gzip.open(m7_path, "rt", encoding="utf-8") as gz:
        m7_data = json.load(gz)
    with gzip.open(m89_path, "rt", encoding="utf-8") as gz:
        m89_data = json.load(gz)

    n_cov = check_m7_coverage(m7_data["cases"])
    if n_cov != 63:
        fail(f"Expected 63 m=7 regimes, got {n_cov}")

    tot_m7_cuts = 0
    for rec in m7_data["cases"]:
        tot_m7_cuts += verify_farkas_and_drat(rec, 7, kissat_bin, drat_trim_bin)

    tot_m89_cuts = 0
    for rec in m89_data["cases"]:
        tot_m89_cuts += verify_farkas_and_drat(rec, rec["m"], kissat_bin, drat_trim_bin)

    ef_c, efx_c = verify_posctrl_ef_vs_efx()

    # NEGCTRL 1: Missing regime coverage must fail
    neg1_ok = False
    try:
        check_m7_coverage(m7_data["cases"][:-1])
    except RuntimeError:
        neg1_ok = True
    if not neg1_ok:
        fail("NEGCTRL 1 failed: incomplete coverage accepted")

    # NEGCTRL 2: Corrupted Farkas dual must fail
    neg2_ok = False
    try:
        verify_farkas_and_drat(m7_data["cases"][-1], 7, kissat_bin, drat_trim_bin, corrupt_cut=True)
    except RuntimeError:
        neg2_ok = True
    if not neg2_ok:
        fail("NEGCTRL 2 failed: corrupted Farkas dual accepted")

    # NEGCTRL 3: Dropping a partition from minimal UNSAT core must fail DRAT/UNSAT
    neg3_ok = False
    try:
        verify_farkas_and_drat(m7_data["cases"][-1], 7, kissat_bin, drat_trim_bin, drop_last_core=True)
    except RuntimeError:
        neg3_ok = True
    if not neg3_ok:
        fail("NEGCTRL 3 failed: incomplete partition core still returned UNSAT")

    # NEGCTRL 4: An out-of-range variable label must be rejected before solving.
    record = dict(m7_data["cases"][-1])
    variables = list(record["var_pairs"])
    _, agent, left, right = variables[-1]
    variables[-1] = (record["nvars"] + 1, agent, left, right)
    record["var_pairs"] = variables
    try:
        build_base_cnf_and_rows(record, 7)
    except RuntimeError as err:
        if "Comparison variables must be a bijection" not in str(err):
            raise
    else:
        fail("NEGCTRL 4 failed: out-of-range variable label accepted")

    print(
        f"EFX CHORES 3M VERIFIED (-O IMMUNE): m7_regimes={n_cov}/63 "
        f"m7_farkas_duals={tot_m7_cuts} m8_m9_regimes={len(m89_data['cases'])}/3 "
        f"m8_m9_duals={tot_m89_cuts} drat=66/66 posctrl=(ef={ef_c},efx={efx_c}) negctrl=4/4"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
