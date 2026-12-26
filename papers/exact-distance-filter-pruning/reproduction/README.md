# Exact Distance-Filter Pruning and Gated Adaptive Probe Selection (1.0.1)

Author: **Henry Chan Jung** (B2AGI · TRANSOPERABILITY)  
Web: https://www.transoperability.com/ · https://www.transoperability.org/  
ORCID: [0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Prior version (v1.0.0): `doi:10.5281/zenodo.25615205` (Concept DOI: `doi:10.5281/zenodo.25615204`)

## Contents

- `exact-distance-filter-pruning-1.0.1.pdf` — Compiled preprint manuscript (Version 1.0.1).
- `main.tex` — LaTeX source for the manuscript.
- `verify_fusion_v53_halfspace_guard.py` — Exact rational verifier for the v5.3 single-pivot L1 triangle-inequality filter (`1897/4096` at `t=24`; saturation sanity check at `R=160`).
- `verify_gated_adaptive_probe_k4.py` — Oracle-assisted finite-cell cost-ratio verifier (`rho_gate = 1/250`, `K = 4`, 16 cells across 4 workloads and 4 regimes).
- `verify_hw_cost_crossover_kdvp.py` — Hardware-cost crossover and 3D Pareto frontier verifier (`flat_kd`, `flat_vp`, `dpu_4a`).
- `verify_cache_branch_penalty_audit.py` — Cache/branch penalty audit verifier.
- `verify_symmetric_penalty_surface.py` — Symmetric penalty surface and branchless necessity cap verifier.
- `verify_build_query_amortization.py` — Build/query amortization horizon verifier.
- `verify_energy_thermal_ratio_envelope.py` — Dimensionless modelled cost-ratio envelope verifier (`H = 2000`; not measured energy or thermal data).
- `CITATION.cff` — Machine-readable citation metadata.
- `SHA256SUMS` — SHA-256 digests for every file in this package.

## Changes in Version 1.0.1

- Clarified that the gated adaptive probe result (`210085/208292`) is a finite-cell maximum cost ratio over 16 evaluated cells under an oracle-assisted cost model, not a competitive ratio in the sense of Borodin & El-Yaniv (1998). Noted the fourth regime (`sliding_window_10q`).
- Reclassified the two negative benchmark findings (CPU `-O2` and `R=160` fast-accept) as unarchived observations because the underlying timing tables are not included in this archive.
- Explicitly defined the v5.3 filter as a classical single-pivot L1 triangle-inequality filter (`a=(0,0,0,0)`) and clarified `R=160` as a diameter saturation sanity check.
- Added the assumed profile triples `(r, p_tree, p_dpu)`, build/query cost formulas, note on `p` convention differences, and dimensionless interpretation of `eta_E`.
- Replaced `---` cells in the penalty table with explicit `0 (always)` entries and populated the cap column (`ops_kd/ops_dpu`).
- Clarified negative-control scope across the seven verifiers, counter provenance scope (sealed C99 harness not archived), crossover direction, and R160 Pareto caveat.
- Updated metadata date (`December 2026`, `2026-12-25`), removed draft DOI wording, and kept all seven verifier scripts byte-identical to v1.0.0.

## Reproducibility

Every verifier uses only the Python standard library, writes no files, reads no environment variables, and runs cleanly in isolated mode:

```bash
python3 -I verify_fusion_v53_halfspace_guard.py
python3 -I verify_gated_adaptive_probe_k4.py
python3 -I verify_hw_cost_crossover_kdvp.py
python3 -I verify_cache_branch_penalty_audit.py
python3 -I verify_symmetric_penalty_surface.py
python3 -I verify_build_query_amortization.py
python3 -I verify_energy_thermal_ratio_envelope.py
```

Check file integrity with:

```bash
sha256sum -c SHA256SUMS
```

## Acknowledgments

The author thanks the authors of the works cited here, whose results this paper builds on.

## Use of AI Tools

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Prior version record: https://doi.org/10.5281/zenodo.25615205
Concept record: https://doi.org/10.5281/zenodo.25615204

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25628348
