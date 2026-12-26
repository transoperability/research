# The Third Hentriacontic Level Modulo 3^96

Exact determination and verification package for the third hentriacontic level ($m \le 31$, $0 \le k \le 119$) of the 3-adic Hensel power series modulo $M_Y = 3^{96}$ ($M_D = 3^{93}$) under the locked $B_{20} = 3^{20}$ harmonic block engine.

## Author
Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
- https://www.transoperability.com/
- https://www.transoperability.org/

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript source and compiled 4-page PDF.
- `paper/generate_fig.py`, `paper/fig1_hentriacontic_3p96.pdf`: Reproducible figure script (`pathlib.Path`, zero `import os`) and valuation-profile figure.
- `verification/verify_mod6362685441135942358474828762538534230890216321_hentriacontic.py`: Read-only pure-stdlib Python verifier (64/64 checks, dual-mode `-I -B` vs `-I -B -O` identical, 3/3 mutation tests rejected).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`: Metadata and exact run logs.

## Verification
```bash
python3 -I -B verification/verify_mod6362685441135942358474828762538534230890216321_hentriacontic.py
python3 -I -B -O verification/verify_mod6362685441135942358474828762538534230890216321_hentriacontic.py
```
Expected stdout SHA-256: `4da5a519fae52bf6b63bbe707251d1d0d61d7a87f7405bc35591ba18c65c90ed` (`PASSED=64 FAILED=0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25513254
