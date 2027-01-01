# Forward-Difference Breakdown and Half-Slope Law for Blow-Up Defect Ratios

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: https://orcid.org/0009-0007-6512-3326, https://www.transoperability.com)
- **Version:** 1.0.7 (January 1, 2027)
- **Concept DOI:** https://doi.org/10.5281/zenodo.25464255
- **Previous published version (v1.0.6):** https://doi.org/10.5281/zenodo.25818171
- **Earlier published version (v1.0.5):** https://doi.org/10.5281/zenodo.25808490
- **Earlier published version (v1.0.4):** https://doi.org/10.5281/zenodo.25803071
- **Earlier published version (v1.0.3):** https://doi.org/10.5281/zenodo.25792969
- **Earlier published version (v1.0.2):** https://doi.org/10.5281/zenodo.25787036
- **Earlier published version (v1.0.1):** https://doi.org/10.5281/zenodo.25484432
- **Earlier published version (v1.0.0):** https://doi.org/10.5281/zenodo.25464256
- **Follow-up refutation of the length-11 trigger law:** https://doi.org/10.5281/zenodo.25564896
- **License:** CC-BY-4.0

## Paper Parity

- `main.pdf`: 5 pages, A4 (`595.276 x 841.89 pts`), SHA-256 `6b7ac6cdafa622bdc44ac27fe324449b83e0d6e72c352117bd2319fd62c0c815`
- `main.tex`: SHA-256 `e38a743206f5af770120d4b3ef8e5aa0503bd16af794ecec169a2eafa2e9aca5`

## Contents

- `main.pdf` — Compiled A4 manuscript PDF (5 pages).
- `main.tex` — LaTeX source file.
- `fig1_h134.png` — Two-panel 300 DPI figure (length-11 sawtooth profile on `6 <= m <= 26` and four-plateau offset staircase).
- `verify_h134.py` — Pure standard-library exact-rational verifier (`fractions.Fraction`, `math`, `sys`; zero floats, zero asserts, read-and-print only).
- `RUN_RECORD.txt` — Recorded verification outputs, exit codes, and SHA-256 summary.
- `CITATION.cff` — Machine-readable citation metadata.
- `CHANGELOG.md` — Version history.
- `SHA256SUMS` — SHA-256 checksum manifest for all package files.

## Verification

Run the standalone exact-rational verifier in both standard and optimized isolated modes:

```bash
sha256sum -c SHA256SUMS
python3 -I -S -B verify_h134.py
python3 -I -B -O verify_h134.py
```

Both invocations produce byte-identical output ending with `SUMMARY: 9/9 checks PASSED`. Running with `--negative` injects a corrupted expected window at `m=9` and exits with code `1`; an unrecognized flag exits with code `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25859815
