# Quadratic Type Excess and Fixed-Drop Lifting in Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-02 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.25872508](https://doi.org/10.5281/zenodo.25872508) · [All versions: 10.5281/zenodo.25468031](https://doi.org/10.5281/zenodo.25468031) · [Zenodo record](https://zenodo.org/records/25872508)

**Keywords:** numerical semigroups, Apery set, Cohen-Macaulay type, positive syzygy box, modular 2-basis, lifting operator, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a primitive numerical semigroup S with embedding dimension e = e(S), type t = t(S), and minimal generator m ∈ G(S), let d_(m)(S) ≥ 1 be the positive syzygy-box Apéry drop and T_(max)(d):= sup_(d_(m)(S) = d)(t(S) − e(S)). Companion work proved the upper bound T_max(d) ≤ max(d-2, (1)/(2)(d-1)(d-2) - 1) (giving limsup_(d → ∞)T_(max)(d)/d² ≤ 1/2), obtained limsup_(d → ∞)T_(max)(d)/d² ≥ 1/8 at multiplicity generators along d = 4k − 2, and separately achieved liminf ≥ 1/4 for d ≥ 11 and an h = 2 fixed-drop lift at non-multiplicity generators. Here we give self-contained, multiplicity-generator constructions covering every integer drop and lifting any symmetric complementary modular 2-basis. First, for every h ≥ 2, b ≥ max (3, 2h − 2), and ℓ ≥ 2, we construct the symmetric modular 2-basis family W_(h, b, ℓ) on modulus m = (2h + 1)b + 4h + 1, whose no-wrap and wrap layer-2 blocks separate cleanly modulo 2h + 1 with exact complement duality R₂⁻ = m − R₂⁺. Setting h = ⌊d/4⌋ and b = d − 2h − 1 realizes every integer d ≥ 8 with e = d_(m) = d and exact closed-form excess t(W_h,b,) - e(W_h,b,) = (d^2 - 4d - (d 4)^2)/(4) > d - 2(further improved by +2 to (d² − 4d − 1)/4 for every d ≡ 3 (mod 4), d ≥ 11, via b = 2h − 2). Together with the explicit d = 7 base (21, 1, 2, 8, 13, 19, 20) and the companion upper bound, this yields T_(max)(d) > d − 2 for every integer d ≥ 7 and establishes the two-layer multiplicity-generator lower bound inside [1/4, 1/2] (subsequent height-4 companion work reaches the 1/2 ceiling;):(1)/(4) ≤ liminf_d→∞ T_max(d)d^2 ≤ limsup_d→∞ T_max(d)d^2 ≤ (1)/(2).Second, we prove a general K-fold height-(3, 5, 8) lifting theorem: given any symmetric complementary 2-basis (m₀, R₁) with base drop d₀ and type t₀, the lifted semigroup ℒ_(K)(m₀, R₁) on modulus M = Km₀ increases both e and t byp = {K-1}{2}m_0 → ∞ while keeping d_(M)(ℒ_(K)) = d₀ and t − e = t₀ − d₀ strictly invariant. We also exhibit five improved symmetric complementary witnesses for d = 8, …, 12 that surpass W_(h, b, ℓ) (reaching 29/121 ≈ 0.240 at d = 11). The constructions are checked on finite grids (every d = 8, …, 23, extended b = 2h − 2, representative lifts up to K = 7, and all five small-d witnesses) by a standalone zero-floating-point Python verifier over ℚ; the general statements for all d ≥ 8 and all admissible K rest on the proofs.

Open question. Two-layer symmetric complementary constant (continuing Mrose [cited in the paper] and Kohonen [cited in the paper]). For classical finite additive 2-bases covering an interval [0, n], the asymptotic range coefficient liminf n(k)/k² was raised from 1/4 to 2/7 by Mrose [cited in the paper] and to 85/294 ≈ 0.2891 by Kohonen [cited in the paper]. Can a generalized Mrose–Kohonen construction be symmetrized into a symmetric complementary modular 2-basis (satisfying R₁ = m₀ − R₁, R₂⁻ = m₀ − R₂⁺, …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_quarter-quadratic-type-rigidity-super-linear.pdf](Jung_2026_quarter-quadratic-type-rigidity-super-linear.pdf) | 199,273 | `4640c1bad1b34a14d176826efcb3db90bd5e89a7b38c4b6bc2531ac2688a4622` | [Zenodo](https://zenodo.org/records/25872508/files/Jung_2026_quarter-quadratic-type-rigidity-super-linear.pdf?download=1) |
| quarter-quadratic-type-rigidity-super-linear-reproduction-1.0.3.zip | 255,457 | `67a63c242985afa8089cfd014b3b3a196381990707a05dc2d6e502fb857487be` | [Zenodo](https://zenodo.org/records/25872508/files/quarter-quadratic-type-rigidity-super-linear-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_quarterquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_quarterquad.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-02 | [10.5281/zenodo.25872508](https://doi.org/10.5281/zenodo.25872508) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25839898](https://doi.org/10.5281/zenodo.25839898) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25837576](https://doi.org/10.5281/zenodo.25837576) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25468032](https://doi.org/10.5281/zenodo.25468032) |

## Cite

```bibtex
@misc{jung25468031,
  author = {Jung, Henry Chan},
  title = {Quadratic Type Excess and Fixed-Drop Lifting in Numerical Semigroups},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25872508}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
