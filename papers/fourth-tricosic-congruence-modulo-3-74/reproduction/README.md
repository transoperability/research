# The Fourth Tricosic Congruence Modulo 3^74 (v1.0.1)

Exact 3-adic verification package for the fourth and final level ($M_Y = 3^{74}$, $M_D = 3^{71}$, modulo $81$) of the four-level tricosic window ($m = 23$) of $y(\sigma) = (1 + \sigma/2 + 54 Q(\sigma))^{1/2}$.

## Contents

- `paper/main.pdf`: Compiled A4 manuscript (Version 1.0.1)
- `paper/main.tex`: LaTeX source
- `paper/generate_fig.py` and `paper/fig1_tricosic_3p74.pdf`: Figure generation script and output (no `os` import)
- `verification/verify_mod202755595904452569706561330872953769_tricosic.py`: Standalone read-only verifier (Python stdlib only: `fractions`, `math`, `sys`)
- `SHA256SUMS`: SHA-256 digests for all 9 payload files

## Reproduction

```bash
python3 -I -B verification/verify_mod202755595904452569706561330872953769_tricosic.py
python3 -I -B -O verification/verify_mod202755595904452569706561330872953769_tricosic.py
```

Both modes print `passed=86 failed=0` with exit code `0` and identical output (stdout SHA-256 `aa3dba6a88b8d4102cdcb0ac8f99b4519d4576d20e9a65682fece0c375a193a1`). Negative controls `--mutate 1` (alias `--negative`), `--mutate 2`, and `--mutate 3` each exit with status `1` (`passed=85 failed=1`); unknown or out-of-range flags exit with status `2`.

Concept DOI: https://doi.org/10.5281/zenodo.25540688
Previous version (v1.0.0): https://doi.org/10.5281/zenodo.25540689

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25618830
