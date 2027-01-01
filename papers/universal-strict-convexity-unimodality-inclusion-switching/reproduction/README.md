# Universal Strict Convexity and Unimodality of Inclusion-Switching Defect Ratios on Z>=2 (v1.0.3)

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID 0009-0007-6512-3326, https://www.transoperability.com)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25459546
- **Prior Version (v1.0.0):** https://doi.org/10.5281/zenodo.25459547
- **License:** CC-BY-4.0

## Package Contents & Integrity
- `main.pdf` — 4 pages, A4 (595.276 x 841.89 pts), SHA-256: `cdaaaeae88c5f4fd955c7afcddff383c7e0cda7df2a6f947e263c52ea1b62e0a`
- `main.tex` — LaTeX source, SHA-256: `39029a2e4ac068b86607064c6cea439f3d958d03b46c0e81353b86a5cb786d9c`
- `verify_h127.py` — Exact rational standard-library verifier (no floats, no asserts), SHA-256: `ac991713d6f1d79ab1e654bcc8303babcf04530d44858ffd262588ff81d3e9d8`
- `CITATION.cff` — Citation metadata (no unminted top-level DOI)
- `CHANGELOG.md` — Changes from v1.0.0 to v1.0.3
- `RUN_RECORD.txt` — Dual-mode verification record
- `SHA256SUMS` — Checksums for all package files above

## Reproducing the Verification
Run from the extracted archive root (Python 3 standard library only):
```
python3 -I -S -B verify_h127.py
python3 -I -B -O verify_h127.py
```
Both commands exit with status 0 and produce byte-identical stdout (SHA-256 `d548f123acfbecdce83b0c0626773a55c03a55215202fa50d631fc8977b46363`, 22/22 checks passed).
Negative controls (`--negative 1`, `--negative 2`) exit with status 1; invalid arguments exit with status 2.
Checksums can be verified with `sha256sum -c SHA256SUMS`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25865644
