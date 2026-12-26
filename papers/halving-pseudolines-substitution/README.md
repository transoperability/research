# Uniqueness, Grid Capacity, and Balanced Root Words for Halving-Pseudoline Substitution Constructions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-24 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25578884](https://doi.org/10.5281/zenodo.25578884) · [All versions: 10.5281/zenodo.25578883](https://doi.org/10.5281/zenodo.25578883) · [Zenodo record](https://zenodo.org/records/25578884)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, uniqueness, grid capacity, balanced root words

## Abstract

Holmsen and Lee (arXiv:2612.34200v1, December 2026) proved a polynomial lower bound H̃(n) ≥ (n/46)^(γ) with γ = log 26/log 13 ≈ 1.2702 for the maximum number of halving pseudolines of n points in the plane, separating pseudolines polynomially from straight lines in light of Gu’s upper bound H(n) ≤ n^(1 + o(1)). Their construction iterates a length-26 robust substitution word S = 0101 101 (1001)³ 101 1010 with dilation factor d = 2 and contraction parameter C = 13. We analyze three structural facets of this substitution framework using exact integer arithmetic. First, within a symmetric template satisfying r₋ ≥ d − 1, r₊ ≥ d − 1, and r₋ + r₊ ≤ d, only d = 2 is admissible. Second, we perform an exhaustive exact search over all symmetric d = 2 substitution profiles (a, b) with C = 2a + b ≤ 13: in the narrower visit-constrained box [0, a] × [0, 2b] × [a, 2a] × [0, 2b] × [0, a], no internally robust word exists for C < 13 and S is the unique solution at (a, b) = (4, 5); in the full Lemma 3.2(ii) box [0, 2a] × [0, 2b] × [0, 4a] × [0, 2b] × [0, 2a], 306 internally robust words exist across the seven parameter pairs, all 306 are I₂-free at iterate k = 1, none survives I₂-freeness at iterate k = 2 for C < 13, and at (a, b) = (4, 5) only S survives at k = 2. Third, we compute the exact four-coordinate robust grid-capacity law m(2R) = R² − R + 1 for R ∈ {2, 3, 4, 5} as a model-level study, and we replace the single seed word with a family of balanced robust root words W_(m) = (0110)^(m)01 (m = 2, …, 43) plus small even-n roots to obtain the constant-factor sharpening H̃(n) ≥ (5n/16)^(γ) for all even n ≥ 2, improving the leading constant by (230/16)^(γ) > 29.5. All finite searches, B₁/B₂ checks, grid-capacity values, and integer exponent inequalities are verified by a standalone standard-library Python script with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_halving-pseudolines-substitution.pdf](Jung_2026_halving-pseudolines-substitution.pdf) | 108,626 | `0067853fb4cf57345c32f710ac641cf106e59f689ab1f1afdb510336c5a4d7f4` | [Zenodo](https://zenodo.org/records/25578884/files/Jung_2026_halving-pseudolines-substitution.pdf?download=1) |
| halving-pseudolines-substitution-reproduction-1.0.0.zip | 124,007 | `54ae1c029ad7fb184c2e7af4ccaf157a0786e8553f55442d093bf943bf6ac29a` | [Zenodo](https://zenodo.org/records/25578884/files/halving-pseudolines-substitution-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_halving_substitution.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_halving_substitution.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=d2f49d5dfb799008`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578884](https://doi.org/10.5281/zenodo.25578884) |

## Cite

```bibtex
@misc{jung25578883,
  author = {Jung, Henry Chan},
  title = {Uniqueness, Grid Capacity, and Balanced Root Words for Halving-Pseudoline Substitution Constructions},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25578884}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
