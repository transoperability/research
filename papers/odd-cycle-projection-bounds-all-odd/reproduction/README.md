# Odd-Cycle Projection Bounds in All Odd Dimensions: Perron–Frobenius Barriers for Codimension-Two Bodies and Exact-Two Rigidity for Flat Bodies

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326)  
**Version:** 1.0.0

## Contents

- `main.tex` — Complete LaTeX manuscript source.
- `main.pdf` — Compiled manuscript (US Letter).
- `scripts/verify_oddcycle_bounds.py` — Standalone pure-rational (`fractions.Fraction`) Python 3 verification script (zero floating-point literals, zero `float()` calls, zero `assert` statements, standard library only).
- `RUN_RECORD.txt` — Exact verification output and build metadata.
- `CITATION.cff` — Citation metadata.
- `SHA256SUMS` — SHA-256 checksums for all package files.

## Reproduction

```bash
python3 -I -B scripts/verify_oddcycle_bounds.py
python3 -I -B -O scripts/verify_oddcycle_bounds.py
python3 -I -B scripts/verify_oddcycle_bounds.py --negative   # expected exit code 2
sha256sum -c SHA256SUMS
```

## Use of AI tools

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404637
