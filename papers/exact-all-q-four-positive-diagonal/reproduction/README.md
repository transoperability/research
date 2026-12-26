# Exact All-Q Four-Positive Diagonal Strict-Floor Bounds, the Unique Global Constant c*(4) = 3/8, and the Universal 1/4 Lower Barrier on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents

- `main.pdf`: Compiled 6-page manuscript (A4, PDF 1.5).
- `main.tex`: LaTeX source of the manuscript.
- `fig_r4globalconst.pdf`: Two-panel vector figure comparing the r = 2, 3, 4 exact global height-ratio spectra and the large-Q 1/r decay against the universal 1/4 all-Q lower barrier.
- `verify_r4globalconst.py`: Self-contained Python 3 standard-library (`fractions.Fraction`, `sys`) exact rational verifier with zero floats and zero `assert` statements.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Dual-mode and negative-control verification transcript.
- `SHA256SUMS.txt`: SHA-256 digests of the release files.

## Verification

Run the verifier in both standard and optimized isolated modes, plus the negative-control check:

```bash
python3 -I -S -B verify_r4globalconst.py > run_norm.txt
python3 -I -S -B -O verify_r4globalconst.py > run_opt.txt
cmp -s run_norm.txt run_opt.txt && echo "DUAL_MODE_IDENTICAL"
python3 -I -S -B verify_r4globalconst.py --negative
```

The standard and `-O` runs exit with status `0` and identical stdout certifying all 9,504 audited partitions (11 exact `q = (2, 2)` determinants + 45 barrier checks, 14 exhaustive `d = 2` small-Q partitions, 37 exhaustive `d = 3` small-Q partitions, 4,691 `d in [4, 8]` small-Q partitions including 1,340 `v_s = d` determinants and 19 `S = 3d` determinants, and 4,751 large-Q `d in {2, 3, 4, 5}` + `Q = 9` uniqueness partitions). The `--negative` control exits with status `2` and certifies the three extremal witnesses `(2^4; 3, 3)` (`H* = 3`, ratio `3/8`), `(2^4; 2, 7)` (`H* = 3`, ratio `1/3`), and `(3^4; 3, 10)` (`H* = 4`, ratio `4/13`).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467442
