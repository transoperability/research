# Exact Classification of Even-Weight Relation Codes for δ ∈ {5,6,7}, the [7,3,4] Simplex Relation Type, and Analytic Exclusion of [26,16,≥ 3] from Binary Linear Fixed-Point Codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-18 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25322287](https://doi.org/10.5281/zenodo.25322287) · [All versions: 10.5281/zenodo.25322286](https://doi.org/10.5281/zenodo.25322286) · [Zenodo record](https://zenodo.org/records/25322287)

**Keywords:** linear fixed-point codes, even-weight relation codes, Hamming dual weight enumerator, tail exclusion thresholds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an odd locality w ≥ 3, every binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k and t = A_(w)(C^(⟂)) satisfies the Even-Length Relation Law: every nonempty linear dependence among the δ vectors of U_(w)⁽⁰⁾ = {u ∈ U_(w): ⟨u, x₀⟩ = 0} has even length ≥ 4. Consequently, the relation code R(U_(w)⁽⁰⁾) ⊆ 𝔽₂^(δ) is an even-weight binary linear [δ, k_(R), ≥ 4] code whose dual weight enumerator A(R^(⟂)) governs the involution pair multiplicities N_(j) (0 ≤ j ≤ δ). Here we establish the exact isomorphism classification of all even-weight [δ, k_(R), ≥ 4] relation codes for δ ∈ {5, 6, 7}: 2 types at δ = 5, 4 types at δ = 6 (since [6, 3, 4] is barred by the Griesmer bound), and 6 types at δ = 7, culminating in the unique [7, 3, 4] simplex relation code whose dual is the [7, 4, 3] Hamming code with weight enumerator (1, 0, 0, 7, 7, 0, 0, 1). We also prove a First-Moment Pigeonhole Infeasibility criterion that eliminates sparse low-weight relation types algebraically without optimization. Coupling the resulting depth-7 defect descent with Universal Forbidden-Band Subspace Rigidity analytically excludes [26, 16, ≥ 3] from the binary linear fixed-point class ℒ₃ (A₃(C^(⟂)) ≤ 25 < 26, reducing the tail threshold n₀(r = 10) from 27 to 26), while tightening [19, 10, ≥ 3] (A₃ ≤ 21), half-rate [18, 9, ≥ 3] (A₃ ≤ 25), [25, 15, ≥ 3] (A₃ ≤ 28), and half-rate [20, 10, ≥ 3] (A₃ ≤ 46, with t ∈ {43, 44, 45} also excluded). All classifications, certificates, and bounds are independently verified by a pure-integer, zero-division, argument-free, read-only Python verifier.
Open question. Open Question 4.1 (Closing [19, 10, >= 3] and [25, 15, >= 3] and Extending to delta = 8). With [26, 16, >= 3] excluded, [19, 10, >= 3] (A_3 <= 21 vs. n = 19) and [25, 15, >= 3] (A_3 <= 28 vs. n = 25) remain only 2 and 3 units above n, while [20, 10, >= 3] retains the isolated upper candidate t = 46 (where D = 8 would push Case 2 to +682). Can the delta = 8 classification (including the [8, 4, 4] extended Hamming code) or simultaneous two-vector constraints (a_x0, a_x1) eliminate t = 46 for [20, 10, >= 3] and close [19, 10, >= 3] and [25, 15, >= 3]? First challenge: t = 46 for [20, 10, >= 3] (half-rate r = 10), the last surviving upper candidate Start from: verification/verify_delta567_relation_codes.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_linear-fixed-point-delta567-relation-codes-exclusion-26-16.pdf](Jung_2026_linear-fixed-point-delta567-relation-codes-exclusion-26-16.pdf) | 111,193 | `md5:b1aee7629bdf6404f90e09024bd92593` | [Zenodo](https://zenodo.org/records/25322287/files/Jung_2026_linear-fixed-point-delta567-relation-codes-exclusion-26-16.pdf?download=1) |
| linear-fixed-point-delta567-relation-codes-exclusion-26-16-reproduction-1.0.0.zip | 125,152 | `md5:3a3cc46c0dfeb2ad85d3a2dc6f59353f` | [Zenodo](https://zenodo.org/records/25322287/files/linear-fixed-point-delta567-relation-codes-exclusion-26-16-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-18 | [10.5281/zenodo.25322287](https://doi.org/10.5281/zenodo.25322287) |

## Cite

```bibtex
@misc{jung25322286,
  author = {Jung, Henry Chan},
  title = {Exact Classification of Even-Weight Relation Codes for δ ∈ {5,6,7}, the [7,3,4] Simplex Relation Type, and Analytic Exclusion of [26,16,≥ 3] from Binary Linear Fixed-Point Codes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25322287}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
