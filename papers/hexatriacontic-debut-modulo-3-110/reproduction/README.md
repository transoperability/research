# The Hexatriacontic Layer Modulo 3^110 (v1.0.1)

Reproduction archive for Henry Chan Jung, *The Hexatriacontic Layer Modulo 3^110: Promotion to the B_23 Engine (v_3 = 114), Modulo-9 Resolution of Q_9(sigma)^36 (10/48), and Twin-Gap Closure of Q_81(sigma)^35 (50/50)* (Concept DOI: `10.5281/zenodo.25541010`, previous version v1.0.0: `10.5281/zenodo.25541011`).

## Contents
- `paper/main.tex`, `paper/main.pdf`: LaTeX source and compiled 3-page A4 PDF.
- `paper/generate_fig.py`, `paper/fig1_hexatriacontic_3p110.pdf`: Figure 1 script (`pathlib` only, no `os` import) and PDF output.
- `verification/verify_mod30432527221704537086371993251530170531786747066637049_hexatriacontic.py`: Standalone read-only pure-Python verifier (`math`, `sys` only).
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify_mod30432527221704537086371993251530170531786747066637049_hexatriacontic.py
python3 -I -B -O verification/verify_mod30432527221704537086371993251530170531786747066637049_hexatriacontic.py
```
Both modes exit `0` with identical output (`PASSED=82 FAILED=0`, `VERIFY_STATUS=PASS`, stdout SHA-256 `1109c6367ca327aedc43b1cf2ae021685cbd1a92ad6c7b1f15022d4751224067`). Negative controls `--mutate {1,2,3}` exit `1`; invalid arguments (`--mutate 99`, `--mutate x`, `--bogus`) exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618730
