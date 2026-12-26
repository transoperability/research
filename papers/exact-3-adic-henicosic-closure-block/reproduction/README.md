# MOD10301051460877537453973547267843-HENICOSIC

Exact 3-adic henicosic closure of the normalized quartic Hensel root modulo $3^{65} = 10301051460877537453973547267843$ (opening level of the henicosic window $m = 21$, mod $3$), with quadratic block-size upgrade to $B = 3^{14} = 4782969$.

## Author
Henry Chan Jung
B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326
https://www.transoperability.com/ · https://www.transoperability.org/

## Contents
- `paper/main.tex` — LaTeX source (5 pages, A4)
- `paper/main.pdf` — compiled PDF manuscript
- `paper/fig1_henicosic_3p65.pdf` — Figure 1 (`Q_3(sigma)^21 mod 3` Freshman's Dream support)
- `paper/generate_fig.py` — Figure 1 generator script
- `verification/verify_mod10301051460877537453973547267843_henicosic.py` — read-only exact rational verifier (59 checks, pure stdlib)
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.md`, `SHA256SUMS`

## Verification
Run:
```bash
python3 -I -B verification/verify_mod10301051460877537453973547267843_henicosic.py
```
Expected: `passed=59 failed=0` (exit code `0`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25538877
