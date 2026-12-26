# Complete Closed-Form Determination of $n_{\min}(c)$ for All $c \ge 3$: $n_{\min}(c) = 4 + \lceil \sqrt{c + 4} \rceil$ for Every Integer $c \ge 33$

- **Author:** Henry Chan Jung (`B2AGI · TRANSOPERABILITY`)
- **ORCID:** https://orcid.org/0009-0007-6512-3326
- **Links:** https://www.transoperability.com/ · https://www.transoperability.org/
- **Version:** `1.0.0`
- **Lineage / Concept DOI:** `10.5281/zenodo.24763403`
- **Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, C4-free graphs, uniform blow-ups, defect ratio unimodality, pair-packing bound, closed-form extremal order.

## Contents
- `main.pdf` — Compiled manuscript (A4).
- `main.tex` — LaTeX source.
- `verify_h115.py` — Standalone pure-integer and exact-rational (`fractions.Fraction`) verification script with zero floating-point operations.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 digests of the package files.

## Verification
Run the verification script in standard or optimized mode:

```bash
python3 -I -S -B verify_h115.py
python3 -I -B -O verify_h115.py
```

Both modes produce identical output:

```text
CLOSED_FORM_ALL_C_GE_33=4+ceil(sqrt(c+4)) N_MIN_32=11 N_MIN_33_45=11 N_MIN_46_60=12 N_MIN_61_77=13 N_MIN_78_96=14 T11_8_32_R3=131/16 T11_8_45_R3=8383/735 T12_9_46_R3=35783/3450 T12_9_60_R3=38783/2880 CHECKS_H115=2006 STATUS=PASS_ALL
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25447687
