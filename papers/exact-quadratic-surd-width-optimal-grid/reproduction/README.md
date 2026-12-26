# Exact Quadratic-Surd Width-Optimal and Grid-Optimal Precision Certification for Mean–MAD–Variance Third-Moment Envelopes

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)
Version: 1.0.1 (21 December 2026)

## Contents
- `paper.tex`: LaTeX source (2 pp. A4, zero warnings/overfull/underfull)
- `fig1_exact_surd.pdf`: Vector figure showing the strict separation witness (`k_grid* = 3 < 4 = k_width*`)
- `SELF-24961794-H62_v1.0.1.pdf`: Compiled manuscript PDF
- `verify_mmv_exact_surd.py`: Pure-`Fraction` / `math.isqrt` dual-mode verifier (zero float literals, zero `assert`, zero `round/float/sqrt/eval/exec`)
- `CHANGELOG.md`, `CITATION.cff`, `RUN_RECORD.txt`, `SHA256SUMS`

## Reproducing Verification
```bash
python3 -I -S -B verify_mmv_exact_surd.py > out_norm.txt
python3 -I -S -B -O verify_mmv_exact_surd.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
python3 -I -S -B verify_mmv_exact_surd.py --negative
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25484564
