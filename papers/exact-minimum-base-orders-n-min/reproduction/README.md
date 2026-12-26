# Exact Minimum Base Orders $n_{\min}(4)=12$, $n_{\min}(5)=11$, and $n_{\min}(c)=9$ for $10 \le c \le 19$, with the $\Omega(\sqrt{c})$ Pair-Packing Divergence Law

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Links:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0`
- **Lineage / Concept DOI:** `10.5281/zenodo.24763403`
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, C4-free graphs, uniform blow-ups, defect ratio unimodality, pair-packing bound.

## Contents
- `main.pdf` — Compiled manuscript (A4).
- `main.tex` — LaTeX source.
- `verify_h113.py` — Standalone pure-integer and exact-rational (`fractions.Fraction`) verification script with zero floating-point operations.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 digests of the package files.

## Verification
Run the verification script in standard or optimized mode:

```bash
python3 -I -S -B verify_h113.py
python3 -I -B -O verify_h113.py
```

Both modes produce identical output:

```text
N_MIN_FLOOR=9 N_MIN_C4=12 N_MIN_C5=11 C6_TO_C9_GE=10 N_MIN_WINDOW=10..19_EQ_9 TIE_LOW=9 TIE_HIGH=20 T9_10_R3=107/28 T9_19_R3=2881/437 CHECKS_H113=586 STATUS=PASS_ALL
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25445370
