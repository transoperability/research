# Complete Exact Classification of $n_{\min}(c)$ for $3 \le c \le 31$ and Exact Optimal-Order Thresholds for Uniform Blow-Up Defect Ratios of $C_4$-Free Graphs

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Links:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.1`
- **Concept DOI:** `10.5281/zenodo.24763403`
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, C4-free graphs, uniform blow-ups, defect ratio unimodality, pair-packing bound, star-tree window.

## Contents
- `main.pdf` — Compiled manuscript (A4).
- `main.tex` — LaTeX source.
- `verify_h114.py` — Standalone pure-integer and exact-rational (`fractions.Fraction`) verification script with zero floating-point operations.
- `CITATION.cff` — Citation metadata.
- `CHANGELOG.md` — Summary of changes in version `1.0.1`.
- `SHA256SUMS` — SHA-256 digests of the package files.

## Verification
Run the verification script in standard or optimized mode:

```bash
python3 -I -S -B verify_h114.py
python3 -I -B -O verify_h114.py
```

Both modes produce identical output:

```text
N_MIN_C6=10 N_MIN_C7=10 N_MIN_C8=10 N_MIN_C9=10 N_MIN_EQ_9_IFF=10..19 N_MIN_20_31=10 N_MIN_C32_GE=11 G10_6_R3=143/60 T10_7_20_R3=3347/560 T10_7_31_R3=68724/7595 CHECKS_H114=1116 STATUS=PASS_ALL
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445407

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25494155
