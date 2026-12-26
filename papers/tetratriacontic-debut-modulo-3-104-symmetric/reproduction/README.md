# The Tetratriacontic Debut Modulo 3^104

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Web: https://www.transoperability.com/ · https://www.transoperability.org/
Version: 1.0.1 · 25 December 2026
Concept DOI: https://doi.org/10.5281/zenodo.25541696
Prior v1.0.0 record: https://doi.org/10.5281/zenodo.25541697

## Contents
- `paper/main.pdf`: 6-page A4 typeset manuscript.
- `paper/main.tex`: LaTeX source (v1.0.1).
- `paper/generate_fig.py`: Figure 1 generator (`matplotlib`, `pathlib`).
- `paper/fig1_tetratriacontic_3p104.pdf`: Vector valuation profile figure.
- `verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py`: Standalone read-only pure-stdlib Python verifier (`fractions`, `sys` only; zero `math`, zero floats, zero `assert`, zero `eval`/`exec`, zero file writes).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py
python3 -I -B -O verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py
python3 -I -B verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py --skip-b
python3 -I -B verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py --negative
python3 -I -B verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py --mutate 1
python3 -I -B verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py --mutate 2
python3 -I -B verification/verify_mod41745579179292917813953351511015323088870709282081_tetratriacontic.py --mutate 3
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25616599
