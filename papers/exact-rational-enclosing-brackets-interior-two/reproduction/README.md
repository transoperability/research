# Exact Rational Enclosing Brackets for Interior Two-Point and Left-Clipped Regimes in Mean–MAD–Variance Third-Moment Envelopes

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`, ORCID `0009-0007-6512-3326`)
- **Sites:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.1` (22 December 2026)

## Contents
- `paper.tex` — LaTeX source
- `fig1_extended_brackets.pdf` — Vector classification & denominator-profile figure
- `verify_mmv_extended.py` — Pure exact-rational (`fractions.Fraction`, `math.isqrt`, `sys`) dual-mode verifier
- `README.md`, `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt` — Companion metadata
- `SHA256SUMS.txt` — SHA-256 checksums for all packaged entries and the compiled PDF

## Verification Summary
- Dual-mode run (`python3 -I -B verify_mmv_extended.py` and `python3 -O verify_mmv_extended.py`): `11/11 PASSED`, `DIFF_BYTES=0`
- Negative control (`--negative`): exit code `2`
- 246 non-interior points audited: `228/233` `BELOW_EDGE_INTERIOR_2PT` certified with valid denominator-optimal enclosing brackets (`5` left-support-infeasible matching the radical-free condition); all `13/13` `LEFT_CLIPPED_D_GT_SL2` satisfy $v \le d/2$, with `9` globally `[0,1]`-realizable (`EXCEEDS_V2PT_L`) and `4` globally infeasible (`REF_BELOW_EDGE`, $v < v_{\mathrm{2pt}}^L$).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25508283
