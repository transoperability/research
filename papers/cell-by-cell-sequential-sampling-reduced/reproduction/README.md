# Cell-by-Cell Sequential Sampling and Reduced-Boundary Amplification of Intercalate, Transversal, and Orthogonal-Mate Bias in Latin Squares (Version 1.0.0)

Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY, ORCID: 0009-0007-6512-3326)  
Websites: https://www.transoperability.com/ · https://www.transoperability.org/  
Follow-up to Concept DOI: 10.5281/zenodo.24781595 (v1.0.2: 10.5281/zenodo.24981276)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Typeset manuscript (4 pages).
- `verification/verify.py`: Deterministic pure-integer and exact-rational verifier.
- `witnesses/cell_vs_row_summary.json`: Exact rational witness table for $\mathcal{L}_0(n)$ and $\mathcal{R}(n)$, $n \in \{3,4,5\}$.
- `RUN_RECORD.md`, `CHANGELOG.md`, `CITATION.cff`, `SHA256SUMS`.

## Reproduction
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Use of AI tools. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638231
