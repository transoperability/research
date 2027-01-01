# Exact Stability Constants and Conditional Bounds for the Lowest Landau Level Abrikosov Ratio at Prime Levels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25615459](https://doi.org/10.5281/zenodo.25615459) · [All versions: 10.5281/zenodo.25615458](https://doi.org/10.5281/zenodo.25615458) · [Zenodo record](https://zenodo.org/records/25615459)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact stability constants, conditional bounds, lowest landau level abrikosov ratio, Abrikosov ratio

## Abstract

Building on Qihao Cheng’s conditional analysis of the Abrikosov ratio in the lowest Landau level (arXiv:2612.12459v1, conditional on Hypothesis 4.2 / (G)), we record three exact, machine-verified results and clearly delineate their scope. First, applying inclusion–exclusion to Cheng’s Parseval relation (4.8) yields an exact defect identity for E_(p)(v) on ℂ^(p) ⊗ K, from which we obtain an exact self-dual witness ratio (p + √(p))/(p - 2) verified over Q(√(p)) on the tested grid of 13 odd primes 3 ≤ p ≤ 43; in particular, any valid constant at p = 7 satisfies C₇ > 19/10 (refuting C₇ = 1). Second, in the scalar (k = 1) case, a two-scalar (ε, α) reduction and exact rational box subdivision certify explicit prime-level constants for p = 7 and p ≥ 13 (valid but loose relative to the self-dual witness), alongside the one-line inequality E_(p)(v) ≥ 2ε − 1. Third, still conditional on Hypothesis 4.2 (G), a degree-11 sine lower bound strictly improves Cheng’s Proposition 4.3 far-regime coefficient by nearly two percent (exact values appear in the body). We do not claim a global level-p replacement for Cheng’s Theorem 5.10, and every comparison is measured solely against Cheng’s conditional constants rather than Yi Yu’s unconditional polynomial bound (doi:10.5281/zenodo.25158704).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| abrikosov-lll-constants-reproduction-1.0.0.zip | 137,459 | `19f55c9ab404d947afb1ee2e39770d03929d6f0397053f55233c43600b794bf2` | [Zenodo](https://zenodo.org/records/25615459/files/abrikosov-lll-constants-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_abrikosov-lll-constants.pdf](Jung_2026_abrikosov-lll-constants.pdf) | 98,926 | `14b2893aa3aa98482f945f5d630e0f69223f12ddf338c86d247f577f38c14e78` | [Zenodo](https://zenodo.org/records/25615459/files/Jung_2026_abrikosov-lll-constants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_abrikosov_lll_replay.c` (-O0, -O3): `SUMMARY: 5/5 PASS`
- `AbrikosovLLLConstants.lean`: ` Quot.sound]`
- `check_independent_abrikosov_lll_constants.py` (-ISB, -ISBO): `RESULT: ALL PASS`
- `verify_abrikosov_lll_constants.py` (-ISB, -ISBO): `CANONICAL_DIGEST: c9bc8009ed106416c8ebb101a2cd0b2a71d0fdf5aaee161d8f90901c49b603c2`
- `verify_abrikosov_lll_constants_second.py` (-ISB, -ISBO): `OVERALL: ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615459](https://doi.org/10.5281/zenodo.25615459) |

## Cite

```bibtex
@misc{jung25615458,
  author = {Jung, Henry Chan},
  title = {Exact Stability Constants and Conditional Bounds for the Lowest Landau Level Abrikosov Ratio at Prime Levels},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25615459}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
