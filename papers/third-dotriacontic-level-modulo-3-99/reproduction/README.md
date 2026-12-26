# The Third Dotriacontic Level Modulo $3^{99}$

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)  
**Websites:** https://www.transoperability.com/ · https://www.transoperability.org/  
**Version:** 1.0.0 · 22 December 2026

## Contents
- `paper/main.pdf`: 3-page A4 manuscript.
- `paper/main.tex`: LaTeX source.
- `paper/fig1_dotriacontic_3p99.pdf`: Vector figure of the top four active valuation profiles.
- `paper/generate_fig.py`: Pure-`pathlib` matplotlib generator script.
- `verification/verify_mod171792506910670443678820376588540424234035840667_dotriacontic.py`: Read-only pure-stdlib exact verifier (`math`, `sys`).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproducing the Verification
```bash
python3 -I -B verification/verify_mod171792506910670443678820376588540424234035840667_dotriacontic.py
python3 -I -B -O verification/verify_mod171792506910670443678820376588540424234035840667_dotriacontic.py
python3 -I -B verification/verify_mod171792506910670443678820376588540424234035840667_dotriacontic.py --mutate 1
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25540532
