# Intercalate–Transversal Coupling and Isotopy-Class Bias in Sequential Latin Square Sampling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25421462](https://doi.org/10.5281/zenodo.25421462) · [All versions: 10.5281/zenodo.25421461](https://doi.org/10.5281/zenodo.25421461) · [Zenodo record](https://zenodo.org/records/25421462)

**Keywords:** Latin squares, intercalates, transversals, sequential sampling, isotopy classes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Row-by-row sequential uniform sampling P_(seq) of normalized Latin squares ℒ₀(n) (with fixed first row L₀ = (0, 1, …, n − 1)) is known to preserve the expected Hamming distance 𝔼_(P_(seq))[d_(H)(L₀, L)] = n(n − 2) while inducing non-uniform square weights for n ≥ 4. We prove that this non-uniformity induces systematic, analytically solvable bias on two classical combinatorial invariants: the intercalate count I(L) (number of 2 × 2 Latin subsquares) and the transversal count T(L). For all n ≥ 4, we establish a universal 2-cycle forcing bound I(L) ≥ c₂(L₁), where c₂(L₁) counts transpositions in row 1 relative to L₀, and prove that prime cyclic squares ℤ_(p) (p ≥ 5) satisfy I(ℤ_(p)) = 0 and T(ℤ_(p)) ≥ p(p − 2). For n ∈ {4, 5}, we prove exact affine coupling identities on ℒ₀(n)—T(L) = I(L) − 4 at n = 4 and 3I(L) + T(L) = 15 at n = 5—and compute exact rational isotopy-class distributions, intercalate/transversal expectations, variances, and TV/χ² divergences. Remarkably, while P_(seq) suppresses intercalates at both orders (Δ𝔼[I] = −2/3 at n = 4 and −75/1001 at n = 5), transversal bias undergoes a sign reversal from Δ𝔼[T] = −2/3 at n = 4 to Δ𝔼[T] = +225/1001 at n = 5, driven by a third-row (44, 13, 2, 1) versus (44, 13, 4, 1) branching bifurcation inside the 5-cycle subtree.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_intercalate-transversal-coupling-isotopy-class-bias.pdf](Jung_2026_intercalate-transversal-coupling-isotopy-class-bias.pdf) | 77,300 | `d4b80b5ad7bcc27386a50502f37102f953608209fb24cc425ffe325aba85ff0a` | [Zenodo](https://zenodo.org/records/25421462/files/Jung_2026_intercalate-transversal-coupling-isotopy-class-bias.pdf?download=1) |
| intercalate-transversal-coupling-isotopy-class-bias-reproduction-1.0.0.zip | 85,390 | `bdf1845d42d59489c30e8ddf86b492ac6622dad34dcca0e2e4e297b249a51f0a` | [Zenodo](https://zenodo.org/records/25421462/files/intercalate-transversal-coupling-isotopy-class-bias-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `LATIN_INTERCALATE_PASS n3=2 n4=24 n5=1344 dI4=-2/3 dT4=-2/3 dI5=-75/1001 dT5=225/1001 tv4=1/12 tv5=75/4004`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25421462](https://doi.org/10.5281/zenodo.25421462) |

## Cite

```bibtex
@misc{jung25421461,
  author = {Jung, Henry Chan},
  title = {Intercalate–Transversal Coupling and Isotopy-Class Bias in Sequential Latin Square Sampling},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25421462}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
