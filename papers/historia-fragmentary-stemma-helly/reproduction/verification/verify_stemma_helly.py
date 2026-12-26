#!/usr/bin/env python3
"""
Pure-stdlib, -O-immune verifier for HISTORIA_FRAGMENTARY_STEMMA_HELLY.
Validates:
1. Exact MUS_k censuses (rooted n=4,5; unrooted n=5,6) from first principles.
2. Constructive LOO completion witnesses & pairwise compatibility for U_k (k=3..8).
3. Exact unweighted cutting-plane separation on M_hier (12 > 11 > 10 > 9) + full witness.
4. Kissat + drat-trim proof verification on s5_unrooted, u4_unrooted, u5_unrooted.
5. POSCTRL + 3 distinct NEGCTRLs (zero `assert` statements; -O immune).
"""
import functools
import gzip
import hashlib
import itertools
import json
import operator
import runpy
import shutil
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent


def fail(msg):
    raise RuntimeError(f"VERIFICATION FAILED: {msg}")


def popcount(x):
    return bin(x).count("1")


def ucross(s1, s2):
    a1, b1 = s1
    a2, b2 = s2
    return (a1 & a2) != 0 and (a1 & b2) != 0 and (b1 & a2) != 0 and (b1 & b2) != 0


def rcross(f1, f2):
    a1, b1 = f1
    a2, b2 = f2
    return (a1 & a2) != 0 and (a1 & b2) != 0 and (b1 & a2) != 0


def bron_kerbosch_trees(compat_adj, n_full):
    max_trees = []

    def bk(R, P, X):
        if P == 0 and X == 0:
            max_trees.append(R)
            return
        u = (P | X).bit_length() - 1
        cand = P & ~compat_adj[u]
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            bk(R | lsb, P & compat_adj[v], X & compat_adj[v])
            P &= ~lsb
            X |= lsb
            cand &= ~lsb

    bk(0, (1 << n_full) - 1, 0)
    return max_trees


def census_rooted(n):
    ps = []
    for vec in itertools.product((0, 1, 2), repeat=n):
        m1 = sum(1 << i for i, v in enumerate(vec) if v == 1)
        m0 = sum(1 << i for i, v in enumerate(vec) if v == 0)
        if popcount(m1) >= 2 and popcount(m0) >= 1:
            ps.append((m1, m0))
    fulls = [m for m in range(1, (1 << n) - 1) if popcount(m) >= 2]
    F = len(fulls)
    adj = [0] * F
    for i in range(F):
        a = fulls[i]
        m = 0
        for j in range(F):
            if i != j:
                b = fulls[j]
                if (a & b) == 0 or (a & b) == a or (a & b) == b:
                    m |= (1 << j)
        adj[i] = m
    max_trees = bron_kerbosch_trees(adj, F)
    tree_sat = []
    for a, b in ps:
        fmask = sum((1 << j) for j, f in enumerate(fulls) if (a & f) == a and (b & f) == 0)
        tree_sat.append(sum((1 << ti) for ti, T in enumerate(max_trees) if fmask & T))
    P = len(ps)
    pmat = [[not rcross(ps[i], ps[j]) for j in range(P)] for i in range(P)]
    mus3 = mus4 = mus5 = 0
    for i in range(P):
        ti = tree_sat[i]
        for j in range(i + 1, P):
            if not pmat[i][j]:
                continue
            tij = ti & tree_sat[j]
            for k in range(j + 1, P):
                if not (pmat[i][k] and pmat[j][k]):
                    continue
                tijk = tij & tree_sat[k]
                if tijk == 0:
                    mus3 += 1
                    continue
                for l in range(k + 1, P):
                    if not (pmat[i][l] and pmat[j][l] and pmat[k][l]):
                        continue
                    if (tij & tree_sat[l]) == 0 or (ti & tree_sat[k] & tree_sat[l]) == 0 or (tree_sat[j] & tree_sat[k] & tree_sat[l]) == 0:
                        continue
                    tijkl = tijk & tree_sat[l]
                    if tijkl == 0:
                        mus4 += 1
                        continue
                    if n >= 5:
                        for m in range(l + 1, P):
                            if (tijkl & tree_sat[m]) == 0:
                                if ((tijk & tree_sat[m]) != 0 and
                                        (tij & tree_sat[l] & tree_sat[m]) != 0 and
                                        (ti & tree_sat[k] & tree_sat[l] & tree_sat[m]) != 0 and
                                        (tree_sat[j] & tree_sat[k] & tree_sat[l] & tree_sat[m]) != 0):
                                    mus5 += 1
    return len(ps), len(max_trees), mus3, mus4, mus5


def census_unrooted(n):
    all_mask = (1 << n) - 1
    ps = []
    seen = set()
    for vec in itertools.product((0, 1, 2), repeat=n):
        m1 = sum(1 << i for i, v in enumerate(vec) if v == 1)
        m0 = sum(1 << i for i, v in enumerate(vec) if v == 0)
        if popcount(m1) >= 2 and popcount(m0) >= 2:
            key = (min(m1, m0), max(m1, m0))
            if key not in seen:
                seen.add(key)
                ps.append(key)
    fulls = [(min(m1, all_mask ^ m1), max(m1, all_mask ^ m1))
             for m1 in range(1, 1 << (n - 1))
             if popcount(m1) >= 2 and popcount(all_mask ^ m1) >= 2]
    F = len(fulls)
    adj = [0] * F
    for i in range(F):
        m = 0
        for j in range(F):
            if i != j and not ucross(fulls[i], fulls[j]):
                m |= (1 << j)
        adj[i] = m
    max_trees = bron_kerbosch_trees(adj, F)
    tree_sat = []
    for a, b in ps:
        fmask = sum((1 << j) for j, (fa, fb) in enumerate(fulls)
                    if ((a & fa) == a and (b & fb) == b) or ((a & fb) == a and (b & fa) == b))
        tree_sat.append(sum((1 << ti) for ti, T in enumerate(max_trees) if fmask & T))
    P = len(ps)
    pmat = [[not ucross(ps[i], ps[j]) for j in range(P)] for i in range(P)]
    mus3 = mus4 = mus5 = 0
    for i in range(P):
        ti = tree_sat[i]
        for j in range(i + 1, P):
            if not pmat[i][j]:
                continue
            tij = ti & tree_sat[j]
            for k in range(j + 1, P):
                if not (pmat[i][k] and pmat[j][k]):
                    continue
                tijk = tij & tree_sat[k]
                if tijk == 0:
                    mus3 += 1
                    continue
                for l in range(k + 1, P):
                    if not (pmat[i][l] and pmat[j][l] and pmat[k][l]):
                        continue
                    if (tij & tree_sat[l]) == 0 or (ti & tree_sat[k] & tree_sat[l]) == 0 or (tree_sat[j] & tree_sat[k] & tree_sat[l]) == 0:
                        continue
                    tijkl = tijk & tree_sat[l]
                    if tijkl == 0:
                        mus4 += 1
                        continue
                    if n >= 6:
                        for m in range(l + 1, P):
                            if (tijkl & tree_sat[m]) == 0:
                                if ((tijk & tree_sat[m]) != 0 and
                                        (tij & tree_sat[l] & tree_sat[m]) != 0 and
                                        (ti & tree_sat[k] & tree_sat[l] & tree_sat[m]) != 0 and
                                        (tree_sat[j] & tree_sat[k] & tree_sat[l] & tree_sat[m]) != 0):
                                    mus5 += 1
    return ps, tree_sat, pmat, len(max_trees), mus3, mus4, mus5


def loo_witness_bits(k, r, j):
    mask1 = 0
    for v in range(k + 1):
        if r == 0:
            ok = (1 <= v <= j + 1)
        elif j < r:
            ok = (v <= j + 1)
        else:
            ok = (r + 1 <= v <= j + 1)
        if ok:
            mask1 |= (1 << v)
    all_mask = (1 << (k + 2)) - 1
    return mask1, all_mask ^ mask1


def verify_full_completion(partial_masks, full_masks):
    if len(partial_masks) != len(full_masks):
        fail("length mismatch in completion check")
    for idx, ((a, b), (fa, fb)) in enumerate(zip(partial_masks, full_masks)):
        if not (((a & fa) == a and (b & fb) == b) or ((a & fb) == a and (b & fa) == b)):
            fail(f"split {idx} does not extend partial constraint")
    for i in range(len(full_masks)):
        for j in range(i + 1, len(full_masks)):
            if ucross(full_masks[i], full_masks[j]):
                fail(f"full splits ({i},{j}) cross")


def verify_cascade_loo(k, splits):
    masks = [(sum(1 << v for v in A), sum(1 << v for v in B)) for A, B in splits]
    for i in range(k):
        for j in range(i + 1, k):
            if ucross(masks[i], masks[j]):
                fail(f"U_{k} pair ({i},{j}) unexpectedly crosses")
    for r in range(k):
        p_sub = [masks[j] for j in range(k) if j != r]
        w_sub = [loo_witness_bits(k, r, j) for j in range(k) if j != r]
        verify_full_completion(p_sub, w_sub)


def verify_m_hier(loci):
    masks = [(sum(1 << v for v in loc["pos"]), sum(1 << v for v in loc["neg"])) for loc in loci]
    for i in range(12):
        for j in range(i + 1, 12):
            if ucross(masks[i], masks[j]):
                fail(f"M_hier conflict graph not empty at ({i},{j})")
    w0 = w1 = w2 = w_exact = 0
    for subset in range(1, 1 << 12):
        wt = popcount(subset)
        w0 = max(w0, wt)
        has_u3 = ((subset & 0b111) == 0b111)
        has_u4 = (((subset >> 3) & 0b1111) == 0b1111)
        has_s5 = (((subset >> 7) & 0b11111) == 0b11111)
        if not has_u3:
            w1 = max(w1, wt)
            if not has_u4:
                w2 = max(w2, wt)
                if not has_s5:
                    w_exact = max(w_exact, wt)
    if (w0, w1, w2, w_exact) != (12, 11, 10, 9):
        fail(f"M_hier separation mismatch: {(w0, w1, w2, w_exact)}")

    all17 = (1 << 17) - 1
    p_surv = [masks[idx] for idx in [1, 2, 4, 5, 6, 7, 8, 9, 10]]
    w_surv = []
    for idx in [1, 2]:
        fa, _ = loo_witness_bits(3, 0, idx)
        w_surv.append((fa, all17 ^ fa))
    for idx in [1, 2, 3]:
        fa, _ = loo_witness_bits(4, 0, idx)
        w_surv.append((fa << 5, all17 ^ (fa << 5)))
    s5_fa = [
        ((1 << 11) | (1 << 12)),
        ((1 << 11) | (1 << 12)),
        ((1 << 13) | (1 << 14) | (1 << 15)),
        ((1 << 13) | (1 << 14) | (1 << 15)),
    ]
    for fa in s5_fa:
        w_surv.append((fa, all17 ^ fa))
    verify_full_completion(p_surv, w_surv)
    return p_surv, w_surv


def verify_drat_files(certs, drat_trim):
    generator = runpy.run_path(str(HERE.parent / "raw" / "build_stemma_certs.py"))
    encode = generator["encode_unrooted_cnf"]
    make_cascade = generator["make_unrooted_cascade"]
    cases = (("s5_unrooted", 6, certs["s5_splits"]),
             ("u4_unrooted", 6, make_cascade(4)),
             ("u5_unrooted", 7, make_cascade(5)))
    metadata = {item["name"]: item for item in certs["drat_certificates"]}
    verified = []
    for name, witness_count, splits in cases:
        if name.startswith("u"):
            k = name[1]
            if certs["cascades"][k] != [[a, b] for a, b in splits]:
                fail(f"Recorded cascade does not match its defining rule: {name}")
        generated, num_vars, num_clauses = encode(witness_count, splits)
        cnf = HERE / f"{name}.cnf"
        drat = HERE / f"{name}.drat"
        if not cnf.is_file() or not drat.is_file():
            fail(f"Missing DRAT pair for {name}")
        cnf_bytes = cnf.read_bytes()
        if generated.encode("ascii") != cnf_bytes:
            fail(f"Archived CNF differs from the split encoding: {name}")
        record = metadata[name]
        if (num_vars != record["n_vars"] or num_clauses != record["n_clauses"]
                or hashlib.sha256(cnf_bytes).hexdigest() != record["cnf_sha256"]
                or hashlib.sha256(drat.read_bytes()).hexdigest() != record["drat_sha256"]):
            fail(f"Recorded proof metadata differs for {name}")
        res = subprocess.run([str(drat_trim), str(cnf), str(drat)],
                             capture_output=True, text=True, check=False)
        if res.returncode != 0 or "s VERIFIED" not in res.stdout:
            fail(f"drat-trim failed on {name}")
        verified.append(name)
    return verified


def run_negctrls(p_surv, w_surv, drat_trim):
    # NEGCTRL 1: Appending S5[4] ({12,14}|{15,16} shifted by 11 -> leaves {1,3}|{4,5}) with an invalid candidate to weight-9 tree fails verification
    all17 = (1 << 17) - 1
    bad_p = list(p_surv) + [(((1 << 12) | (1 << 14)), ((1 << 15) | (1 << 16)))]
    bad_w = list(w_surv) + [(((1 << 12) | (1 << 14)), all17 ^ ((1 << 12) | (1 << 14)))]
    rejected_1 = False
    try:
        verify_full_completion(bad_p, bad_w)
    except RuntimeError:
        rejected_1 = True
    if not rejected_1:
        fail("NEGCTRL 1 failed: incompatible split S5[4] accepted")

    # NEGCTRL 2: Corrupting U_5 LOO witness bit 3 (violating neg set) must be rejected by verify_full_completion
    u5_p = [(sum(1 << v for v in A), sum(1 << v for v in B))
            for A, B in [([0, 1], [2, 3, 4, 5, 6]), ([1, 2], [3, 4, 5, 6]),
                         ([2, 3], [4, 5, 6]), ([3, 4], [5, 6]), ([4, 5], [0, 6])]]
    bad_u5_w = [loo_witness_bits(5, 0, j) for j in range(1, 5)]
    fa0, fb0 = bad_u5_w[0]
    bad_u5_w[0] = (fa0 ^ (1 << 3), fb0 ^ (1 << 3))
    rejected_2 = False
    try:
        verify_full_completion(u5_p[1:], bad_u5_w)
    except RuntimeError:
        rejected_2 = True
    if not rejected_2:
        fail("NEGCTRL 2 failed: corrupted U_5 LOO witness accepted")

    # NEGCTRL 3: Proper 4-split subformula S5[0..3] (which IS SAT) must NOT verify under s5_unrooted.drat
    # Filter out unit clauses belonging to split 4 (vars 25..30, i.e. 1 + 4*6 .. 30)
    sat_lines = []
    for line in (HERE / "s5_unrooted.cnf").read_text().splitlines():
        if line.startswith("p "):
            continue
        toks = [int(x) for x in line.split() if x != "0"]
        if len(toks) == 1 and 25 <= abs(toks[0]) <= 30:
            continue
        sat_lines.append(line)
    with tempfile.TemporaryDirectory() as tmp:
        tmp_sat = Path(tmp) / "s5_sat.cnf"
        tmp_sat.write_text(f"p cnf 70 {len(sat_lines)}\n" + "\n".join(sat_lines) + "\n")
        res = subprocess.run([drat_trim, str(tmp_sat), str(HERE / "s5_unrooted.drat")],
                             capture_output=True, text=True, check=False)
        if res.returncode == 0 and "s VERIFIED" in res.stdout:
            fail("NEGCTRL 3 failed: SAT subformula S5[0..3] falsely verified by drat-trim!")
    return 3


def main():
    drat_trim = shutil.which("drat-trim")
    if drat_trim is None:
        fail("drat-trim was not found on PATH")
    with gzip.open(HERE / "stemma_certs.json.gz", "rt", encoding="utf-8") as f:
        certs = json.load(f)

    p_r4, t_r4, r4_m3, r4_m4, _ = census_rooted(4)
    if (p_r4, t_r4, r4_m3, r4_m4) != (22, 15, 92, 0):
        fail(f"rooted n=4 census mismatch: {(p_r4, t_r4, r4_m3, r4_m4)}")

    p_r5, t_r5, r5_m3, r5_m4, r5_m5 = census_rooted(5)
    if (p_r5, t_r5, r5_m3, r5_m4, r5_m5) != (105, 105, 7900, 14490, 0):
        fail(f"rooted n=5 census mismatch: {(p_r5, t_r5, r5_m3, r5_m4, r5_m5)}")

    ps5, _, _, t_u5, u5_m3, u5_m4, _ = census_unrooted(5)
    if (len(ps5), t_u5, u5_m3, u5_m4) != (25, 15, 200, 0):
        fail(f"unrooted n=5 census mismatch: {(len(ps5), t_u5, u5_m3, u5_m4)}")

    ps6, masks6, _, t_u6, u6_m3, u6_m4, u6_m5 = census_unrooted(6)
    if (len(ps6), t_u6, u6_m3, u6_m4, u6_m5) != (130, 105, 20760, 81990, 180):
        fail(f"unrooted n=6 census mismatch: {(len(ps6), t_u6, u6_m3, u6_m4, u6_m5)}")

    s5_masks = []
    for a, b in certs["s5_splits"]:
        sides = tuple(sorted((sum(1 << v for v in a), sum(1 << v for v in b))))
        s5_masks.append(masks6[ps6.index(sides)])
    if functools.reduce(operator.and_, s5_masks):
        fail("S5 has a common maximal tree")
    s5_deletions = [popcount(functools.reduce(operator.and_, s5_masks[:i] + s5_masks[i+1:]))
                    for i in range(len(s5_masks))]
    if s5_deletions != [1, 1, 1, 1, 9]:
        fail(f"Wrong S5 deletion counts: {s5_deletions}")

    for k_str, splits in certs["cascades"].items():
        verify_cascade_loo(int(k_str), splits)

    p_surv, w_surv = verify_m_hier(certs["m_hier"]["loci"])
    drat_ok = verify_drat_files(certs, drat_trim)
    n_neg = run_negctrls(p_surv, w_surv, drat_trim)

    print(
        f"HISTORIA STEMMA HELLY VERIFIED (-O IMMUNE): "
        f"rooted_n4=22/{r4_m3}/{r4_m4} "
        f"rooted_n5=105/{r5_m3}/{r5_m4}/{r5_m5} "
        f"unrooted_n5=25/{u5_m3}/{u5_m4} "
        f"unrooted_n6=130/{u6_m3}/{u6_m4}/{u6_m5} "
        f"cascades=3..8 m_hier=12>11>10>9 cnf={len(drat_ok)}/3 drat={len(drat_ok)}/3 negctrl={n_neg}/3"
    )


if __name__ == "__main__":
    main()
