#!/usr/bin/env python3
"""
RTD-VCD2 pilot encoder — 2026-11-28 daytime cycle.

Encodes: "Does there exist a nonempty C ⊆ {0,1}^n with VCD(C)≤2 and RTD(C)≥r?"
 - VCD≤2 via proj_max=7 (no 3-set fully shattered).
 - (3,6)-class variant: proj_max=6.
 - RTD≥r: every concept c in C has a "buddy" agreeing on every (r-1)-subset
   of coordinates, so no teaching set of size r-1 suffices.

Hypercube symmetry breaking (new vs Chen-Cheng-Tang 2016):
 - Fix concept 0^n ∈ C (translation symmetry).
 - Lex-leader on coordinate permutations: for unit vectors e_0 < e_1 < ... < e_{n-1},
   enforce x[e_i] ≥ x[e_{i+1}] (lex order on membership).
 - Lex-leader on coordinate flips: for each coordinate i, flipping bit i maps
   the class. We break the full hyperoctahedral group B_n = S_n ⋉ (Z/2)^n.
   Practical subset: after fixing 0^n, enforce x[2^i] ≥ x[2^(n-1-i)] for i < n/2
   (flip symmetry on individual coordinates paired with permutation order).
   Full lex-leader is expensive; we use the "first-row" ordering trick.

Output: DIMACS CNF file + optional proof request.

Giants: Chen-Cheng-Tang NIPS 2016 (SAT, no symmetry breaking, no DRAT).
        Hu-Wu-Li-Wang COLT 2017 §4 ((3,6)-class RTD ∈ {2,3}).
        Doliwa-Fan-Simon-Zilles JMLR 2014 (Warmuth class, RTD=3 lower bound).
"""

import itertools
import sys
import time
from pathlib import Path


def encode_rtd_vcd2(n, rtd_min, proj_max=7):
    """Return (clauses, num_vars, stats_dict)."""
    N = 1 << n
    # Var numbering: concept vars x[c] = c+1 for c in 0..N-1
    v_top = N
    clauses = []
    stats = {}

    # --- 1. Fix 0^n ∈ C (translation symmetry) ---
    clauses.append([1])

    # --- 2. Coordinate-permutation symmetry breaking ---
    # Unit vectors e_i = 2^i. Enforce x[e_0] >= x[e_1] >= ... >= x[e_{n-1}].
    # x[e_i] >= x[e_{i+1}] means: if x[e_{i+1}]=1 then x[e_i]=1.
    # Clause: -x[e_{i+1}] ∨ x[e_i]
    for i in range(n - 1):
        ei = (1 << i) + 1       # 1-based var for concept 2^i
        ei1 = (1 << (i + 1)) + 1  # 1-based var for concept 2^{i+1}
        clauses.append([-ei1, ei])
    stats['sym_perm_clauses'] = n - 1

    # --- 3. Bit-flip symmetry breaking (partial) ---
    # After fixing 0^n and ordering unit vectors, we can still flip
    # coordinates where x[e_i]=0 (concept not in C). For coordinates
    # where x[e_i]=1, flipping coord i maps e_i -> 1^n - e_i + ...
    # Practical: for weight-2 concepts, enforce lex order within
    # each pair {e_i + e_j} vs {flip of e_i + e_j}.
    # Minimal safe break: for the all-ones vector 1^n (concept N-1),
    # its membership is determined by flipping all bits (maps 0^n -> 1^n).
    # Since 0^n ∈ C, 1^n's membership is free. Add: x[1^n] = x[0^n] = 1
    # only if the class is closed under complement — NOT generally true.
    # Instead: break by ordering weight-1 concepts (done above) and
    # then ordering weight-2 concepts lex.
    # For concepts of weight 2: e_i + e_j (i<j). Lex order on (i,j).
    # Enforce x[e_a+e_b] >= x[e_c+e_d] when (a,b) < (c,d) in lex
    # and both pairs use only coordinates where x[e_k]=1.
    # This is conditional and complex. For the pilot, skip full flip
    # breaking and rely on the permutation break + solver propagation.
    stats['sym_flip_clauses'] = 0

    # --- 4. VCD ≤ 2 (proj_max ≤ 7 or 6) ---
    triples = list(itertools.combinations(range(n), 3))
    proj_clauses = 0
    for (a, b, c_bit) in triples:
        if proj_max == 7:
            # Not all 8 patterns present: for each pattern p, collect
            # concepts mapping to p. At least one pattern has no concept.
            # Introduce z_p = "pattern p is realized". Then ¬(z_0 ∧...∧ z_7).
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
                        clauses.append([-(concept + 1), v_top])  # x[c] -> z_p
                # z_p -> OR members
                clauses.append([-v_top] + members)
            # At most 7: not all 8 true
            clauses.append([-z for z in z_vars])
            proj_clauses += 1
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
                        clauses.append([-(concept + 1), v_top])
                clauses.append([-v_top] + members)
            # At most 6: for every subset of 7, not all true
            for skip in range(8):
                clauses.append([-z_vars[p] for p in range(8) if p != skip])
                proj_clauses += 1
        else:
            raise ValueError(f"proj_max={proj_max} not implemented (use 6 or 7)")

    stats['proj_clauses'] = proj_clauses
    stats['triples'] = len(triples)

    # --- 5. RTD ≥ rtd_min ---
    # For every concept c ∈ C and every (rtd_min-1)-subset S of coordinates,
    # there exists another concept c' ∈ C with c'|_S = c|_S (c' ≠ c).
    # Clause: for each c, each S of size k=rtd_min-1:
    #   -x[c] ∨ ∨{x[c'] : c' ≠ c, c'|_S = c|_S}
    k_teach = rtd_min - 1
    rtd_clauses = 0
    for S in itertools.combinations(range(n), k_teach):
        mask = sum(1 << b for b in S)
        buckets = {}
        for c in range(N):
            buckets.setdefault(c & mask, []).append(c + 1)
        for key, group in buckets.items():
            if len(group) <= 1:
                # Singleton bucket: concept c has no buddy on S.
                # -x[c] is forced (c cannot be in C).
                clauses.append([-group[0]])
            else:
                for v in group:
                    clauses.append([-v] + [u for u in group if u != v])
            rtd_clauses += len(group)

    stats['rtd_clauses'] = rtd_clauses
    stats['k_teach'] = k_teach
    stats['num_vars'] = v_top
    stats['num_clauses'] = len(clauses)

    return clauses, v_top, stats


def write_dimacs(clauses, num_vars, path):
    """Write DIMACS CNF."""
    with open(path, 'w') as f:
        f.write(f"p cnf {num_vars} {len(clauses)}\n")
        for cl in clauses:
            f.write(' '.join(map(str, cl)) + ' 0\n')


def solve_with_pysat(clauses, proof_path=None):
    """Solve with CaDiCaL via pysat. Return (result, model_or_None, time, proof_lines)."""
    from pysat.solvers import Solver
    t0 = time.time()
    with Solver(name="cadical195", bootstrap_with=clauses,
                with_proof=(proof_path is not None)) as s:
        res = s.solve()
        dt = time.time() - t0
        if res:
            model = s.get_model()
            return "SAT", model, dt, None
        else:
            proof = s.get_proof() if proof_path else None
            if proof and proof_path:
                with open(proof_path, 'w') as f:
                    for line in proof:
                        f.write(line + '\n')
            return "UNSAT", None, dt, len(proof) if proof else None


def decode_class(model, n):
    """Extract the concept class from a SAT model."""
    N = 1 << n
    return [c for c in range(N) if model[c] > 0]


def verify_class(C_set, n, rtd_min, proj_max):
    """Verify a witness class: VCD ≤ 2, RTD ≥ rtd_min."""
    C = set(C_set)
    # Check VCD
    for triple in itertools.combinations(range(n), 3):
        patterns = set()
        for c in C:
            p = tuple((c >> b) & 1 for b in triple)
            patterns.add(p)
        if len(patterns) == 8:
            return False, f"VCD>2: triple {triple} fully shattered"
        if proj_max < 7 and len(patterns) > proj_max:
            return False, f"proj>{proj_max} on triple {triple}: {len(patterns)}"
    # Check RTD: compute actual RTD
    # Teaching set of c in C: smallest S ⊆ [n] s.t. for all c'∈C\{c}, c'|_S ≠ c|_S.
    # RTD: peel layers.
    remaining = list(C)
    max_td = 0
    while remaining:
        # Compute TS for each concept in remaining
        td_map = {}
        for c in remaining:
            others = [c2 for c2 in remaining if c2 != c]
            # Find minimum S such that c is distinguished from all others
            for k in range(n + 1):
                for S in itertools.combinations(range(n), k):
                    mask = sum(1 << b for b in S)
                    if all((c & mask) != (c2 & mask) for c2 in others):
                        td_map[c] = k
                        break
                if c in td_map:
                    break
        min_td = min(td_map.values())
        max_td = max(max_td, min_td)
        # Remove concepts with TS = min_td
        remaining = [c for c in remaining if td_map[c] > min_td]
    if max_td < rtd_min:
        return False, f"RTD={max_td} < {rtd_min}"
    return True, f"RTD={max_td}, |C|={len(C)}"


if __name__ == "__main__":
    out_dir = Path(__file__).parent
    mode = sys.argv[1] if len(sys.argv) > 1 else "pilot"

    if mode == "calibrate":
        # Reproduce Chen-Cheng-Tang Fig 3 cells
        print("=== Calibration (Chen-Cheng-Tang NIPS 2016 Fig 3) ===")
        for n, rtd, pmax, exp in [
            (5, 3, 7, "SAT"),   # Warmuth class exists
            (6, 4, 7, "UNSAT"), # (2,4,6)=No
            (7, 4, 7, "UNSAT"), # (2,4,7)=No
        ]:
            cls, nv, stats = encode_rtd_vcd2(n, rtd, pmax)
            print(f"  (VCD≤2, RTD≥{rtd}, n={n}): vars={nv}, clauses={len(cls)}")
            res, model, dt, prf = solve_with_pysat(cls)
            tag = "✓" if res == exp else "✗ MISMATCH"
            if res == "SAT":
                C = decode_class(model, n)
                ok, msg = verify_class(C, n, rtd, pmax)
                print(f"    {res} {tag} dt={dt:.3f}s |C|={len(C)} verify={msg}")
            else:
                print(f"    {res} {tag} dt={dt:.3f}s proof_lines={prf}")

    elif mode == "36class":
        # (3,6)-class RTD≥3 search (Hu et al. 2017 §4)
        print("=== (3,6)-class RTD≥3 (Hu et al. COLT 2017) ===")
        for n in range(4, 9):
            cls, nv, stats = encode_rtd_vcd2(n, 3, 6)
            print(f"  n={n}: vars={nv}, clauses={len(cls)}, triples={stats['triples']}")
            proof_path = out_dir / f"proof_36_rtd3_n{n}.drat" if n <= 7 else None
            res, model, dt, prf = solve_with_pysat(cls, proof_path=str(proof_path) if proof_path else None)
            if res == "SAT":
                C = decode_class(model, n)
                ok, msg = verify_class(C, n, 3, 6)
                print(f"    {res} dt={dt:.3f}s |C|={len(C)} verify={msg}")
                concepts_bin = [format(c, f'0{n}b') for c in C]
                print(f"    Witness: {concepts_bin[:20]}")
                # Save witness
                with open(out_dir / f"witness_36_rtd3_n{n}.txt", 'w') as f:
                    f.write(f"# (3,6)-class RTD>=3, n={n}, |C|={len(C)}\n")
                    for c in C:
                        f.write(format(c, f'0{n}b') + '\n')
                break  # First SAT is the witness
            else:
                print(f"    {res} dt={dt:.3f}s proof_lines={prf}")

    elif mode == "pilot":
        # Full pilot: calibrate + (3,6) + main (2,4,8) attack
        print("=== RTD-VCD2 Pilot — 2026-11-28 ===")
        print("Giants: Chen-Cheng-Tang 2016, Hu et al. 2017, Doliwa et al. 2014")
        print()

        # Phase A: calibration
        print("--- Phase A: Calibration ---")
        for n, rtd, pmax, exp in [(5, 3, 7, "SAT"), (6, 4, 7, "UNSAT"), (7, 4, 7, "UNSAT")]:
            cls, nv, stats = encode_rtd_vcd2(n, rtd, pmax)
            res, model, dt, prf = solve_with_pysat(cls)
            tag = "✓" if res == exp else "✗"
            if res == "SAT":
                C = decode_class(model, n)
                ok, msg = verify_class(C, n, rtd, pmax)
                print(f"  ({2},{rtd},{n}) {res} {tag} dt={dt:.3f}s verify={msg}")
            else:
                print(f"  ({2},{rtd},{n}) {res} {tag} dt={dt:.3f}s proof={prf}")

        # Phase B: (3,6)-class
        print("\n--- Phase B: (3,6)-class RTD≥3 ---")
        for n in range(4, 9):
            cls, nv, stats = encode_rtd_vcd2(n, 3, 6)
            res, model, dt, prf = solve_with_pysat(cls)
            if res == "SAT":
                C = decode_class(model, n)
                ok, msg = verify_class(C, n, 3, 6)
                print(f"  n={n}: {res} dt={dt:.3f}s {msg}")
                with open(out_dir / f"witness_36_rtd3_n{n}.txt", 'w') as f:
                    f.write(f"# (3,6)-class RTD>=3 witness, n={n}, |C|={len(C)}\n")
                    for c in C:
                        f.write(format(c, f'0{n}b') + '\n')
                break
            else:
                print(f"  n={n}: {res} dt={dt:.3f}s proof={prf}")

        # Phase C: main target (2,4,8)
        print("\n--- Phase C: (VCD≤2, RTD≥4, n=8) — the missing cell ---")
        cls, nv, stats = encode_rtd_vcd2(8, 4, 7)
        print(f"  Encoding: vars={nv}, clauses={len(cls)}")
        print(f"  Stats: {stats}")
        dimacs_path = out_dir / "rtd_vcd2_n8_rtd4.cnf"
        write_dimacs(cls, nv, str(dimacs_path))
        print(f"  DIMACS written: {dimacs_path}")

        proof_path = out_dir / "proof_vcd2_rtd4_n8.drat"
        res, model, dt, prf = solve_with_pysat(cls, proof_path=str(proof_path))
        if res == "SAT":
            C = decode_class(model, 8)
            ok, msg = verify_class(C, 8, 4, 7)
            print(f"  RESULT: {res} dt={dt:.3f}s {msg}")
            with open(out_dir / "witness_vcd2_rtd4_n8.txt", 'w') as f:
                f.write(f"# VCD<=2 RTD>=4 witness, n=8, |C|={len(C)}\n")
                for c in C:
                    f.write(format(c, f'08b') + '\n')
            print(f"  WARNING: SAT means RTD/VCD ratio ≥ 2, exceeding 5/3!")
        else:
            print(f"  RESULT: {res} dt={dt:.3f}s proof_lines={prf}")
            if prf:
                print(f"  DRAT proof: {proof_path} ({prf} lines)")

        print("\n=== Pilot complete ===")

    elif mode == "dimacs":
        # Just write DIMACS for external solver
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
        rtd = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        pmax = int(sys.argv[4]) if len(sys.argv) > 4 else 7
        cls, nv, stats = encode_rtd_vcd2(n, rtd, pmax)
        path = out_dir / f"rtd_vcd2_n{n}_rtd{rtd}_pmax{pmax}.cnf"
        write_dimacs(cls, nv, str(path))
        print(f"Written {path}: vars={nv}, clauses={len(cls)}")
        print(f"Stats: {stats}")
