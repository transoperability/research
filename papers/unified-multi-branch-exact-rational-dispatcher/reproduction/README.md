# A Unified Multi-Branch Exact Rational Dispatcher with Contact Guards and Semiconvergent Certificates for Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Web:** https://www.transoperability.com
- **Version:** `1.0.1` (January 2, 2027)

## Contents
- `SELF-24961794-H65_1.0.1.pdf` — 3-page A4 compiled manuscript (deterministic `pdflatex` build)
- `paper.tex` — LaTeX source
- `fig1_dispatcher_phase.pdf` — Vector phase geometry & 1,230-point partition chart
- `verify_mmv_dispatcher.py` — Pure exact-rational (`fractions.Fraction`, `sys`) dual-mode verifier with fail-closed CLI parsing
- `out_norm.txt`, `out_opt.txt` — Captured outputs from `-I -B` and `-I -B -O` execution modes
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS` — SHA-256 checksums for all packaged entries

## Verification Summary
- Dual-mode run (`python3 -I -B verify_mmv_dispatcher.py` and `python3 -I -B -O verify_mmv_dispatcher.py`): `23/23 PASSED`, `DIFF_BYTES=0`
- Negative control (`--negative`): bypasses the left-support guard on `CL_LEFT_GUARD` `(1/5, 3/10, 1/8)` and confirms `D > S_L^2` forces an empty upper bracket interval `[sqrt(D), U)` (exit code `2`)
- Fail-closed CLI (`--bogus`, `--negative extra`): exit code `2`
- Scope: Right-branch domain `L in (0, 1/2]`, `d in (0, 2LR)`; `L > 1/2` routes to `REFLECT_TO_RIGHT_BRANCH`.
- 1,230-point sweep (`L <= 1/2`): `924` `CERTIFIED_RIGHT_INTERIOR` (`924/924` valid and exhaustively denominator-minimal), `233` `BELOW_EDGE_INTERIOR_2PT`, `30` `EXACT_CAUCHY_SCHWARZ` (`27` support-feasible, `3` support-infeasible), `30` `EXACT_TWO_POINT_RIGHT`, `13` `LEFT_CLIPPED_D_GT_SL2`.

## AI Disclosure
AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25876748
