# A Short Proof of the Lóczi–Ketcheson Dispersion Bound and Its Extremal Measures

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Websites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0` (December 26, 2026)

## Attribution

Conjecture 11.14 ($r_2 \le (2/5)r_1^2$) was posed by Lajos Lóczi and David I. Ketcheson (`arXiv:2612.25594v1`) and **proved first** by Haobo Ma and Wenlin Zhang (`doi:10.5281/zenodo.25617247`, December 25, 2026), who also derived $r_1 = -A$ and $r_2 = 2A^2 - 3B - C$, the sharp bounded-density multiplier, the sum rule, and $N \le 5$. This paper classifies all equality cases among arbitrary probability measures on $\mathbb{R}/\mathbb{Z}$ ($w = 1$ and the equal combs of $m \ge 1$ point masses) via a short change-of-variable proof of $A^2 \le 5B$.

## Contents

- `dispersion_extremal_measures_1.0.0.pdf` — Compiled manuscript.
- `paper/main.tex` — LaTeX source.
- `paper/fig_extremal_comb.png` — Figure showing extremal comb potentials ($m=1, 2$).
- `code/independent_check.py` — Verifier of record (Python 3 stdlib, exact `Fraction` arithmetic).
- `code/verify_r2_bound.py`, `code/verify_r2_bound.c` — Complementary dual-mode verification suite (`FNV1A_64=19605b42b0219852`).
- `code/make_figure.py` — Script generating `paper/fig_extremal_comb.png`.
- `lean/LocziKetchesonAlgebra.lean` — Reference Lean 4 file covering integer identities, finite sums, and the final deduction from assumed inequalities only (does not formalize Conjecture 11.14; not re-executed during packaging because `lean` is not installed in this environment).
- `CITATION.cff`, `CHANGELOG.md`, `SHA256SUMS`.

## Reproducing the Verification

```bash
python3 -I code/independent_check.py 3000
python3 -I -S -B code/verify_r2_bound.py
gcc -std=c99 -O3 -Wall -Wextra -Werror -Wno-format-truncation -pedantic code/verify_r2_bound.c -o /tmp/vr2 && /tmp/vr2
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25636345
