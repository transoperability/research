# Root-Neighbor Cycle Excess and Pure-Module Peeling Collapse in Average-Degree-Equalized Coalition Games

- **Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)
- **Affiliation:** B2AGI · TRANSOPERABILITY, Seoul, South Korea
- **Web:** https://www.transoperability.com · https://www.transoperability.org
- **Based on:** Concept DOI `10.5281/zenodo.24763403` (prior v1.0.2: `10.5281/zenodo.24984697`)
- **Version:** 1.0.0 (December 17, 2026)

## Contents
- `main.tex`: LaTeX manuscript source.
- `SELF-24763403-H42_1.0.0.pdf`: Compiled 3-page A4 manuscript PDF.
- `verify_cyclic_module_avg_eq.py`: Pure-integer / `fractions.Fraction` verifier (zero floats, zero divisions, zero asserts).

## Verification
```bash
python3 -I -B verify_cyclic_module_avg_eq.py
python3 -I -B -O verify_cyclic_module_avg_eq.py
```
Expected output:
`INVARIANCE_CHECKS=168 GRID_CHECKS=240 INSTANCE_CHECKS=9 NEG_CONTROLS=2 STATUS=PASS_ALL`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25395666
