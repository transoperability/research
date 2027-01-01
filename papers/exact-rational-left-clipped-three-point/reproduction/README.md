# Exact Rational Left-Clipped Three-Point Optima and Cubic Dual Certificates for Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Web:** https://www.transoperability.com
- **Version:** `1.0.1` (January 2, 2027)

## Contents
- `SELF-24961794-H67_1.0.1.pdf` — 3-page A4 compiled manuscript (deterministic `pdflatex` build)
- `paper.tex` — LaTeX source
- `fig1_lc_dual.pdf` — Vector dual-slack & optimum-curve figure
- `verify_mmv_lc_dual.py` — Pure exact-rational (`fractions.Fraction`, `sys`) dual-mode verifier with fail-closed CLI parsing
- `out_norm.txt`, `out_opt.txt` — Captured outputs from `-I -B` and `-O` execution modes
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS` — SHA-256 checksums for all packaged entries

## Verification Summary
- Dual-mode run (`python3 -I -B verify_mmv_lc_dual.py` and `python3 -I -B -O verify_mmv_lc_dual.py`): `9/9 PASSED`, `DIFF_BYTES=0`
- Negative control (`--negative`): exit code `2`
- Fail-closed CLI (`--bogus`, `--negative extra`): exit code `2`
- Scope note: Global optimality holds whenever the doubly pinned law is feasible (`p_1, p_2, p_3 > 0`, `0 < y_2 < R`) and `Q(-L) > 0` (equivalently `v < (d - LR(1+L))/R`), NOT merely on `v in (v_2pt^L, d/2]` (counterexample `(1/2, 1/3, 1/7)` gives `Q(-L) = -171/196 < 0`).
- Left-clipped pocket (13 points from 1,230-point grid / 1,170 interior points evaluated): `9/9` certified, `4/4` doubly pinned infeasible (`p_3 < 0`).

## AI Disclosure
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876808
