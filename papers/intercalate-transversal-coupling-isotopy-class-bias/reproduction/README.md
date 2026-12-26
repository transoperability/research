# Intercalate-Transversal Coupling and Isotopy-Class Bias in Sequential Latin Square Sampling

- Author: Henry Chan Jung (ORCID: https://orcid.org/0009-0007-6512-3326)
- Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com/ · https://www.transoperability.org/)
- Follow-up to Concept DOI: https://doi.org/10.5281/zenodo.24781595 (v1.0.2: https://doi.org/10.5281/zenodo.24981276)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript proving the $2$-cycle intercalate forcing bound $I(L) \ge c_2(L_1)$, prime cyclic square bounds, exact affine $(I,T)$-coupling for $n \in \{4,5\}$, and the three-stage branching factorization explaining the transversal sign reversal.
- `verification/verify.py`: Pure-integer/rational AST 7-Zero verification suite.
- `witnesses/intercalate_transversal_summary.json`: Exact rational summary records.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
```

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25421462
