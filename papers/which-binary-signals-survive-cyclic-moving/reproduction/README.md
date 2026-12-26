# Which Binary Signals Survive a Cyclic Moving Average? A gcd Criterion and Its Worst Collisions

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.0` (December 2026)  
**Placeholder DOI:** `10.5281/zenodo.25524544`  
**License:** `CC-BY-4.0`

## Overview

This package contains the manuscript, standalone exact-rational verification script, figure-generation script, citation metadata, and execution record for *Which Binary Signals Survive a Cyclic Moving Average? A gcd Criterion and Its Worst Collisions*.

For the cyclic moving-sum operator $H_{N,W} : \{0,1\}^N \to \mathbb{Z}_{\ge 0}^N$ with $d = \gcd(N, W)$ and $m = N/d$, the paper proves the general $\gcd(N,W)=1$ injectivity criterion, an explicit $O(N)$ telescoping rational inverse when $d = 1$, the complete monochromatic-class fiber classification $|H_{N,W}^{-1}(H_{N,W}(x))| = \binom{a(x)+b(x)}{a(x)}$, exact closed-form image cardinality $(2^m - 1)^{d-1}(2^m + d - 1)$, uniquely recoverable input count $2(2^m - 1)^d - (2^m - 2)^d$, maximum collision class $\binom{d}{\lfloor d/2 \rfloor}$, and the asymptotic dichotomy between worst-case and global Bayes decoding error.

## Package Contents

- `cyclic_moving_sum_1.0.0.pdf` — Compiled 8-page manuscript (0 LaTeX warnings, 0 overfull/underfull boxes).
- `main.tex` — Complete LaTeX source for the manuscript.
- `fig_cyclic_sum.pdf` — Two-panel vector figure (regime dichotomy and complete fiber-size histogram for $(12, 6)$).
- `verify_cyclic_moving_sum.py` — Standalone exact-rational verifier (`collections`, `fractions`, `itertools`, `math`, `sys` only; zero floating-point arithmetic, zero `assert`, read-and-print only).
- `raw/make_fig_cyclic_sum.py` — Reproducible matplotlib script that generates `fig_cyclic_sum.pdf` (not invoked by the verifier).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification commands, stdout digest, and build summary.
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Reproducing the Exact Verification

Run the verifier in both standard and optimized isolated modes (Python 3.9+ standard library only):

```bash
python3 -I -B verify_cyclic_moving_sum.py > out_std.txt
python3 -I -B -O verify_cyclic_moving_sum.py > out_opt.txt
diff -u out_std.txt out_opt.txt
```

Both commands exit with status `0`, empty stderr, and byte-identical stdout (SHA-256 `97de761f7b1c964388b526c3e5848a40ba0c7d40a13e485c3bcd70396c8fdd45`).

Run the adversarial negative-control suite:

```bash
python3 -I -B verify_cyclic_moving_sum.py --negative
```

This injects four deliberate theorem violations and exits with status `2`.

## Rebuilding the Manuscript PDF

```bash
(cd raw && python3 make_fig_cyclic_sum.py)
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## AI Disclosure

Use of AI tools. AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25524544
