# The Exact (1/sqrt(3)) * 2^m + 19 Even-Redundancy Theorem

**Author:** Henry Chan Jung (ORCID: 0009-0007-6512-3326)  
**Affiliation:** B2AGI · TRANSOPERABILITY (`https://b2agi.com` · `https://transoperability.org`)  
**Release:** 1.0.0 (December 2026)

## Overview

This archive contains the manuscript (`main.tex`, `main.pdf`), the standalone pure-integer verification script (`verify_additive_constant_even_wall.py`), and cryptographic checksums (`SHA256SUMS`) for the uniform even-redundancy theorem:

$$n_0(2m) \le \left\lfloor \frac{2^m}{\sqrt{3}} \right\rfloor + 19 \qquad \text{for all } m \ge 1.$$

## Contents

- `main.tex` — LaTeX source of the paper.
- `main.pdf` — Compiled PDF manuscript.
- `verify_additive_constant_even_wall.py` — Pure-integer, read-only verifier (zero float, zero division, zero `assert`, zero file I/O, zero external imports beyond `sys`).
- `CHANGELOG.md` — Release history.
- `SHA256SUMS` — SHA-256 manifest of all archive files.

## Verification

Run the verifier in both standard and optimized modes and confirm byte-identical output:

```bash
python3 -I -B verify_additive_constant_even_wall.py > out_norm.txt
python3 -I -B -O verify_additive_constant_even_wall.py > out_opt.txt
diff -u out_norm.txt out_opt.txt
cat out_norm.txt
```

Verify archive integrity:

```bash
sha256sum -c SHA256SUMS
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25396026
