# Modular Dichotomy, Odd-Generator Rigidity (e <= t + 2), and the Exact Drop-2 Ceiling (e <= max(t + 2, 2t - 1)) for Numerical Semigroups on Positive Syzygy Boxes

- **Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** 1.0.0
- **DOI:** `10.5281/zenodo.25466900`
- **Previous version:** `10.5281/zenodo.25456676`
- **License:** CC-BY-4.0

## Contents

- `drop2duality_1.0.0.pdf` — Compiled manuscript (with Figure 1 and Table 1).
- `main.tex` — Complete LaTeX source.
- `fig_drop2duality.pdf` — Vector Figure 1 (2-panel phase diagram and palindromic hole comparison).
- `verify_drop2duality.py` — Standalone exact-rational verifier (`fractions.Fraction` and `sys` only; zero floats; zero `assert` statements).
- `CITATION.cff` — Machine-readable citation metadata.
- `README.md` — This file.
- `SHA256SUMS.txt` — SHA-256 checksum manifest.

## Reproducing the Exact Verification

Run with Python 3.9+ (no third-party packages required):

```bash
python3 -I -S -B verify_drop2duality.py
python3 -I -S -B -O verify_drop2duality.py
python3 -I -S -B verify_drop2duality.py --full
python3 -I -S -B verify_drop2duality.py --negative
```

- Default mode (`-I -S -B` and `-I -S -B -O`): exits `0`, produces byte-identical stdout, and emits empty stderr. Verifies all 784 primitive numerical semigroups with `g_F <= 16` (4,982 generator pairs, 1,396 Drop-2 pairs), the Type I odd-generator family `T_t` (`t = 1..10`), the Type II even-generator family `S_r` (`r = 3..10`), and exact Q-rank Cauchy–Lorentz Gram matrices (26 rank-0 ceiling holes vs. 20 full-rank surviving weights).
- Full mode (`--full`): additionally verifies all 5,343 primitive numerical semigroups with `g_F <= 21` (1,314 `(t=3, e>=6)` generator pairs, all satisfying `Delta >= 3`).
- Negative control (`--negative`): exits `2`, catching the Type II even-generator breach of `e <= t + 2` at `S_4 = <8,9,10,11,13,14,15>` (`e = 7, t = 4, m = 8, Delta_8 = 2`).

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466900
