# Constants a Learning Model Must Report: When They Can and Cannot Be Recovered from Behaviour

**Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)  
**Version:** `1.0.0` (December 2026)  
**Placeholder DOI:** `10.5281/zenodo.25524433`  
**License:** `CC-BY-4.0`

## Overview

This package contains the manuscript, standalone exact-rational verification script, figure-generation script, citation metadata, and execution record for *Constants a Learning Model Must Report: When They Can and Cannot Be Recovered from Behaviour*.

The paper analyzes structural identifiability and well-posedness constraints for three model constants that are frequently left numerically unspecified in reported reinforcement-learning and choice models—specifically the reward normalizing constant $N$, the initial action values $Q_{k,i}(0)$, and the angular selective-attention threshold $\Theta_{\mathrm{threshold}}$ in the nonlinear power-law forgetting model of Jung, Jeong, and Kralik (2019, *Front. Comput. Neurosci.* **13**:40)—together with an exact integer separation window for static prospect-theory loss aversion $\lambda \ge 1$.

## Package Contents

- `model_constants_1.0.0.pdf` — Compiled 10-page manuscript (0 LaTeX warnings, 0 overfull/underfull boxes).
- `main.tex` — Complete LaTeX source for the manuscript.
- `fig_model_constants.pdf` — Two-panel vector figure (scale-invariance breaking and angular gate uniqueness).
- `verify_model_constants.py` — Standalone exact-rational verifier (`fractions` and `sys` only; zero floating-point arithmetic, zero `assert`, read-and-print only).
- `raw/make_fig_model_constants.py` — Reproducible matplotlib script that generates `fig_model_constants.pdf` (not invoked by the verifier).
- `CITATION.cff` — Machine-readable citation metadata.
- `RUN_RECORD.txt` — Exact verification commands, stdout digest, and build summary.
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged files.

## Reproducing the Exact Verification

Run the verifier in both standard and optimized isolated modes (Python 3.9+ standard library only):

```bash
python3 -I -B verify_model_constants.py > out_std.txt
python3 -I -B -O verify_model_constants.py > out_opt.txt
diff -u out_std.txt out_opt.txt
```

Both commands exit with status `0`, empty stderr, and byte-identical stdout (SHA-256 `144fa0353951df13056067dfc9d5771eca6cb407f674b2f6a1105579084207b9`).

Run the adversarial negative-control suite:

```bash
python3 -I -B verify_model_constants.py --negative
```

This injects four deliberate theorem violations and exits with status `2`.

## Rebuilding the Manuscript PDF

```bash
(cd raw && python3 make_fig_model_constants.py)
pdflatex -interaction=nonstopmode main.tex
pdflatex -interaction=nonstopmode main.tex
```

## AI Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25524433
