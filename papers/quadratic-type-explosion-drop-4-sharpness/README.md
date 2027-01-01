# Quadratic Type Explosion, Drop-4 Sharpness, and Non-Multiplicity Type-Extremizer Families on Positive Syzygy Boxes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25468009](https://doi.org/10.5281/zenodo.25468009) · [All versions: 10.5281/zenodo.25468008](https://doi.org/10.5281/zenodo.25468008) · [Zenodo record](https://zenodo.org/records/25468009)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, quadratic type explosion, drop-4 sharpness, non-multiplicity type-extremizer families

## Abstract

For a primitive numerical semigroup S with embedding dimension e = e(S), type t = t(S), and minimal generator m ∈ G(S), the positive syzygy-box Apéry drop d_(m)(S) ≥ 1 measures the minimum number of elements of Ap (S, m) left unpaired by any positive-box involution w ↦ δ + m − w (δ ∈ S). Earlier work established the universal quadratic-in-d upper bound t(S) ≤ e(S) − 1 + max (d − 1, C(d − 1, 2)) for d = d_(m)(S) ≥ 2, proved exact sharpness for d ∈ {1, 2, 3}, and left open whether the Drop-4 ceiling t ≤ e + 2 is sharp, whether super-linear (quadratic) type excess t − e = Θ(d²) actually occurs, and whether infinite non-multiplicity (m > min G(S)) Drop-2 and Drop-3 type-extremizer families exist. We resolve all three questions completely via explicit closed-form constructions: (1) Exact Drop-4 sharpness: for every k ≥ 6 and ℓ ≥ 1, the two-parameter family J_(k, ℓ) satisfies e = k, t = k + 2 = e + 2, and d_(2k + 2)(J_(k, ℓ)) = 4 with unique optimal shift δ = 3(2k + 2)ℓ. (2) Asymptotic quadratic type explosion: for every k ≥ 4 and ℓ ≥ 2, the base-k symmetric modular 2-basis family Q_(k, ℓ) (m = 2k²) satisfies e = d_(2k²) = 4k − 2 and t = 2(k − 1)² + k, giving t - e = (1)/(8)d^2 - (5)/(4)d + 1 and establishing limsup_(d → ∞)T_(max)(d)/d² ∈ [1/8, 1/2] for T_(max)(d):= sup_(d_(m)(S) = d)(t(S) − e(S)). (3) Super-linear threshold witness at d = 7: for every ℓ ≥ 2, the family M_(ℓ) (m = 21) satisfies e = d₂₁ = 7 and t = 14, breaching the linear barrier t − e ≤ d − 2 (7 > 5) at arbitrarily large Frobenius number g_(F)(M_(ℓ)) = 42ℓ + 18. (4) Non-multiplicity Drop-2 and Drop-3 extremizers: for every k ≥ 5, the family N_(k) evaluated at its largest generator m = 6k − 4 > min G(N_(k)) = 2k − 1 achieves e = t = k and d_(6k − 4)(N_(k)) = 2; and for every k ≥ 4, H_(k, 1) evaluated at its largest generator m_(max) = 3k + 1 > 2k + 1 achieves e = k, t = k + 1, and d_(3k + 1)(H_(k, 1)) = 3. All formulas, optimal shifts, and exact Cauchy–Lorentz Gram rank-1 invariants are independently certified by a standalone zero-floating-point Python verifier over ℚ.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_quadratic-type-explosion-drop-4-sharpness.pdf](Jung_2026_quadratic-type-explosion-drop-4-sharpness.pdf) | 165,867 | `d99c427dcf50a33e3d3dc4ddbd8a9cfdacc2948eaba257d0ab0d37899a32b80f` | [Zenodo](https://zenodo.org/records/25468009/files/Jung_2026_quadratic-type-explosion-drop-4-sharpness.pdf?download=1) |
| quadratic-type-explosion-drop-4-sharpness-reproduction-1.0.0.zip | 472,539 | `14f04fc3b52f1a5bd109d3ae7a1f7b27979b3b5149b9dc5592e51b4e21748280` | [Zenodo](https://zenodo.org/records/25468009/files/quadratic-type-explosion-drop-4-sharpness-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_quadtypeexpl.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_quadtypeexpl.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468009](https://doi.org/10.5281/zenodo.25468009) |

## Cite

```bibtex
@misc{jung25468008,
  author = {Jung, Henry Chan},
  title = {Quadratic Type Explosion, Drop-4 Sharpness, and Non-Multiplicity Type-Extremizer Families on Positive Syzygy Boxes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25468009}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
