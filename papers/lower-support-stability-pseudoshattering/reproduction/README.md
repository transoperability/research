# Lower-Support Stability in the Top Residue Class for Pseudoshattering Pairs

- **Author:** Henry Chan Jung
- **Affiliation:** B2AGI · TRANSOPERABILITY
- **Web:** https://www.transoperability.com/ · https://www.transoperability.org/
- **ORCID:** 0009-0007-6512-3326
- **Version:** 1.0.0 (2026-12-25)

## Scope
This package establishes lower-support stability in the top residue class $k = bq + b - 1$ ($r = b - 1$) for pseudoshattering pairs (Alon and Sivashankar, *Pseudoshattering Pairs*, arXiv:2606.25055v1, 2026), covering every $b \ge 4$ for $q \ge q_0(b)$ (with method thresholds $q_0(b) = 5, 7, 7, 8, 8, 9, 9, 10, 10, 10$ for $b = 3,\dots,12$, general closed-form bound $q \ge 5\lceil\log_2 b\rceil + 5$, and sharpened $b = 4, r = 3$ method threshold $q_0(4) = 6$). Full-support sharpness at $r = 0$ and $r = b - 1$ is credited to Alon and Sivashankar (Section 4.2, pp. 10–11). Intermediate residues $1 \le r \le b - 2$ remain open.

## Contents
- `paper/main.pdf`, `paper/main.tex` — Manuscript (10 pp. A4).
- `figures/fig_stability_thresholds.pdf`, `figures/generate_fig.py` — Figure and generator script.
- `verification/verify_alon_sivashankar_2606_25055_all_b.py`, `.c` — Base Python and ISO C99 verifiers (dual-mode and `--negative 1,2,3`).
- `verification/verify_alon_sivashankar_2606_25055.py` — Addendum Python verifier (`PASSED=60 FAILED=0`, `--negative 1,2,3`).
- `verification/check_independent_pseudoshattering_top_residue.py` — Independent checker (base package, definition-level packing rebuild).
- `verification/check_independent_pseudoshattering.py` — Independent checker (addendum, small blocks up to $q=12$, $C_3$ rotation up to $q=20$, $C_2$ subcases up to $q=16$, polynomial decrease certificate).
- `verification/ALON_SIVASHANKAR_2606_25055_PSEUDOSHATTERING_THEOREMS.lean` — Lean 4 arithmetic lemmas only.
- `verification/alon_sivashankar_2606_25055_pseudoshattering.lean` — Lean 4 arithmetic lemmas only (addendum).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25617438
