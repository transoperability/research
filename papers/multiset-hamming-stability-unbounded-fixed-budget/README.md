# Multiset-Hamming Stability and Unbounded Fixed-Budget Horizon Sensitivity in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25483508](https://doi.org/10.5281/zenodo.25483508) · [All versions: 10.5281/zenodo.25421649](https://doi.org/10.5281/zenodo.25421649) · [Zenodo record](https://zenodo.org/records/25483508)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, multiset stability, multiset-hamming stability

## Abstract

In re-anchored weighted graph burning, the minimum re-anchoring budget q_(𝒜)^(*)(k) is known to violate 1-Lipschitzness with respect to the horizon parameter k. We investigate stability with respect to perturbations of the spine–schedule pair 𝒜 = (U, π) itself, governed by the permutation–Hamming metric d̃_(H)(X, Y):= min_(σ ∈ S_(L))d_(H)(X, σ(Y)). We prove a sharp structural dichotomy: (i) Multiset-Hamming Stability, via the exact ℓ₁-multiplicity identity d_H(X,Y)=(1)/(2)∑_v∈ V|μ_X(v)-μ_Y(v)|, the budget q_(𝒜)^(*)(k) is 1-Lipschitz in d_H(A(k),A(k)), yielding shifted-horizon duality k_A^*(q+δ)≤ k_A^*(q) and a Layer-Cake Area bound |Area_A(k_0)-Area_A(k_0)|≤δ·max(0,K_max-k_0); yet (ii) Unbounded Fixed-Budget Sensitivity, for every m ≥ 2, c_(r) ∈ {1, …, m}, and W ≥ m + 1, an m-vertex weighted star H_(m, W) with b_(w)(H_(m, W)) = m exhibits a single-coordinate spine perturbation (δ = 1) that leaves k^(*)(0) and the Layer-Cake Area unboundedly amplified by W − m + 1, attaining exact equality in the Layer-Cake Area stability bound. Pure-integer dual-solver verification confirms all inequalities across 6 diverse weighted graphs and 6 star instances.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiset-hamming-stability-unbounded-fixed-budget-reproduction-1.0.1.zip | 105,473 | `30c221edd3f14dc342cd1e126110dfb165dd735bb5a2fff8c6c9254872c648b5` | [Zenodo](https://zenodo.org/records/25483508/files/multiset-hamming-stability-unbounded-fixed-budget-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_multiset-hamming-stability-unbounded-fixed-budget.pdf](Jung_2026_multiset-hamming-stability-unbounded-fixed-budget.pdf) | 101,144 | `793c01266c1ada65ffbc55b02e12699c24ab75b881c23e35041416dd3fa6f310` | [Zenodo](https://zenodo.org/records/25483508/files/Jung_2026_multiset-hamming-stability-unbounded-fixed-budget.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `artifacts`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25483508](https://doi.org/10.5281/zenodo.25483508) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421651](https://doi.org/10.5281/zenodo.25421651) |

## Cite

```bibtex
@misc{jung25421649,
  author = {Jung, Henry Chan},
  title = {Multiset-Hamming Stability and Unbounded Fixed-Budget Horizon Sensitivity in Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25483508}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
