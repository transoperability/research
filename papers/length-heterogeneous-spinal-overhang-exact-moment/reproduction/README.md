# Length-Heterogeneous Spinal Overhang: Exact Moment Equilibrium, Top-Two Symmetry, and Homogeneous-Density Rearrangement

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
ORCID: https://orcid.org/0009-0007-6512-3326
Web: https://b2agi.com/ · https://www.transoperability.com/ · https://www.transoperability.org/
Concept DOI: https://doi.org/10.5281/zenodo.25637843
Previous published versions: v1.0.0 (`10.5281/zenodo.25637844`), v1.0.1 (`10.5281/zenodo.25639017`), v1.0.2 (`10.5281/zenodo.25641007`), v1.0.3 (`10.5281/zenodo.25643818`)
Revision: 1.0.4 (26 December 2026)

## Scope
Single-wide stacks (one block per layer, no counterweights). Overhang denotes the reach `x_1` of the top block only; lower blocks may reach further when upper blocks act as counterweights.

## Contents
- `paper/main.tex` — LaTeX manuscript source
- `paper/main.pdf` — compiled PDF (5 pages A4)
- `verification/verify_release.py` — independent pure-rational verifier (`fractions.Fraction`)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md` — archive records
- `SHA256SUMS` — SHA-256 checksums for all release files

## Verification
```sh
python3 -I -B verification/verify_release.py
```
Expected stdout (also identical under `-I -O -B`):
```text
LENGTH_HETERO_PASS thm1=48 thm2=12 gen_swap=12 thm3=13 table=4 neg_ctrl=3
```
Unknown CLI arguments exit with status 2.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25645806
