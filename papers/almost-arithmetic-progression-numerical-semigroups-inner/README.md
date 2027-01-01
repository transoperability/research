# Almost-Arithmetic-Progression Numerical Semigroups, Inner-Shifted Weighted-Sum Zonotopes, and h-Scaled Box-Cap Frobenius Windows

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25449730](https://doi.org/10.5281/zenodo.25449730) · [All versions: 10.5281/zenodo.25449729](https://doi.org/10.5281/zenodo.25449729) · [Zenodo record](https://zenodo.org/records/25449730)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, almost-arithmetic-progression numerical semigroups, inner-shifted weighted-sum zonotopes, h-scaled box-cap frobenius windows

## Abstract

We establish exact box-capped Frobenius completeness windows for arbitrary-dimension almost arithmetic progression (AAP) numerical semigroups a = (m, hm + d, hm + 2d, …, hm + kd) (h ≥ 1, k ≥ 2, m ≥ k + 1, d ≥ 1, gcd (m, d) = 1), generalizing Roberts’s pure arithmetic progressions (h = 1) to Selmer’s detached-generator family (h ≥ 2). Whenever gcd (h, d) = 1 and k ≥ 3 (or k = 2 with m odd), all k + 1 leave-one-out greatest common divisors equal 1, placing these semigroups outside both Chinese-remainder and complete-intersection gluing-tree decompositions. Under the weighted-sum projection _h(v) = (U, W) = (v_0 + h∑_j=1^k v_j, ∑_j=1^k j v_j), every box sum factors as a ⋅ v = mU + dW. We prove the U-Slice Contiguous-Moment Theorem: whenever V₀ ≥ h and V₁, …, V_(k) ≥ 2, Φ_(h)(B(V)) surjects onto each integer U ∈ [1+hk, V_0 + h∑_j=1^k V_j] with a contiguous moment slice [W_(min)^(disc)(U), W_(max)^(disc)(U)] and an explicit O(k²) constructive witness solver. To absorb the discrete floor/ceiling rounding error of h ≥ 2, we introduce the inner-shifted continuous zonotope R_h(V) bounded by W̃_(min)(U) = W_(min)^(cont)(U + h − 1) and W̃_(max)(U) = W_(max)^(cont)(U − h + 1), whose chord length Δ U(N) is concave and centrally symmetric. Combining left and right palindromic Selmer collars with the core condition Δ U ≥ d yields the h-Scaled Endpoint-Controlled Asymmetric Box-Cap Sufficiency Theorem: minimal interior tail mobility V₁ = … = V_(k − 1) = 2 together with V₀ ≥ V_(AAP)(m, h, d, k):= 2h − 1 + d + ⌈hm/k⌉ and V_(k) ≥ max (2, 1 + ⌈m(V₀ − 1)/(hm + kd)⌉) guarantee zero holes across the entire full palindromic Frobenius window I_(V)^(pal)(a) = [g₊(a) + 1, Σ_(V)(a) − g_(F)(a) − 1], reducing identically to 1 + d + ⌈m/k⌉ at h = 1. Finally, we certify full-rank (r + s) × (r + s) Lorentz cut-cone lifts (det M ≠ 0 via fraction-free Bareiss) and exact sub-threshold chamber extinction and revival across h ∈ {2, 3} and s = k + 1 ∈ {3, 4, 5}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| almost-arithmetic-progression-numerical-semigroups-inner-reproduction-1.0.0.zip | 199,340 | `c522190875a65d60f9a546b5625f9887ec5c01d3fa575116a48030f3e8ccb6d8` | [Zenodo](https://zenodo.org/records/25449730/files/almost-arithmetic-progression-numerical-semigroups-inner-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_almost-arithmetic-progression-numerical-semigroups-inner.pdf](Jung_2026_almost-arithmetic-progression-numerical-semigroups-inner.pdf) | 150,890 | `5388465000e31edede51898602a87c008f93d6a298d78d26c1d3839e764cfff3` | [Zenodo](https://zenodo.org/records/25449730/files/Jung_2026_almost-arithmetic-progression-numerical-semigroups-inner.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_aapbox_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_aapbox_frob.py` (-ISB, -ISBO): `ALL 5 VERIFICATION SUITES PASSED (EXACT INTEGER/RATIONAL, ZERO FLOATS).`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25449730](https://doi.org/10.5281/zenodo.25449730) |

## Cite

```bibtex
@misc{jung25449729,
  author = {Jung, Henry Chan},
  title = {Almost-Arithmetic-Progression Numerical Semigroups, Inner-Shifted Weighted-Sum Zonotopes, and h-Scaled Box-Cap Frobenius Windows},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25449730}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
