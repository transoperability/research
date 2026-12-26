# Unimodal Mean-MAD Bounded-Support Risk Envelopes (SELF-24961794-H12)

- **Version:** `1.0.0` (16 December 2026)
- **Status:** `EXTERNAL RELEASE: HOLD`
- **Companion to Concept DOI:** `10.5281/zenodo.24961794`
- **Author:** Jaeho Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Contents
- `paper/main.tex` — LaTeX manuscript
- `paper/main.pdf` — Compiled 4-page PDF
- `verification/verify_release.py` — Pure-rational (`fractions.Fraction`) verifier
- `CITATION.cff` — Citation metadata
- `SHA256SUMS` — SHA-256 checksums for all release files

## Clean-Room Verification
```bash
python3 -I -B verification/verify_release.py
python3 -I -B -O verification/verify_release.py
```
Expected output (identical under both flags):
```
UNIMODAL_MAD_PASS phi_uni=3/128 emax_uni=3/4 emax_gap=1/12 emin_uni=1/4 cvar1=11/18 cvar2=11/16 cvar3=7/8 neg_ctrl=3/3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25623245
