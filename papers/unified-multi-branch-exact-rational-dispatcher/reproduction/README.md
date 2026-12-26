# A Unified Multi-Branch Exact Rational Dispatcher with Contact Guards and Semiconvergent Certificates for Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0` (19 December 2026)
- **Status:** Release candidate package for private scholarly review (`EXTERNAL_RELEASE: HOLD`)

## Contents
- `SELF-24961794-H65_1.0.0.pdf` — 2-page A4 compiled manuscript
- `paper.tex` — LaTeX source
- `fig1_dispatcher_phase.pdf` — Vector phase geometry & 1,230-point partition chart
- `verify_mmv_dispatcher.py` — Pure exact-rational (`fractions.Fraction`, `math.isqrt`, `sys`) dual-mode verifier
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS` — SHA-256 checksums for all packaged entries

## Verification Summary
- Dual-mode run (`python3 verify_mmv_dispatcher.py` and `python3 -O verify_mmv_dispatcher.py`): `19/19 PASSED`, `DIFF_BYTES=0`
- Negative control (`--negative`): exit code `2`
- 1,230-point exhaustive rational sweep: `924` `CERTIFIED_RIGHT_INTERIOR` (`924/924` valid enclosing brackets), `233` `BELOW_EDGE_INTERIOR_2PT`, `30` `EXACT_CAUCHY_SCHWARZ` (`27` support-feasible, `3` support-infeasible), `30` `EXACT_TWO_POINT_RIGHT`, `13` `LEFT_CLIPPED_D_GT_SL2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25417826
