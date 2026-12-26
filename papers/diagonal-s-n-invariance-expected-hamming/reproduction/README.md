# Diagonal $S_n$-Invariance of Expected Hamming Distance and Exact Importance-Sampling Efficiency of Sequential Latin Square Generation

- Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)
- Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)
- Follow-up to Concept DOI: https://doi.org/10.5281/zenodo.24781595

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving universal $\mathbb{E}_P[d_H(L_0, L)] = n(n-2)$ for all $n \ge 2$ under diagonal $S_n$-invariant measures and exact weight spectra, $\mathrm{TV}$, $\chi^2$, and $\mathrm{ESS}/m$ for $n \in \{3,4,5\}$.
- `verification/verify.py`: Pure-integer AST 7-Zero verification suite.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25638203
