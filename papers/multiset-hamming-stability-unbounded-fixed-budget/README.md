# Multiset-Hamming Stability and Unbounded Fixed-Budget Horizon Sensitivity in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25787899](https://doi.org/10.5281/zenodo.25787899) · [All versions: 10.5281/zenodo.25421649](https://doi.org/10.5281/zenodo.25421649) · [Zenodo record](https://zenodo.org/records/25787899)

**Keywords:** weighted graph burning, multiset stability, multiset-Hamming distance, permutation-Hamming metric, re-anchoring budget, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In re-anchored weighted graph burning, earlier work on Galois horizon–budget duality and permutation–Hamming staircases showed that the minimum re-anchoring budget q_(𝒜)^(*)(k) can drop abruptly as the horizon parameter k increases. Here we examine stability under perturbations of the spine–schedule pair 𝒜 = (U, π) itself, measured by the permutation–Hamming distance d̃_(H)(X, Y):= min_(σ ∈ S_(L))d_(H)(X, σ(Y)). We prove a sharp dichotomy: (i) Multiset-Hamming Stability—via the exact ℓ₁-multiplicity identity d_H(X,Y)=(1)/(2)∑_v∈ V|μ_X(v)-μ_Y(v)|, the budget q_(𝒜)^(*)(k) is 1-Lipschitz in d_H(A(k),A(k)), which together with a monotonicity lemma implies shifted-horizon duality k_A^*(q+δ)≤ k_A^*(q) and a Layer-Cake Area bound |Area_A(k_0)-Area_A(k_0)|≤δ·max(0,K_max-k_0) with an exact equality criterion; yet (ii) Unbounded Fixed-Budget Sensitivity—for every m ≥ 2, c_(r) ∈ {1, …, m}, and W ≥ m + 1, an m-vertex edge-weighted star H_(m, W) with b_(w)(H_(m, W)) = m admits a single-coordinate spine perturbation (δ = 1) that increases k^(*)(0) and the Layer-Cake Area by W − m + 1, attaining exact equality in the area stability bound. A pure-integer dual-solver verifier confirms the stability suite on 6 weighted graphs, all 12 (m, W, c_(r)) combinations across 4 exhaustive star families, and 2 larger structural-witness stars, with 3 active mutation negative controls.

Open question. Non-constant perturbation profiles. When δ(k) grows with k (for instance when π ≠ π̃), is the tighter Layer-Cake Area bound ∑_k=k_0^K_max-1δ(k) still attained with equality by a concrete graph family?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiset-hamming-stability-unbounded-fixed-budget-reproduction-1.0.2.zip |  | `9999a4debc18bf3d8488d68893eb9518cd3f329c850b28b5efd6d34f7cbd1384` | [Zenodo](https://zenodo.org/records/25787899/files/multiset-hamming-stability-unbounded-fixed-budget-reproduction-1.0.2.zip?download=1) |
| Jung_2026_multiset-hamming-stability-unbounded-fixed-budget.pdf |  | `361b3213418248aaec036c515ce95128a4034425b669cb641e5abe060d4bd00f` | [Zenodo](https://zenodo.org/records/25787899/files/Jung_2026_multiset-hamming-stability-unbounded-fixed-budget.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `artifacts`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25787899](https://doi.org/10.5281/zenodo.25787899) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25483508](https://doi.org/10.5281/zenodo.25483508) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421651](https://doi.org/10.5281/zenodo.25421651) |

## Cite

```bibtex
@misc{jung25421649,
  author = {Jung, Henry Chan},
  title = {Multiset-Hamming Stability and Unbounded Fixed-Budget Horizon Sensitivity in Weighted Graph Burning},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25787899}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
