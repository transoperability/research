# Recovering an Absolute Lens Distance from Four Finite Stellar Annuli

- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)
- **Websites**: https://www.transoperability.com/ · https://www.transoperability.org/
- **Version**: 1.0.1 (December 2026)
- **DOI**: https://doi.org/10.5281/zenodo.25556602
- **Previous version**: https://doi.org/10.5281/zenodo.25543672 (v1.0.0; concept: https://doi.org/10.5281/zenodo.25543671)

## Contents

- `Jung_2026_finite-annular-lens-distance.pdf` — Compiled A4 manuscript (5 pages, 3-pass `pdflatex`).
- `paper/main.tex` — Standalone LaTeX manuscript source.
- `verification/verify_finite_annular_distance.py` — Standalone exact rational (`fractions.Fraction`) verification script (standard library only, zero floats, stdout-only, zero filesystem writes, no subprocesses).
- `CHANGELOG.md` — Summary of changes from Version 1.0.0.
- `RUN_RECORD.md` — Build and dual-mode verification log.
- `SHA256SUMS.txt` — SHA-256 checksums for all archive files (excluding itself).

## Reproducibility

Verify checksums:

```bash
sha256sum -c SHA256SUMS.txt
```

Run the verifier in both isolated modes and compare stdout (must be byte-identical, exit code 0), then run the negative boundary control (must exit with code 2):

```bash
python3 -I -S -B -W error verification/verify_finite_annular_distance.py
python3 -O -I -S -B -W error verification/verify_finite_annular_distance.py
python3 -I -S -B -W error verification/verify_finite_annular_distance.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25556602
