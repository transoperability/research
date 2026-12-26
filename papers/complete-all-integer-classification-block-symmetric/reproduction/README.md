# Complete All-Integer Classification of Block-Symmetric Open Realizability on the Rank-Three Lorentz Cut-Cone Boundary via Prime Boundary Collapse

**Author:** Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)

## Contents

- `main.pdf`: Compiled 9-page manuscript (3-pass `pdflatex`, zero warnings).
- `main.tex`: LaTeX source of the manuscript.
- `fig_all_integer_classification.pdf`: Two-panel vector figure illustrating the complete all-integer classification for $p_1 \ge 3$ and the four closed prime boundaries at $p = 11$.
- `verify_all_integer_classification.py`: Self-contained exact rational verifier using only Python standard-library modules `fractions` and `sys` (zero floating-point operations, zero `assert` statements).
- `CITATION.cff`: Machine-readable citation metadata.
- `RUN_RECORD.txt`: Reproducibility log and verification transcript.
- `SHA256SUMS.txt`: SHA-256 cryptographic checksums of all package files.

## Reproducibility

```bash
python3 -I -S -B verify_all_integer_classification.py
python3 -I -S -B -O verify_all_integer_classification.py
python3 -I -S -B verify_all_integer_classification.py --negative   # exits with code 2
```

## AI Tools Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25466805
