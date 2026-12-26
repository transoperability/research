# The Unbalanced Blow-Up Master Theorem: Multivariate Substitution, Euler-Characteristic Invariance, and Weighted Twin-Class Ratios (v1.0.1)

Author: Henry Chan Jung  
Affiliation: B2AGI · TRANSOPERABILITY  
ORCID: https://orcid.org/0009-0007-6512-3326  
Website: https://www.transoperability.com/ · https://www.transoperability.org/  
Keywords: B2AGI, Transoperability, Theory of Transoperability, ToT, neighborhood-supported weightings, unbalanced graph blow-up, multivariate generating functions, Euler characteristic, asymptotic ratio

## Revision Note (v1.0.1)
Supersedes v1.0.0 (`DOI 10.5281/zenodo.25430992`) by adding Section "Resolution of Open Questions 2 and 3" (Theorems 6 and 7), incorporating the independent post-release verification script `verify_q2_q3.py` (`REVIEW-20261220-0700`).

## Contents
- `main.tex`: LaTeX source of the manuscript.
- `main.pdf`: Compiled 3-page A4 PDF.
- `verify_h100.py`: Standalone pure-integer/rational verification script (`fractions.Fraction`, zero floating point, optimized-mode safe via `check()`).
- `verify_q2_q3.py`: Independent pure-rational verification script for Open Questions 2 and 3 (inverse problem and $C_4$-free $f$-vector/weighting collapse).
- `CITATION.cff`: Machine-readable citation metadata.
- `SHA256SUMS`: SHA-256 digests of the package files.

## Reproduction
```bash
python3 -I -S -B verify_h100.py
python3 -I -B -O verify_h100.py
python3 -I -S -B verify_q2_q3.py
python3 -I -B -O verify_q2_q3.py
```
Expected summary:
- `verify_h100.py`: `UNBALANCED_CHECKS=96`, `STATUS=PASS_ALL`
- `verify_q2_q3.py`: `432 inverse ratio instances, three weighted graphs, and the 4-cycle control passed.`

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25438624
