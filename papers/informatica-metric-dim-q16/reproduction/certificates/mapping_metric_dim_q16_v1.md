# Structural Mapping v1 — Hypercube Metric Dimension `beta(Q_{16}) in {9, 10}`

- **Target:** `metric-dim-q16` (`OEIS A303735`)
- **Primary Source:** Shmulik Cohen, *"Exact Metric Dimensions and Improved Upper Bounds for Hypercubes"* (August 2026).
- **Status Note:** Global resolution of $\beta(Q_{16}) \in \{9, 10\}$ remains **C3 OPEN**. All finite witness verifications (`C1`) and `Q_3..Q_9` SAT/DRAT/LRAT refutations (`C2`) match the frozen artifacts in this bundle identically.

## Artifact Map
1. `witnesses/witnesses_metric_dim_q16.json`: Optimal SAT resolving matrices (`Q_3..Q_10`), Cohen `A1..A4` (`9x15`, `13x24`, `14x26`, `15x29`), explicit `10x16` witness (`65,536` distinct subset sums), `9x16_err6` near-miss, and Read–Faradžev `(N_1..N_6)` & Knuth frontier statistics.
2. `inputs/*.cnf`: Deterministic DIMACS CNF encodings for `md_2_3`, `md_3_4`, `md_3_5`, `md_4_6`, `md_sym_5_7`, `md_sym_5_8`, `md_sym_6_9`.
3. `certificates/*.drat`, `certificates/*.lrat`: `drat-trim s VERIFIED` proofs (`md_2_3..md_sym_6_9`) and pure-Python `LRAT` replays (`md_2_3..md_sym_5_8`).
4. `verification/verify_metric_dim_q16_20261201.py`: Pure-stdlib `/usr/bin/python3 -I -B -O` checker.
