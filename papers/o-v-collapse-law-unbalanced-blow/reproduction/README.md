# An O(|V|) Collapse Law for Unbalanced Blow-Ups of C4-Free Graphs (v1.0.2)

- **Lineage / ID**: `SELF-24763403-H101` (revises `DOI 10.5281/zenodo.25431666`, v1.0.0)
- **Author**: Henry Chan Jung (B2AGI · TRANSOPERABILITY)
- **ORCID**: https://orcid.org/0009-0007-6512-3326
- **Date**: December 20, 2026

## What changed in 1.0.2

Incorporates post-release review `REVIEW-20261220-0800` of v1.0.0:
1. Added **Theorem 5 (`thm:zero-defect`)**: full resolution of Open Question 2 — for any budget $\hat{a} \ge 2$, $D(G(\mathbf{k}), \hat{a}) = 0$ iff $G(\mathbf{k})$ is $C_4$-free (and for a $C_4$-free base, every vertex with $k_u \ge 2$ is a leaf whose neighbor has $k_v = 1$); at $\hat{a}=1$, $D=0$ always holds.
2. Added **Theorem 6 (`thm:codegree-corr`)**: exact partial resolution of Open Questions 1 & 3 — bounded-codegree correction $O_t(|V| + c_4(G))$ given the $4$-cycle list (specializing to $2c_4(G)$ pair products for $K_{2,3}$-free graphs).
3. Added independent verifier `verify_codegree_correction.py` (byte-identical to `REVIEW-20261220-0800-H101-Codegree-Correction.py`, SHA-256 `f472fcd40ffc000abad82b4beec277976799f94a3151e22149f954f19830b49d`).
4. Updated Abstract, Computational Verification, Open Questions, and Acknowledgments.

## Verification

```bash
python3 -I -S -B verify_h101.py
python3 -I -B -O verify_h101.py
python3 -I -S -B verify_codegree_correction.py
python3 -I -B -O verify_codegree_correction.py
```

Both scripts run purely with integer/rational standard-library arithmetic, zero `float(...)` calls, and zero `assert` statements, producing byte-identical output in standard and optimized isolated modes.

Paper and reproduction archive: https://doi.org/10.5281/zenodo.25552276
