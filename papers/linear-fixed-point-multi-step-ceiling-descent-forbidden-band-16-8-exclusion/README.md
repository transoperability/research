# The δ-Defect Involution Moment-Splitting Obstruction, Forbidden-Band Subspace Rigidity, and Analytic Exclusion of [16,8,≥ 3] from Binary Linear Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25314047](https://doi.org/10.5281/zenodo.25314047) · [All versions: 10.5281/zenodo.25314046](https://doi.org/10.5281/zenodo.25314046) · [Zenodo record](https://zenodo.org/records/25314047)

**Keywords:** $\delta$-defect involution, hyperplane second-moment splitting, forbidden-band subspace rigidity, ceiling descent, analytic exclusion $[16, 8, \ge 3]$, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an odd locality w ≥ 3, every binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k and t = A_(w)(C^(⟂)) satisfies the discrete box third-moment barrier and the δ = 0 Hyperplane Antisymmetry Obstruction, which analytically exclude [17, 9, ≥ 3] from the linear fixed-point class ℒ₃ while leaving the half-rate code [16, 8, ≥ 3] open at A₃(C^(⟂)) ≤ 18. Here we resolve [16, 8, ≥ 3] completely by introducing two new mechanisms. First, sum-freeness of U_(w) yields an exact Hyperplane Second-Moment Splitting identity: for every single dual codeword u ∈ U_(w), ∑_(⟨u, x⟩ = 1)a_(x)² = t(t + 3)2^(r − 3) and ∑_(⟨u, x⟩ = 0)a_(x)² = t(t − 1)2^(r − 3). Second, for any nonzero x₀ with defect δ = t − a_(x₀) ∈ {1, 2, 3}, sum-freeness forces the δ orthogonal codewords U_(w)⁽⁰⁾ = {u ∈ U_(w): ⟨u, x₀⟩ = 0} to be linearly independent over 𝔽₂, fixing the involution pair multiplicities N_k = δk2^r-1-δ - 1_k=0 and the exact weighted second-moment identity ∑_k=0^δ(δ-k)Q_k = δ[t(t-1)2^r-3-(t-δ)^2]. This rules out a_(x) ∈ {t − 1, t − 2, t − 3} unconditionally at t ∈ {16, 17, 18} for [16, 8, ≥ 3], immediately excluding t = 17, 18 via the discrete box envelope. At t = 16, if a_(x₀) = 16 occurs, antisymmetry reflects the forbidden band {13, 14, 15} to {1, 2, 3}, where the quadratic (z − 4)(z − 8) ≥ 0 forces a unique extremal profile with |U₃^(⟂)| = |{x ∈ 𝔽₂⁸: a_(x) = 0}| = 1 + 4 = 5, contradicting that U₃^(⟂) is a linear subspace whose cardinality is a power of 2. Consequently, A₃(C^(⟂)) ≤ 15 < 16 for every [16, 8, ≥ 3] code, extending unbroken half-rate-or-above ℒ₃ exclusion to all 30 admissible (n, r) pairs with k ≥ n/2 and 4 ≤ n ≤ 17, and analytically excluding [13, 6, ≥ 3] (A₃ ≤ 12) and [21, 12, ≥ 3] (A₃ ≤ 20). All certificates and bounds are verified by a pure-integer, zero-division, argument-free, read-only Python verifier.
Open question. Open Question 4.1. With $[16,8,\ge 3]$ excluded, $[18,9,\ge 3]$ ($A_3 \le 28$ vs. $n = 18$) and $[19,10,\ge 3]$ ($A_3 \le 24$ vs. $n = 19$) are the next open $L_3$ boundaries at $r = 9$. Can coupling the quartic additive-energy identity $\sum_{x \neq 0} a_x^4 = (t^4 + 6t^3 + E_4(U_w))2^{r-4}$ with $\delta = 4$ pair-count bounds (parametrized by whether $U_w^{(0)}$ contains a 4-cycle $u_1 + u_2 + u_3 + u_4 = 0$) analytically exclude $[20,11,\ge 3]$ and $[19,10,\ge 3]$? Start from: verification/verify_multi_step_ceiling_descent.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_linear-fixed-point-multi-step-ceiling-descent-forbidden-band-16-8-exclusion.pdf](Jung_2026_linear-fixed-point-multi-step-ceiling-descent-forbidden-band-16-8-exclusion.pdf) | 117,484 | `md5:ba089f92bc27e799beeae109dd5061d2` | [Zenodo](https://zenodo.org/records/25314047/files/Jung_2026_linear-fixed-point-multi-step-ceiling-descent-forbidden-band-16-8-exclusion.pdf?download=1) |
| linear-fixed-point-multi-step-ceiling-descent-forbidden-band-16-8-exclusion-reproduction-1.0.0.zip | 131,334 | `md5:893fd6a184015047f2ca0b82fc772df2` | [Zenodo](https://zenodo.org/records/25314047/files/linear-fixed-point-multi-step-ceiling-descent-forbidden-band-16-8-exclusion-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25314047](https://doi.org/10.5281/zenodo.25314047) |

## Cite

```bibtex
@misc{jung25314046,
  author = {Jung, Henry Chan},
  title = {The δ-Defect Involution Moment-Splitting Obstruction, Forbidden-Band Subspace Rigidity, and Analytic Exclusion of [16,8,≥ 3] from Binary Linear Fixed-Point Codes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25314047}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
