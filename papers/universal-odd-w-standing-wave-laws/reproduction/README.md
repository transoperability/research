# SELF-W2-P01-OQ74 (1.0.0)

**Title:** Universal Odd-$w$ Standing-Wave Laws and the Even-$w$ Apex Parity Theorem for $\langle x-d, x-w, \dots, x+w \rangle$

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)

## Contents
- `paper/main.pdf`: 4-page typeset US Letter manuscript
- `paper/main.tex`: LaTeX source with native TikZ figures
- `verification/verify_self_w2_p01_oq74.py`: Standalone pure-integer verification script (`sys` only; zero floats, zero division or modulo operators, zero `assert` statements)

## Verification
Run:
```bash
python3 -I -B verification/verify_self_w2_p01_oq74.py
python3 -I -B -O verification/verify_self_w2_p01_oq74.py
python3 -I -B verification/verify_self_w2_p01_oq74.py --negative
```
Expected: standard and `-O` runs exit with code `0` and produce byte-identical output (`6/6 PASS`); `--negative` exits with code `1` (`0/6 PASS`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25468301
