# Intercalate-Transversal Coupling and Isotopy-Class Bias in Sequential Latin Square Sampling

- Author: Henry Chan Jung (ORCID 0009-0007-6512-3326)
- Affiliation: B2AGI · TRANSOPERABILITY (https://www.transoperability.com)
- Version: 1.0.1 (January 1, 2027)
- Prior version: v1.0.0 (https://doi.org/10.5281/zenodo.25421462; Concept DOI https://doi.org/10.5281/zenodo.25421461)
- Baseline study: Concept DOI https://doi.org/10.5281/zenodo.24781595 (v1.0.2: https://doi.org/10.5281/zenodo.24981276)

## Contents
- `paper/main.tex`, `paper/main.pdf`: Manuscript (A4) proving the $2$-cycle intercalate forcing bound $I(L) \ge c_2(L_1)$ and sequential floor $\mathbb{E}_{P_{\mathrm{seq}}}[I(L)] \ge \binom{n}{2} D_{n-2}/D_n$, prime cyclic square bounds ($I(\mathbb{Z}_p)=0$, $T(\mathbb{Z}_p) \ge p(p-2)$), exact affine $(I,T)$-coupling and isotopy-class / square-level divergences for $n \in \{4,5\}$, and the three-stage branching factorization explaining the transversal sign reversal.
- `verification/verify.py`: Standalone pure-integer/rational verification script covering all claimed identities, cyclic reference Hamming distances $d_H(C,L) = n(n-2)$, corollary floor values, $T(\mathbb{Z}_5)=15$ and $T(\mathbb{Z}_7)=133$, read-only witness cross-check, and three negative-control flags.
- `witnesses/intercalate_transversal_summary.json`: Exact rational summary records cross-checked by `verification/verify.py`.
- `CITATION.cff`, `CHANGELOG.md`, `RUN_RECORD.md`, `SHA256SUMS`.

## Replay Verification
```bash
python3 -I -B verification/verify.py
python3 -I -B -O verification/verify.py
python3 -I -B verification/verify.py --negative-drop-c2
python3 -I -B verification/verify.py --negative-flip-dt5
python3 -I -B verification/verify.py --negative-wrong-dh
```
The two standard runs exit `0` with identical output; each negative-control flag exits `1`. Unknown flags exit `2`.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25863185
