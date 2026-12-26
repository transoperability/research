# The Exact 5t/3 Triangle Threshold and (2m-1)t Clique Threshold for Pairwise Crossing Cuts Under Tree Packing (v1.0.1)

Preprint archive accompanying the paper by Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326).

- Concept DOI: `10.5281/zenodo.24805442`
- Prior release v1.0.0: `10.5281/zenodo.25421485`

## Contents
- `paper/main.tex` — LaTeX source for v1.0.1
- `paper/fig_clique_threshold.pdf` — Figure 1 (exact normalized clique threshold and `m=3` template)
- `paper/main.pdf` — Compiled PDF
- `verification/verify_clique_threshold.py` — Read-only pure-integer verifier (`84/84 PASS`, dual-mode deterministic)
- `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`

## Reproduction
```bash
python3 -I -B verification/verify_clique_threshold.py
python3 -I -B -O verification/verify_clique_threshold.py
```
Both runs produce identical output with zero byte difference.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25438762
