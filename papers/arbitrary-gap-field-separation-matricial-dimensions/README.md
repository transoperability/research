# Arbitrary-Gap Field Separation for Matricial Dimensions of Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25833956](https://doi.org/10.5281/zenodo.25833956) · [All versions: 10.5281/zenodo.25819966](https://doi.org/10.5281/zenodo.25819966) · [Zenodo record](https://zenodo.org/records/25833956)

**Keywords:** numerical semigroups, matricial dimension, ramification index, number fields, power-integral matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Chinn, Garcia, Tanaci, and Zhu (arXiv:2612.41322v1), who resolved both Problem 1 (invariance of mdim_(𝕂)S = 2 via Theorem 3.1) and Problem 2 (a constant additive gap 1 at dimension 3 via Theorem 5.1 and Remark 5.13 under p ∤ (b − 1)), we extend field separation to every dimension d ≥ 3, every rational prime p, and every ramification threshold b ≥ 2 (removing the p ∤ (b − 1) restriction). First, we prove a universal recurrence collapse lemma for degrees d ≤ D ≤ 2d − 3. Second, combining this collapse with a new Branch 2 (p ∣ (b − 1)) parameter construction and a (2d − 2) × (2d − 2) rational lifting, we construct explicit numerical semigroups T_(p, b)^((d)) satisfying mdim_(𝕂)T_(p, b)^((d)) = d if ν_(𝔭)(p) ≥ b for some nonzero prime ideal 𝔭 of 𝒪_(𝕂), and 2d − 2 otherwise. This closes the Remark 5.13 / Example 5.14 gap (e.g., U_(2, 3)⁽³⁾ separates Q([3]2) from Q(√(2)) with dimensions 3 vs. 4, and U_(2, 3)⁽⁴⁾ gives 4 vs. 6), yields unbounded additive gaps g → ∞ over every number field 𝕂 ≠ ℚ (choosing a ramified prime p ∣ disc (𝕂)), and shows that the restriction-of-scalars ratio 2 = [𝕂: ℚ] for every quadratic field 𝕂 is approached asymptotically as (2d − 2)/d → 2 (not attained by this family). All finite checks are reproduced exactly by a standalone pure-Python verifier with zero external dependencies.

Open question. For a number field 𝕂 of degree n = [𝕂: ℚ] ≥ 3, does there exist a family of numerical semigroups S_(d) with mdim_(𝕂)S_(d) = d and lim_(d → ∞)mdim_(ℚ)S_(d)/d = n (or strictly > 2)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| arbitrary-gap-field-separation-matricial-dimensions-reproduction-1.0.2.zip |  | `1433a0ccdb946c61e60cfa70c5e316a438e6430e65a8e7165bf867326c5d1a3e` | [Zenodo](https://zenodo.org/records/25833956/files/arbitrary-gap-field-separation-matricial-dimensions-reproduction-1.0.2.zip?download=1) |
| Jung_2026_arbitrary-gap-field-separation-matricial-dimensions.pdf |  | `ea4d14d7a0a4d7c86a906b020716d3274c25a0913ceb4f8eb31319259e2f3182` | [Zenodo](https://zenodo.org/records/25833956/files/Jung_2026_arbitrary-gap-field-separation-matricial-dimensions.pdf?download=1) |

## Machine check before release

- `verify_matricial_gap.py` (-ISB, -ISBO): `VERIFIER_STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-31 | [10.5281/zenodo.25833956](https://doi.org/10.5281/zenodo.25833956) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830941](https://doi.org/10.5281/zenodo.25830941) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819967](https://doi.org/10.5281/zenodo.25819967) |

## Cite

```bibtex
@misc{jung25819966,
  author = {Jung, Henry Chan},
  title = {Arbitrary-Gap Field Separation for Matricial Dimensions of Numerical Semigroups},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25833956}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
