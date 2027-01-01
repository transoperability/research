# Uniqueness, Grid Capacity, and Balanced Root Words for Halving-Pseudoline Substitution Constructions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25651398](https://doi.org/10.5281/zenodo.25651398) · [All versions: 10.5281/zenodo.25578883](https://doi.org/10.5281/zenodo.25578883) · [Zenodo record](https://zenodo.org/records/25651398)

**Keywords:** halving pseudolines, substitution systems, I2-free matrices, grid capacity, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Holmsen and Lee (arXiv:2612.34200v1, December 2026) proved a polynomial lower bound H̃(n) ≥ (n/46)^(γ) with γ = log 26/log 13 ≈ 1.2702 for the maximum number of halving pseudolines of n points in the plane, separating pseudolines polynomially from straight lines in light of Gu’s upper bound H(n) ≤ n^(1 + o(1)). Their construction iterates a length-26 robust substitution word S = 0101 101 (1001)³ 101 1010 with dilation factor d = 2 and contraction parameter C = 13. We analyze three structural facets of this substitution framework using exact integer arithmetic. First, within a symmetric template satisfying r₋ ≥ d − 1, r₊ ≥ d − 1, and r₋ + r₊ ≤ d, only d = 2 is admissible. Second, we perform an exhaustive exact search over all nine symmetric d = 2 substitution profiles (a, b) with a ≥ 2 even, b ≥ 1 odd, and C = 2a + b ≤ 13: in the narrower visit-constrained box [0, a] × [0, 2b] × [a, 2a] × [0, 2b] × [0, a], no internally robust word exists for C < 13 and S is the unique solution among all pairs with C = 13 (at (a, b) = (4, 5)); in the full Lemma 3.2(ii) box [0, 2a] × [0, 2b] × [0, 4a] × [0, 2b] × [0, 2a], 423 internally robust words exist across the nine parameter pairs, all are I₂-free at k = 1, none survives k = 2 for C < 13, and among all three pairs with C = 13 the only k = 2 survivor is S, at (a, b) = (4, 5). Third, we compute the exact four-coordinate robust grid-capacity law m(2R) = R² − R + 1 for R ∈ {2, 3, 4, 5} as a model-level study, and we replace the single seed word with a family of balanced robust root words W_(m) = (0110)^(m)01 (m = 2, …, 43) plus small even-n roots to obtain the constant-factor sharpening H̃(n) ≥ (5n/16)^(γ) for all even n ≥ 2, improving the leading constant by (230/16)^(γ) > 29.5. All finite searches, B₁/B₂ checks, grid-capacity values, and integer exponent inequalities are verified by a standalone standard-library Python script with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_halving-pseudolines-substitution.pdf](Jung_2026_halving-pseudolines-substitution.pdf) | 111,242 | `2d5c77fc5b6190b99eec6d9bfc2928c3fe2cca48ff20597ca1da824fde330b0a` | [Zenodo](https://zenodo.org/records/25651398/files/Jung_2026_halving-pseudolines-substitution.pdf?download=1) |
| halving-pseudolines-substitution-reproduction-1.0.1.zip | 128,698 | `a9db3ae34ded297b17f6966e66fbff98bc9c6e17c46226ccc32a566eb8f634ed` | [Zenodo](https://zenodo.org/records/25651398/files/halving-pseudolines-substitution-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_halving_substitution.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_halving_substitution.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=d0f4f2c4830108a3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651398](https://doi.org/10.5281/zenodo.25651398) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578884](https://doi.org/10.5281/zenodo.25578884) |

## Cite

```bibtex
@misc{jung25578883,
  author = {Jung, Henry Chan},
  title = {Uniqueness, Grid Capacity, and Balanced Root Words for Halving-Pseudoline Substitution Constructions},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25651398}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
