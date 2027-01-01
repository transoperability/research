# The δ = 8 Even-Weight Relation Code Classification, the Self-Dual [8,4,4] Extended Hamming Bottleneck, Half-Rate [20,10,≥3] Bound Drop to A₃ ≤ 42, and Analytic Exclusion of [33,22,≥3] at Redundancy r = 11

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25310890](https://doi.org/10.5281/zenodo.25310890) · [All versions: 10.5281/zenodo.25310889](https://doi.org/10.5281/zenodo.25310889) · [Zenodo record](https://zenodo.org/records/25310890)

**Keywords:** relation codes, extended Hamming code, Griesmer bound, third-moment sieve, half-rate exclusion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an odd locality w ≥ 3, every binary linear [n, k, ≥ 3] code C ⊆ 𝔽₂^(n) with redundancy r = n − k and t = A_(w)(C^(⟂)) obeys the Even-Length Relation Law: the linear dependencies among the δ vectors of U_(w)⁽⁰⁾ = {u ∈ U_(w): ⟨u, x₀⟩ = 0} form an even-weight binary linear [δ, k_(R), ≥ 4] relation code R = R(U_(w)⁽⁰⁾) whose dual weight enumerator A(R^(⟂)) fixes all involution pair multiplicities N_(j). Here we complete the exact isomorphism classification of even-weight relation codes at δ = 8: by the Griesmer bound (k_(R) ≤ 4), there are exactly 12 distinct dual weight distributions (1, 3, 4, 3, 1 across k_(R) = 0, 1, 2, 3, 4), culminating in the unique self-dual [8, 4, 4] extended Hamming code e₈ with A(e₈^(⟂)) = (1, 0, 0, 0, 14, 0, 0, 0, 1). Coupling depth-8 defect descent with First-Moment Pigeonhole Infeasibility and Universal Forbidden-Band Subspace Rigidity yields three sharp advances for the locality-3 fixed-point class ℒ₃: (i) eliminating the isolated t = 46 candidate for half-rate [20, 10, ≥ 3] (D = 8, Case 1 +12, 098, Case 2 +682), dropping A₃(C^(⟂)) by four full units from 46 to 42; (ii) analytically excluding [36, 25, ≥ 3] (D = 5), [35, 24, ≥ 3] (D = 6), [34, 23, ≥ 3] (D = 7), and [33, 22, ≥ 3] (D = 8) along with all n ≥ 37 at redundancy r = 11, establishing the tail threshold n₀(r = 11) = 33 (down from 50 under the second-moment barrier and 37 under δ ≤ 4); and (iii) isolating e₈ as the unique zero-slack survivor among all 12 types at [25, 15, ≥ 3], t = 28. All classifications and exclusion certificates are verified by a pure-integer, zero-division, argument-free, read-only Python verifier.
Open question. Open Question 4.1. Proposition 3.3 shows that e_8 = [8, 4, 4] is the sole zero-slack survivor blocking D = 8 at [25, 15, >= 3], t = 28. Because delta in {1, ..., 7} are already unconditionally excluded at t = 28, every x != 0 lies in [0, 20] \cup {28}: does enforcing this forbidden-band exclusion directly inside the k = 0, 4, 8 fiber optimization of e_8 eliminate Type 8.XII and close t = 28 (and t = 27) for [25, 15, >= 3]? First challenge: [25, 15, >= 3] at t = 28 (t = 27 in the same step) Start from: verification/verify_delta8_e8_r11.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_linear-fixed-point-delta8-extended-hamming-r11-threshold.pdf](Jung_2026_linear-fixed-point-delta8-extended-hamming-r11-threshold.pdf) | 109,550 | `md5:c34dc89021468fcefc8a89f1fba242b6` | [Zenodo](https://zenodo.org/records/25310890/files/Jung_2026_linear-fixed-point-delta8-extended-hamming-r11-threshold.pdf?download=1) |
| linear-fixed-point-delta8-extended-hamming-r11-threshold-reproduction-1.0.0.zip | 123,877 | `md5:6852695dd8f49a7098a826887e504e32` | [Zenodo](https://zenodo.org/records/25310890/files/linear-fixed-point-delta8-extended-hamming-r11-threshold-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `LICENSE`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25310890](https://doi.org/10.5281/zenodo.25310890) |

## Cite

```bibtex
@misc{jung25310889,
  author = {Jung, Henry Chan},
  title = {The δ = 8 Even-Weight Relation Code Classification, the Self-Dual [8,4,4] Extended Hamming Bottleneck, Half-Rate [20,10,≥3] Bound Drop to A₃ ≤ 42, and Analytic Exclusion of [33,22,≥3] at Redundancy r = 11},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25310890}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
