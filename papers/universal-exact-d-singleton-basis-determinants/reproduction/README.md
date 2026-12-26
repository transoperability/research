# Universal Exact-d Singleton-Basis Determinants, the Complete All-Q Three-Positive Diagonal Strict-Floor Theorem, and the Exact Global Constant c*(3) = 3/7 on the Lorentz Cut-Cone Boundary

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID 0009-0007-6512-3326)

## Contents

- `main.pdf`: Compiled 6-page manuscript (A4, PDF 1.5).
- `main.tex`: LaTeX source of the manuscript.
- `fig_multipossmallq.pdf`: Two-panel vector figure comparing the r = 2 and r = 3 exact global height-ratio spectra and the small-Q universal barrier.
- `verify_multipossmallq.py`: Self-contained Python 3 standard-library (`fractions.Fraction`, `sys`) exact rational verifier with zero floats and zero `assert` statements.
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Dual-mode and negative-control verification transcript.
- `SHA256SUMS.txt`: SHA-256 digests of the release files.

## Verification

Run the verifier in both standard and optimized isolated modes, plus the negative-control check:

```bash
python3 -I -S -B verify_multipossmallq.py > run_norm.txt
python3 -I -S -B -O verify_multipossmallq.py > run_opt.txt
cmp -s run_norm.txt run_opt.txt && echo "DUAL_MODE_IDENTICAL"
python3 -I -S -B verify_multipossmallq.py --negative
```

The standard and `-O` runs exit with status `0` and identical stdout certifying all 7,658 audited partitions (91 exact-$d$ singleton-basis determinants, 26 exhaustive small-$Q$ $d \in \{2, 3\}$ partitions, 6,890 constructive small-$Q$ $d \in [4, 10]$ partitions, 462 large-$Q$ $d = 2$ determinant certificates, and 189 large-$Q$ $d = 3$ partitions). The `--negative` control exits with status `2` and certifies the three extremal witnesses `(2^3; 2, 5)` ($H^* = 3$, ratio $3/7$), `(3^3; 3, 7)` ($H^* = 4$, ratio $2/5$), and `(2^4; 3, 3)` ($H^* = 3 > 2$).

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25467227
