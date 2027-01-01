# The Coupled Positive-Negative Second-Difference Lemma, Exact Congruence-Mirror Collisions, and Complementary Two-Block Strict-Floor Bounds on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25466867](https://doi.org/10.5281/zenodo.25466867) · [All versions: 10.5281/zenodo.25466866](https://doi.org/10.5281/zenodo.25466866) · [Zenodo record](https://zenodo.org/records/25466867)

**Keywords:** cut cone, Lorentz metric, weight height, diagonal partitions, coupled second difference, congruence-mirror collision, full-rank realizability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The Two-Block Weighted-Difference Strict-Floor Theorem proved H^(*)(d, d; q₁, q₂) ≤ ⌊Q/2⌋ unconditionally at t = 0 for every two-block diagonal partition (d ≥ 4, Q = q₁ + q₂ > 2d, gcd (Q, d) = gcd (q₂, d) = 1) in the single-lift regime q₁ ≥ 2c, leaving Open Question 1 of: resolving the complementary regime 2 ≤ q₁ < 2c, where negative-side weighted differences fail and rank drops occur at t = 0. We uncover the exact algebraic mechanisms governing 2 ≤ q₁ < 2c through three theorems. First, we prove the Coupled Positive-Negative Second-Difference Lemma (): whenever two positive coordinates (i, ℓ) carry weights with difference Δu:= u_(ℓ) − u_(i) ≥ 1 and a negative coordinate j carries unit weight v_(j) = 1, any balanced orbit with a_(i) ≤ p_(i) − 2, a_(ℓ) ≥ 2, and b_(j) ≥ 2Δu admits the three-point coupled progression (a_(i) + t, a_(ℓ) − t; b_(j) − tΔu) (t = 0, 1, 2) at fixed remaining coordinates, forcing α_(i) + α_(ℓ) + (Δu)²β_(j) = 0; subtracting the first-difference equations of two coupled starting points sharing b_(j) cancels β_(j) identically to yield (a_(i)^(′) − a_(i))α_(i) = (a_(ℓ)^(′) − a_(ℓ))α_(ℓ), so any three non-collinear starting points immediately force α_(i) = α_(ℓ) = β_(j) = 0. Second, we prove the Unconditional Even-Sum Coprime Positive-Flip Theorem (): whenever S = (q₁ + cq₂)/d is even and gcd (S/2, c) = 1, the unshifted realization u = (S/2, S/2), v = (1, c) attains full rank 4 and H^(*)(d, d; q₁, q₂) ≤ ⌊Q/2⌋ for every 2 ≤ q₁ < 2c. Third, we prove the Exact Congruence-Mirror Collision and Coupled Non-Collinearity Theorem (): on odd S with q₁ = c = d and d ∣ u₂ (resp. d ∣ u₁), every balanced orbit satisfies b₁(d − b₁) = a₁(d − a₁) (resp. a₂(d − a₂)) identically (rank ≤ 3 < 4), explaining every odd-S rank drop at t = 0; conversely, whenever three non-collinear coupled starting points exist at b₁ = 2Δu, full rank 4 holds at height ≤ ⌊Q/2⌋. A pure-rational standard-library verifier independently audits 36 coupled second-difference identities, all 126 even-coprime instances, and all 394 complementary q₁ < 2c partitions (d ∈ [4, 12], 2d < Q ≤ 2d + 15, including 100 odd-S non-collinear instances and 168 minimal t = 1 shifts) with zero exceptions, plus an odd-sum congruence-mirror falsification control.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| coupled-positive-negative-second-difference-lemma-reproduction-1.0.0.zip |  | `709458055b18462b8ec8479aef2f6d4124d4736fdca369efc65c9a0fb467e2c3` | [Zenodo](https://zenodo.org/records/25466867/files/coupled-positive-negative-second-difference-lemma-reproduction-1.0.0.zip?download=1) |
| Jung_2026_coupled-positive-negative-second-difference-lemma.pdf |  | `b34a6e6acc3b77dbfc1c11d17fdb55bf0f063435d6d776c458baee5bc30d234b` | [Zenodo](https://zenodo.org/records/25466867/files/Jung_2026_coupled-positive-negative-second-difference-lemma.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_coupled_diff.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_coupled_diff.py` (-ISB, -ISBO): `ALL_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466867](https://doi.org/10.5281/zenodo.25466867) |

## Cite

```bibtex
@misc{jung25466866,
  author = {Jung, Henry Chan},
  title = {The Coupled Positive-Negative Second-Difference Lemma, Exact Congruence-Mirror Collisions, and Complementary Two-Block Strict-Floor Bounds on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466867}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
