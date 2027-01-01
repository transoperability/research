# Sub-greedy complementation duality, triangular deficit bounds, and c-bounded adjunction in unitary practical numbers

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID `0009-0007-6512-3326`)
- **Version:** `1.0.2` (1 January 2027)
- **Prior published record:** `10.5281/zenodo.25421757` (concept: `10.5281/zenodo.25315507`)
- **Based on:** `10.5281/zenodo.24750817` (v1.0.1: `10.5281/zenodo.24981568`)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript establishing complementation duality, exact sub-greedy reduction, forced-window and triangular deficit lower bounds, $c$-bounded block-adjunction upper bounds, carry-over thresholds with $c \ge 3$ sufficiency, and primorial separations for $k=2,\dots,7$.
- `evidence/verify.py`: Pure-integer (`0` floats, `0` divisions, `0` asserts) deterministic verification script.
- `evidence/verify_report.json`: Generated verification output (`8,005` bytes).
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`: Metadata and integrity manifest.

## Verification
```bash
python3 -I -B evidence/verify.py
python3 -I -B -O evidence/verify.py
sha256sum -c SHA256SUMS
```

Prior published record: https://doi.org/10.5281/zenodo.25421757

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25861402
