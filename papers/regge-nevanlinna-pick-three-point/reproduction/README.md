# Three-Point Nevanlinna–Pick Bounds for Regge Trajectories

- **Version**: `1.0.8` (January 2, 2027) · Pages: 9 (A4)
- **Author**: Henry Chan Jung, B2AGI · TRANSOPERABILITY (`https://www.transoperability.com`, ORCID `0009-0007-6512-3326`)
- **Keywords**: Regge trajectories, Nevanlinna-Pick positivity, Schur-Pick determinant, multi-shift hierarchy, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT
- **License**: `CC-BY-4.0`
- **Primary Reference**: Avik Banerjee, Debsubhra Chakraborty, Rick S. Gupta, and Tejaswini Majumdar, *Duality shapes Regge trajectories: Convexity and Nevanlinna–Pick positivity*, `arXiv:2612.35453v1` `[hep-th]` (TIFR/TH/26-40, December 21, 2026).

## Contents

- `paper/main.tex` — LaTeX source of the manuscript (including Figure 1 in TikZ, Section 5 on general-$n$ parity factorization, endpoint order, and Corollary 6 for any deleted index).
- `paper/regge_nevanlinna_pick_three_point_1.0.8.pdf` — Compiled A4 PDF (9 pages, 127,592 bytes, SHA-256 `2f0c7e39a0fde51953e9096ffee3d78ab1aba4d6fb28bb3e1818c30891bcc625`).
- `evidence/verify_regge_pick.py` — Standalone, read-only exact `Fraction` verifier (Python 3 standard library only, zero floats, zero `assert`, zero `/`, `//`, or `%` AST operators). Gates `G0A`, `G2A`–`G2D`, `G2F`–`G2G`, `G3A`–`G3E`, `G4D`–`G4E`, and `G5A`–`G5B` check claims in the manuscript. Groups `G1`, `G2E`, and `G4A`–`G4C` are exploratory companion checks (in particular, `G4A`–`G4C` perform exploratory PDG mass-input audits) and are not claimed as theorems in the paper.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction

```bash
python3 -I -S -B -W error evidence/verify_regge_pick.py
python3 -I -S -B -O -W error evidence/verify_regge_pick.py
python3 -I -S -B -W error evidence/verify_regge_pick.py --negative
python3 -I -S -B -W error evidence/verify_regge_pick.py --mutate 1
sha256sum -c SHA256SUMS
```

## Identifiers

- Concept DOI (all versions): https://doi.org/10.5281/zenodo.25613896
- Previous version 1.0.7 DOI: https://doi.org/10.5281/zenodo.25777517
- Previous version 1.0.6 DOI: https://doi.org/10.5281/zenodo.25744912
- Previous version 1.0.5 DOI: https://doi.org/10.5281/zenodo.25702449
- Previous version 1.0.4 DOI: https://doi.org/10.5281/zenodo.25688440
- Previous version 1.0.2 DOI: https://doi.org/10.5281/zenodo.25683364
- Previous version 1.0.1 DOI: https://doi.org/10.5281/zenodo.25621288
- Initial version 1.0.0 DOI: https://doi.org/10.5281/zenodo.25613897

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25875851
