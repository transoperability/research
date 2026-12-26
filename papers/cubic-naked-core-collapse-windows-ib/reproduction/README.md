# Cubic Naked-Core Collapse Windows and I_b-Side Local-Star Immunity for Complete Split Hub Clusters under avg-EQ

- **Author:** Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326), B2AGI · TRANSOPERABILITY
- **Version:** 1.0.2 (2026-12-23; revised following post-release review of v1.0.1)
- **Concept DOI:** `10.5281/zenodo.25314066`
- **Previous version (v1.0.1):** `doi:10.5281/zenodo.25548619`

## Contents
- `Jung_2026_split-sab-avg-eq_1.0.2.pdf` — Compiled manuscript (A4).
- `main.tex` — LaTeX source.
- `verify_split_sab_avg_eq.py` — Standalone pure-rational/integer verifier enumerating **all nonempty coalitions** (`GRID_CHECKS=1536`, `INSTANCE_CHECKS=9`, `NEG_CTRL_CHECKS=2`, `STATUS=PASS`; supports `--negative`).
- `CITATION.cff` — Citation metadata (placeholder DOI `10.5281/zenodo.25584618` prior to Zenodo deposit).
- `CHANGELOG.md` — Summary of changes from v1.0.0 to v1.0.2.
- `SHA256SUMS` — Cryptographic checksums.

## Reproduction
```bash
python3 -I -B verify_split_sab_avg_eq.py
python3 -I -B -O verify_split_sab_avg_eq.py
python3 -I -B verify_split_sab_avg_eq.py --negative
```

Expected exit codes: `0` for normal and `-O` runs (`STATUS=PASS`), `1` for `--negative` (`STATUS=FAIL`).

Concept DOI: https://doi.org/10.5281/zenodo.25314066
Previous version (v1.0.1): https://doi.org/10.5281/zenodo.25548619

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25584618
