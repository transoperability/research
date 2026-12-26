# Complete Classification of Block-Symmetric Open Realizability for Three-Block Partitions with Positive Block Size Three

**Author:** Henry Chan Jung · B2AGI · TRANSOPERABILITY · ORCID: 0009-0007-6512-3326  
**Version:** 1.0.0

## Overview

This package contains the manuscript and independent exact-arithmetic verification script for *Complete Classification of Block-Symmetric Open Realizability for Three-Block Partitions with Positive Block Size Three*, establishing:

- **Theorem 1 (Invariant Determinant and Centered-Coordinate Positivity):** For any three consecutive balanced cut orbits on $v r_2 + u r_3 = (v p_2 + u p_3)/3$, the $3 \times 3$ negative-block orbit matrix has the $(r_2, r_3)$-invariant determinant $\det(A) = -16 L^3 / (27 p_2^2 p_3^2 (p_2 - 1)(p_3 - 1)) \neq 0$, and centered-coordinate closed-form weights along $d_2 = d_3 = t$ are strictly positive on an explicit nonempty open interval whenever $|3 r_3 - p_3| < 3v$.
- **Theorem 2 (Complete Block-Symmetric Obstruction on $(3, p_2, p_3)$):** For $p_2 \ge p_3 \ge 2$, every pair in $\mathcal{O} = \{(p_2, 3) : 3 \nmid p_2\} \cup \{(2,2), (3,2), (5,2), (6,2), (9,2), (6,5)\}$ admits at most two balanced orbits for every positive real block-symmetric scaling, ruling out open $2$D realizability.
- **Theorem 3 (Complete Classification of Block-Symmetric Open $2$D Realizability on $(3, p_2, p_3)$):** Every $(p_2, p_3) \notin \mathcal{O}$ ($p_2 \ge p_3 \ge 2$) admits an explicit three-orbit open $2$D realization from one of five canonical ratios $(u, v) \in \{(1,1), (2,1), (3,1), (1,3), (2,3)\}$ determined solely by $(p_2 \bmod 3, p_3 \bmod 3)$.
- **Corollary 1 (Irrational-Ratio $\mathbb{Q}(\sqrt{2})$ Certification Across All Five Canonical Classes):** Explicit irrational-ratio witnesses $\rho = \eta_3/\eta_2 \notin \mathbb{Q}$ certified in exact $\mathbb{Q}(\sqrt{2})$ arithmetic on $(3,4,2)$, $(3,4,4)$, $(3,6,4)$, $(3,7,6)$, and $(3,8,6)$.

## Contents

- `complete-classification-block-symmetric-three-block-p1-three.pdf` — Compiled manuscript (PDF).
- `complete-classification-block-symmetric-three-block-p1-three.tex` — LaTeX source.
- `verify_p1eq3_complete_classification.py` — Independent zero-float exact rational (`fractions.Fraction`) and $\mathbb{Q}(\sqrt{2})$ verifier.
- `RUN_RECORD.txt` — Exact build, verification, and checksum record.
- `SHA256SUMS` — SHA-256 manifest for package files.
- `CITATION.cff` — Machine-readable citation metadata.
- `LICENSE` — MIT License.

## Reproduction

```bash
python3 -I -S -B verify_p1eq3_complete_classification.py
python3 -I -S -B -O verify_p1eq3_complete_classification.py
python3 -I -S -B verify_p1eq3_complete_classification.py --negative   # expected exit code 2
```

## AI Use Disclosure

AI tools were used to write code, run computations, search the literature and edit the text. The author checked the results and is responsible for the content.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25404669
