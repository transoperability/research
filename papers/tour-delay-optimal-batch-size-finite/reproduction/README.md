# Exact Thresholds and Capacity Bounds in Fixed-Tour Meal-Delivery Batching

Follow-up study (`1.0.1`, updated after post-release review; Concept DOI `10.5281/zenodo.25421567` for all versions) extending the baseline fixed-tour meal-delivery batching note (`doi:10.5281/zenodo.25078528`).

## Contents
- `paper/main.tex`: LaTeX source of the manuscript (SHA-256 `141a2f0b73e8a7f6ddc54114e10ee99ec5f533559167f1b9c59cfcadcc90d003`).
- `paper/main.pdf`: Deterministic compiled PDF, A4, 5 pages (`SOURCE_DATE_EPOCH=1798761600`, SHA-256 `3c24dc7e2e8d15178a8d94b2ed2449c2e0598a6b5b83b04b297584a626cc853b`).
- `verification/verify.py`: Pure-rational (`fractions.Fraction`) exact verifier with AST purity (`0/0/0/0/0`), direct `__file__` AST reading (Python 3.14 safe), fail-closed CLI, and `--negative` tamper suite.
- `verification/expected.txt`: Expected output from `verify.py`.
- `CITATION.cff`: Machine-readable citation metadata.
- `CHANGELOG.md`: Summary of revisions from 1.0.0 to 1.0.1.
- `RUN_RECORD.txt`: Build and verification record.
- `SHA256SUMS`: SHA-256 checksums for all archive members.

## Verification
```bash
sha256sum -c SHA256SUMS
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421568

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25862708
