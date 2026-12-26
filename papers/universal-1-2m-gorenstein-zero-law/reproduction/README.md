# SELF-W2-P01-OQ70 (1.0.0)

**Title:** The Universal $1-2m$ Gorenstein Zero Law and the $m=3$ Twin-Peak Midpoint Crater on the Bounded Branches of $\langle x-d, x-w, \dots, x+w \rangle$

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: `0009-0007-6512-3326`)

## Contents
- `paper/main.tex` — LaTeX manuscript source (4 US Letter pages, TikZ figure, tables, Open Questions, references)
- `paper/main.pdf` — Compiled PDF manuscript
- `verification/verify_self_w2_p01_oq70.py` — Pure-integer Python verification script (`sys` only; zero floats, zero `/`, `//`, `%`, zero `assert`s)
- `SHA256SUMS.txt` — SHA-256 digests of the packaged files

## Reproducing Verification
```bash
python3 -I -B verification/verify_self_w2_p01_oq70.py
python3 -I -B -O verification/verify_self_w2_p01_oq70.py
python3 -I -B verification/verify_self_w2_p01_oq70.py --negative
```
Standard and `-O` runs produce byte-identical output and exit with code `0` (`7/7 PASS`, 29 checked instances). The `--negative` control shifts each predicted residue or target value by `1` and exits with code `1` (`0/7 PASS`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468127
