# Intercalate–Transversal Coupling and Isotopy-Class Bias in Sequential Latin Square Sampling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25863185](https://doi.org/10.5281/zenodo.25863185) · [All versions: 10.5281/zenodo.25421461](https://doi.org/10.5281/zenodo.25421461) · [Zenodo record](https://zenodo.org/records/25863185)

**Keywords:** Latin squares, intercalates, transversals, sequential sampling, isotopy classes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Row-by-row sequential uniform sampling P_(seq) of normalized Latin squares ℒ₀(n) (with fixed zeroth row L₀ = (0, 1, …, n − 1)) induces non-uniform square weights at n = 4 and n = 5; for n ∈ {3, 4, 5} it preserves the expected Hamming distance 𝔼_(P_(seq))[d_(H)(C, L)] = n(n − 2) of the uniform measure to the cyclic reference square C_(r, c) ≡ r + c (mod n) (verified exhaustively). We prove that this non-uniformity creates systematic, exact bias at n ∈ {4, 5} on two classical combinatorial invariants: the intercalate count I(L) (number of 2 × 2 Latin subsquares) and the transversal count T(L). For every n ≥ 4, we establish a 2-cycle forcing bound I(L) ≥ c₂(L₁), yielding 𝔼_(P_(seq))[I(L)] ≥ C(n, 2)D_(n − 2)/D_(n) (approaching 1/2 as n → ∞), where c₂(L₁) counts transpositions in row 1 relative to L₀ and D_(n) is the derangement count. For every odd prime p ≥ 5, the cyclic square ℤ_(p) satisfies I(ℤ_(p)) = 0 and T(ℤ_(p)) ≥ p(p − 2) (exact at p = 5 with 15, strict at p = 7 with 133). For n ∈ {4, 5}, citing the classical two-isotopy-class classification, exhaustive enumeration verifies the affine coupling identities T(L) = I(L) − 4 (n = 4) and 3I(L) + T(L) = 15 (n = 5), along with exact rational isotopy-class divergences (TV_(iso) = 1/12, χ_(iso)² = 1/27 at n = 4; TV_(iso) = 75/4004, χ_(iso)² = 75/20449 at n = 5) and full square-level divergences (TV = 1/6, χ²(P_(seq)∥U) = 1/9, χ²(U∥P_(seq)) = 1/8 at n = 4; TV = 295/2002, χ²(P_(seq)∥U) = 1965/20449, χ²(U∥P_(seq)) = 155/1176 at n = 5). While P_(seq) suppresses intercalates at both orders (Δ𝔼[I] = −2/3 at n = 4 and −75/1001 at n = 5), transversal bias reverses sign from Δ𝔼[T] = −2/3 at n = 4 to Δ𝔼[T] = +225/1001 at n = 5, driven by a third-row (44, 13, 2, 1) versus (44, 13, 4, 1) branching split inside the 5-cycle subtree.

Open question. Does P_(seq) continue to satisfy Δ𝔼[I] < 0 and Δ𝔼[T] > 0 at n = 6 (and for general n ≥ 6), and what is the asymptotic sign of Δ𝔼[T] as n → ∞? Start here. Reduce the n = 6 sampling computation by conditioning on the row-1 cycle type (6), (4, 2), (3, 3), (2, 2, 2) and exploiting column-symbol symmetry of normalized prefixes.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_intercalate-transversal-coupling-isotopy-class-bias.pdf](Jung_2026_intercalate-transversal-coupling-isotopy-class-bias.pdf) | 92,430 | `ed8a391dfe8a5262f721178d02151d74fc15daf2bcc1256aa5c489aa0237a457` | [Zenodo](https://zenodo.org/records/25863185/files/Jung_2026_intercalate-transversal-coupling-isotopy-class-bias.pdf?download=1) |
| intercalate-transversal-coupling-isotopy-class-bias-reproduction-1.0.1.zip | 106,541 | `74ec9af5a753f866ddfb719b8a8924d6471b18abbc08cfaff3cd55b8c69ece3c` | [Zenodo](https://zenodo.org/records/25863185/files/intercalate-transversal-coupling-isotopy-class-bias-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `LATIN_INTERCALATE_PASS n3=2 n4=24 n5=1344 dI4=-2/3 dT4=-2/3 dI5=-75/1001 dT5=225/1001 tv4=1/12 tv5=75/4004 tvFull4=1/6 t`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25863185](https://doi.org/10.5281/zenodo.25863185) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421462](https://doi.org/10.5281/zenodo.25421462) |

## Cite

```bibtex
@misc{jung25421461,
  author = {Jung, Henry Chan},
  title = {Intercalate–Transversal Coupling and Isotopy-Class Bias in Sequential Latin Square Sampling},
  year = {2027},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25863185}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
