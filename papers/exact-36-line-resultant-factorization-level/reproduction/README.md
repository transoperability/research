# Exact 36-Line Resultant Factorization, Level-2 Bridge Obstruction, and Infinite Witness Families in Six-Body Triangle Pairs

Version `1.0.1` (17 December 2026) — Henry Chan Jung (ORCID `0009-0007-6512-3326`, B2AGI · TRANSOPERABILITY).

## Scope
Follow-up to `SELF-24737570-H3` (`v1.0.0`) proving:
1. Exact collapse-hyperplane resultant factorization $R(\mathbf{m}_1,\mathbf{m}_2;\tilde{\delta}_1,1) = (m_{1,B}m_{1,C})^{36} G(-\tilde{\delta}_1)^6$ and Diagram 5 collapse witness `(2, 4, 3)` ($\deg\gcd = 2$).
2. Level-2 bridge obstruction: $|\tilde{\delta}_1| \to \infty$ with bounded $\tilde{\delta}_2$ forces $R \sim (m_{1,B}m_{1,C}m_{2,B}m_{2,C})^{36}\tilde{\delta}_1^{36} \neq 0$.
3. Infinite integer witness lines $\tilde{\delta}_1 = 48 - 49\tilde{\delta}_2$ (Diagram 5, $t_0=1$) and $\tilde{\delta}_1 = 51 - 49\tilde{\delta}_2$ (Diagram 79 mass permutation $\mathbf{m}_2^\sigma = (4,4,1)$, $t_0=-2$).

## Reproduction
```bash
python3 -B evidence/verify.py
python3 -B -O evidence/verify.py
```

Concept DOI: https://doi.org/10.5281/zenodo.25288603 (v1.0.0: https://doi.org/10.5281/zenodo.25288604)

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25312508
