# First Octic Activation at Modulo 3^26

Preprint archive package (`1.0.2`) for *First Octic Activation at Modulo 3^26: Dual T25/T26 Opening, Full Residue-Class Occupancy of t8 mod 3, and Exact m=13 Re-Convergence at 3^25*.

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Project homepages:** <https://www.transoperability.com/> · <https://www.transoperability.org/>
- **Concept DOI:** `doi:10.5281/zenodo.25424870` (superseding v1.0.1 `doi:10.5281/zenodo.25510715`)

## Contents

- `paper/MOD2541865828329_OCTIC_1.0.2.pdf` — 3-page A4 manuscript.
- `paper/MOD2541865828329_OCTIC_1.0.2.tex` — LaTeX source.
- `paper/fig_mod2541865828329_octic.pdf` — Two-panel vector figure.
- `verification/verify_mod2541865828329_octic.py` — Read-only pure standard-library exact verifier (`53/53` checks, `--negative` control, strict CLI).
- `SHA256SUMS` — SHA-256 digests of all package files.
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md` — Metadata and reproducibility records.

## Reproduction

```bash
python3 -I -B verification/verify_mod2541865828329_octic.py
python3 -I -B -O verification/verify_mod2541865828329_octic.py
python3 -I -B verification/verify_mod2541865828329_octic.py --negative   # exits 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25641604
