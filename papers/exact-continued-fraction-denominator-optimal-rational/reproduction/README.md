# Exact Continued-Fraction Denominator-Optimal Rational Brackets for Mean–MAD–Variance Third-Moment Envelopes

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (21 December 2026)

## Contents
- `paper.tex`: LaTeX source (2 pp. A4, zero warnings/overfull/underfull)
- `fig1_cf_brackets.pdf`: Vector figure comparing decimal grid, continued-fraction bracket, and Stern–Brocot witness
- `exact_cf_brackets_v1.0.1.pdf`: Compiled manuscript PDF
- `verify_mmv_cf_brackets.py`: Pure-`Fraction` / integer dual-mode verifier (zero float literals, zero `assert`, zero `round/float/sqrt/eval/exec`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproducing Verification
```bash
python3 -I -S -B verify_mmv_cf_brackets.py > out_norm.txt
python3 -I -S -B -O verify_mmv_cf_brackets.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
python3 -I -S -B verify_mmv_cf_brackets.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25416503

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25487376
