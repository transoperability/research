# High-Probability O(log log n)-Round Leader Election on Complete Graphs in Graphical Reconfigurable Circuits

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, https://www.transoperability.com/ · https://www.transoperability.org/, ORCID 0009-0007-6512-3326)
Date: December 25, 2026
Version: 1.0.2

## Contents
- `paper.pdf` — Compiled manuscript (PDF).
- `paper.tex` — LaTeX source.
- `exact_failure_prob_plot.pdf` — Figure comparing exact failure probability, `n^{-c}`, and the eventual bound `(7/4) n^{-(c+1)}`.
- `grc_kn_whp_loglogn_le_proof.lean` — Lean 4 formalization of the 12 core theorems (`thm01`–`thm12`, pure `Init`, zero `sorryAx`).
- `verify_grc_kn_whp_loglogn_le.py` — Exact-integer pure Python 3 verifier.
- `verify_grc_kn_whp_loglogn_le_c99.c` — Float-free ISO C99 verifier.
- `exact_failure_prob.py` — Standalone `fractions.Fraction` failure-probability check.
- `RUN_RECORD.md` — Verification commands and exact outputs.
- `CHANGELOG.md` — Version history.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — File integrity checksums.

## Quick Verification
```bash
python3 -I -B verify_grc_kn_whp_loglogn_le.py
python3 -I -B -O verify_grc_kn_whp_loglogn_le.py
gcc -std=c99 -O3 -Wall -Wextra -o verify_c99 verify_grc_kn_whp_loglogn_le_c99.c && ./verify_c99
python3 -I -B exact_failure_prob.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25614770

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618778
