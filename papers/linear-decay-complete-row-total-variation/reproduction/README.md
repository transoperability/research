# Linear-in-delta Decay of Complete-Row Total Variation for the Implication Gate on the Noisy Two-Dimensional Grid

**Version:** 1.0.4
**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY)
**ORCID:** 0009-0007-6512-3326
**Links:** https://www.transoperability.com/ · https://www.transoperability.org/

## Summary

This package proves the exact small-noise scaling order of the complete-row total-variation decay rate for the entire asymmetric implication orbit $\{x\Rightarrow y, y\Rightarrow x, x\wedge\neg y, \neg x\wedge y\}$ on the noisy two-dimensional directed triangular grid with edge noise $\mathrm{BSC}(\delta)$, $\delta \in (0,1/2)$, and identity one-parent boundary vertices (the model of Fritschek and Schaefer, arXiv:2612.34641v1). For all $k \ge 0$ and all $\delta \in (0,1/2)$:

$$(1-2\delta)^k \le \Delta_k \le \frac{8+4\delta+2\delta^2}{3\delta^3(1-\delta)^4}(1-\delta)^k.$$

This advances the linear-in-$\delta$ scaling question for implication beyond the $1-2\delta^2$ bound reported in the abstract of Fritschek and Schaefer (arXiv:2612.34641v1; full-text comparison of exact question numbering and weight-family provenance remains to be done). The corresponding small-noise scaling for NAND/NOR, closing the factor-of-two gap between $\delta$ and $2\delta$, vertex-varying gates, and dimension $d \ge 3$ remain open.

## Contents

- `implication_linear_decay_1.0.4.pdf` — Compiled manuscript (A4)
- `paper/main.tex` — LaTeX source of the manuscript
- `figures/bernstein_slack_minima.pdf` — Plot of all 9 slack polynomials and small-$\delta$ zoom showing sharpness of $c=1$
- `figures/tv_decay_curves.pdf` — Complete-row TV curves (IEEE-754 double precision) and certified linear decay-rate band
- `code/verify_implication_linear_decay_exact.py` — Pure exact rational Python verifier (zero `float`, `assert`, `try`, `/`, `//`, `bit_count`; audited by `code/ast_audit.py`)
- `code/ast_audit.py` — Self-contained AST hygiene audit for `verify_implication_linear_decay_exact.py`
- `code/verify_implication_linear_decay_c99.c` — Float-free ISO C99 verifier matching Python bit-for-bit (`TOTAL_FNV1A_64=fe8141693424fd97`)
- `code/exact_tv_grid_check.py` — IEEE-754 double-precision complete-row TV checker for $k=1\dots 11$ (requires NumPy; tolerance $10^{-12}$; exact rational certification is Suite C in `verify_implication_linear_decay_exact.py`)
- `data/exact_tv_table.csv` — Complete-row TV values (IEEE-754 double precision, tolerance $10^{-12}$) produced by `exact_tv_grid_check.py`; exact rational certification is Suite C
- `lean/implication_linear_decay_proof.lean` — Lean 4 proof source (externally checked with Lean 4.35.0 `-DwarningAsError=true`, 0 `sorryAx`, standard axioms only; Lean compiler is not installed in the packaging environment, so it was not re-run during packaging)
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`

## Reproduction

```bash
# AST hygiene audit of the exact rational Python verifier
python3 -I -B code/ast_audit.py

# Pure exact rational Python verifier (dual-mode)
python3 -I -S -B -W error code/verify_implication_linear_decay_exact.py
python3 -I -S -B -O -W error code/verify_implication_linear_decay_exact.py
python3 -I -S -B -W error code/verify_implication_linear_decay_exact.py --negative 1
python3 -I -S -B -W error code/verify_implication_linear_decay_exact.py --negative 2
python3 -I -S -B -W error code/verify_implication_linear_decay_exact.py --negative 3

# Float-free ISO C99 verifier
gcc -std=c99 -O3 -Wall -Wextra -Werror code/verify_implication_linear_decay_c99.c -o verify_c99
./verify_c99
gcc -std=c99 -O1 -g -Wall -Wextra -Werror -fsanitize=undefined code/verify_implication_linear_decay_c99.c -o verify_c99_ubsan
./verify_c99_ubsan

# IEEE-754 double-precision complete-row TV evolution (k=1..11, requires NumPy)
python3 code/exact_tv_grid_check.py data/exact_tv_table.csv
```

Concept record: https://doi.org/10.5281/zenodo.25559056

Prior published versions:
- v1.0.0: https://doi.org/10.5281/zenodo.25559057
- v1.0.1: https://doi.org/10.5281/zenodo.25607773
- v1.0.2: https://doi.org/10.5281/zenodo.25617567
- v1.0.3: https://doi.org/10.5281/zenodo.25622384

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638012
