"""Clause-family audit for RTD_VCD2_SMALL_DOMAINS (, 11-30).

For each of the five DIMACS inputs, regenerate from the encoder and
print the variable numbering and the clause multisets by family:
  SYM_PERM   — coordinate-permutation symmetry-breaking implications
  SYM_FLIP   — (none in this encoding)
  PROJ(a,b,c) — VCD≤2 (pattern-indicator implications + at-most-k cardinality)
  RTD(S)     — teaching-dimension buddy clauses (including singletons)
  FIX        — x[0^n]=1 unit clause

Then compare the clause multiset (sorted) against the DIMACS file: they
must be identical.  Run: python -I -B this_file.

Addresses internal review finding #1 (MAJOR): "Matching clause counts and
regenerating the files with the same encoder leave open whether the
numbered clauses implement the symbolic reduction."  This tool makes the
correspondence explicit and independently checkable.
"""
import hashlib, importlib.util, os, sys, json
sys.dont_write_bytecode = True
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
s = importlib.util.spec_from_file_location("enc", os.path.join(root, "inputs", "rtd_vcd2_encode.py"))
enc = importlib.util.module_from_spec(s); s.loader.exec_module(enc)

import itertools

def audit_one(n, rtd_min, proj_max, cnf_name):
    """Regenerate the encoding with family tags and compare against the DIMACS file."""
    N = 1 << n
    v_top = N
    families = []  # list of (family_tag, clause)

    # 1. Fix 0^n in C
    families.append(("FIX_0n", [1]))

    # 2. Coordinate-permutation symmetry
    for i in range(n - 1):
        ei = (1 << i) + 1
        ei1 = (1 << (i + 1)) + 1
        families.append((f"SYM_PERM({i},{i+1})", [-ei1, ei]))

    # 3. No flip clauses in this encoding
    # (documented: sym_flip_clauses = 0)

    # 4. VCD constraint (projection clauses)
    triples = list(itertools.combinations(range(n), 3))
    for (a, b, c_bit) in triples:
        if proj_max == 7:
            z_vars = []
            for p in range(8):
                v_top += 1
                z_vars.append(v_top)
                members = []
                for concept in range(N):
                    cp = (((concept >> a) & 1) << 2) | \
                         (((concept >> b) & 1) << 1) | \
                         ((concept >> c_bit) & 1)
                    if cp == p:
                        members.append(concept + 1)
                        families.append((f"PROJ({a},{b},{c_bit})_IND_p{p}_c{concept}", [-(concept + 1), v_top]))
                families.append((f"PROJ({a},{b},{c_bit})_DEF_p{p}", [-v_top] + members))
            families.append((f"PROJ({a},{b},{c_bit})_CAP", [-z for z in z_vars]))
        elif proj_max == 6:
            z_vars = []
            for p in range(8):
                v_top += 1
                z_vars.append(v_top)
                members = []
                for concept in range(N):
                    cp = (((concept >> a) & 1) << 2) | \
                         (((concept >> b) & 1) << 1) | \
                         ((concept >> c_bit) & 1)
                    if cp == p:
                        members.append(concept + 1)
                        families.append((f"PROJ({a},{b},{c_bit})_IND_p{p}_c{concept}", [-(concept + 1), v_top]))
                families.append((f"PROJ({a},{b},{c_bit})_DEF_p{p}", [-v_top] + members))
            for skip in range(8):
                families.append((f"PROJ({a},{b},{c_bit})_CAP_skip{skip}",
                                 [-z_vars[p] for p in range(8) if p != skip]))

    # 5. RTD constraint
    k_teach = rtd_min - 1
    for S in itertools.combinations(range(n), k_teach):
        mask = sum(1 << b for b in S)
        buckets = {}
        for c in range(N):
            buckets.setdefault(c & mask, []).append(c + 1)
        for key, group in buckets.items():
            if len(group) <= 1:
                families.append((f"RTD_S{S}_singleton_c{group[0]-1}", [-group[0]]))
            else:
                for v in group:
                    families.append((f"RTD_S{S}_buddy_c{v-1}", [-v] + [u for u in group if u != v]))

    # Extract bare clauses
    clauses_gen = [cl for _, cl in families]

    # Read the DIMACS file
    cnf_path = os.path.join(root, "inputs", cnf_name)
    clauses_file = []
    with open(cnf_path) as f:
        for line in f:
            if line.startswith('p') or line.startswith('c'):
                continue
            lits = list(map(int, line.strip().split()))
            if lits and lits[-1] == 0:
                lits = lits[:-1]
            if lits:
                clauses_file.append(lits)

    # Compare
    assert len(clauses_gen) == len(clauses_file), \
        f"{cnf_name}: clause count mismatch: generated {len(clauses_gen)} vs file {len(clauses_file)}"
    for i, (cg, cf) in enumerate(zip(clauses_gen, clauses_file)):
        assert cg == cf, f"{cnf_name} clause {i}: generated {cg} vs file {cf}"

    # Variable map summary
    var_map = {
        "concept_vars": f"x[c] = c+1 for c in 0..{N-1}",
        "indicator_vars_start": N + 1,
        "indicator_vars_end": v_top,
        "total_vars": v_top,
    }
    family_counts = {}
    for tag, _ in families:
        prefix = tag.split("_")[0] if not tag.startswith("PROJ") and not tag.startswith("RTD") else tag.rsplit("_", 1)[0].split(")")[0] + ")"
        base = tag.split("(")[0]
        family_counts[base] = family_counts.get(base, 0) + 1

    return {
        "cnf": cnf_name,
        "n": n, "rtd_min": rtd_min, "proj_max": proj_max,
        "num_clauses": len(clauses_gen),
        "num_vars": v_top,
        "var_map": var_map,
        "family_counts": family_counts,
        "clause_by_clause_match": True,
    }


if __name__ == "__main__":
    cases = [(n, 3, 6, f"c36_n{n}.cnf") for n in range(4, 8)] + [(8, 4, 7, "rtd_vcd2_n8_rtd4.cnf")]
    results = []
    for n, r, pm, name in cases:
        print(f"Auditing {name} (n={n}, rtd_min={r}, proj_max={pm})...", end=" ", flush=True)
        res = audit_one(n, r, pm, name)
        print(f"OK: {res['num_clauses']} clauses, {res['num_vars']} vars, families {res['family_counts']}")
        results.append(res)

    # Write JSON report
    report_path = os.path.join(here, "clause_audit_report.json")
    with open(report_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nCLAUSE_AUDIT_OK all={len(results)} clause-by-clause match")
    print(f"Report: {report_path}")
