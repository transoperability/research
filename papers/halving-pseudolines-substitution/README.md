# Uniqueness of Halving-Pseudoline Substitution Words with Balanced Root Ladders

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-28 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25708393](https://doi.org/10.5281/zenodo.25708393) · [All versions: 10.5281/zenodo.25578883](https://doi.org/10.5281/zenodo.25578883) · [Zenodo record](https://zenodo.org/records/25708393)

**Keywords:** halving pseudolines, substitution systems, I2-free matrices, grid capacity, exact integer verification, B2AGI, Transoperability, Theory of Transoperability, ToT, $I_2$-free matrices

## Abstract

Holmsen and Lee (arXiv:2612.34200v1, December 2026) proved a polynomial lower bound H̃(n) ≥ (n/46)^(γ) with γ = log 26/log 13 ≈ 1.2702 for H̃(n), the maximum number of halving crossings in a simple arrangement of n pseudolines (equivalently, halving pseudolines of n points by projective duality), separating pseudolines polynomially from straight lines given the upper bound H(n) ≤ n^(1 + o(1)) announced in a preprint by Gu. Their construction iterates a length-26 robust substitution word S = 0101 101 (1001)³ 101 1010 with dilation factor d = 2 and contraction parameter C = 13. We analyze three structural facets of this substitution framework using exact integer arithmetic. First, we perform an exhaustive exact search over all nine symmetric d = 2 substitution profiles (a, b) with a ≥ 2 even, b ≥ 1 odd, and C = 2a + b ≤ 13: in the narrower visit-constrained box [0, a] × [0, 2b] × [a, 2a] × [0, 2b] × [0, a], no internally robust word exists for C < 13 and S is the unique solution among all pairs with C = 13 (at (a, b) = (4, 5)); in the full Lemma 3.2(ii) box [0, 2a] × [0, 2b] × [0, 4a] × [0, 2b] × [0, 2a], 423 internally robust words exist across the nine parameter pairs, all are I₂-free at k = 1, none survives k = 2 for C < 13, and among all three pairs with C = 13 the only k = 2 survivor is S, at (a, b) = (4, 5). Second, we replace the single seed word with the family of balanced robust root words W_(m) = (0110)^(m)01 (proved robust for all m ≥ 0 with exact trajectory deficits 2m + 2 and square deficits 2m + 3) combining four exact covering regimes—six small even-n roots, W_(m) trajectory deficits 2m + 2 at k = 0 (m = 2, …, 24), B₁(W_(m)) trajectory deficits 26m + 25 at k = 1 (m = 1, …, 25), and the exact B₂(W_(m)) step-square deficit bound 338m + 303 for k ≥ 2 (m = 1, …, 25)—to obtain the constant-factor sharpening H̃(n) ≥ (37n/107)^(γ) for all even n ≥ 2, improving the leading constant by (1702/107)^(γ) > 33. Third, we compute the exact four-coordinate robust grid-capacity law m(2R) = R² − R + 1 for R ∈ {1, …, 8} as a model-level study, and note that within a symmetric template satisfying r₋ ≥ d − 1, r₊ ≥ d − 1, and r₋ + r₊ ≤ d, only d = 2 is admissible. All finite searches, B₁/B₂ checks, grid-capacity values, and integer exponent inequalities are verified by a standalone standard-library Python script with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| halving-pseudolines-substitution-reproduction-1.0.6.zip |  | `e275279f50bc9a49e6b8ca96079b2aeb9ee7547c835294a473120f83cd1a085a` | [Zenodo](https://zenodo.org/records/25708393/files/halving-pseudolines-substitution-reproduction-1.0.6.zip?download=1) |
| Jung_2026_halving-pseudolines-substitution.pdf |  | `1f1f40a5e1f423d5c8ccd22a302a81d69009579600bae654c8a00994472a6fa5` | [Zenodo](https://zenodo.org/records/25708393/files/Jung_2026_halving-pseudolines-substitution.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_halving_substitution.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_halving_substitution.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=333cf4a744fbeee4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-28 | [10.5281/zenodo.25708393](https://doi.org/10.5281/zenodo.25708393) |
| 1.0.5 | 2026-12-28 | [10.5281/zenodo.25701584](https://doi.org/10.5281/zenodo.25701584) |
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25698349](https://doi.org/10.5281/zenodo.25698349) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25688121](https://doi.org/10.5281/zenodo.25688121) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673337](https://doi.org/10.5281/zenodo.25673337) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25651398](https://doi.org/10.5281/zenodo.25651398) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25578884](https://doi.org/10.5281/zenodo.25578884) |

## Cite

```bibtex
@misc{jung25578883,
  author = {Jung, Henry Chan},
  title = {Uniqueness of Halving-Pseudoline Substitution Words with Balanced Root Ladders},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25708393}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
