# Certified Prime-Level Stability Constants for the Lowest Landau Level Abrikosov Ratio

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25776925](https://doi.org/10.5281/zenodo.25776925) · [All versions: 10.5281/zenodo.25615458](https://doi.org/10.5281/zenodo.25615458) · [Zenodo record](https://zenodo.org/records/25776925)

**Keywords:** Abrikosov ratio, lowest Landau level, exact rational verification, hexagonal lattice, stability constants, prime levels, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Qihao Cheng’s conditional analysis of the Abrikosov ratio in the lowest Landau level (arXiv:2612.12459v1, conditional on Hypothesis 4.2 / (G)), we record three exact, machine-verified results and clearly delineate their scope. Define the symmetric phase-space loss ε(v):= min (1 − max_(t)p_(t), 1 − max_(y)q_(y)) for a unit vector v ∈ ℂ^(p) ⊗ K. First, Parseval’s identity in each variable (for k = 1 this is Cheng’s mass relation (4.8)) and inclusion–exclusion yield an exact defect identity for E_(p)(v) on ℂ^(p) ⊗ K, from which we obtain an exact self-dual witness ratio (p + √(p))/(p - 2) verified over Q(√(p)) on the tested grid of 13 odd primes 3 ≤ p ≤ 43; in particular, any valid constant at p = 7 satisfies C₇ > 19/10 = 1.900 (refuting C₇ = 1). Second, in the scalar (k = 1) case, a two-scalar (ε, α) reduction and exact rational box subdivision certify explicit prime-level constants for ε(v) ≤ C_(p)E_(p)(v) at p = 7 and p ≥ 13 (valid but loose relative to the self-dual witness), alongside the one-line inequality E_(p)(v) ≥ 2ε(v) − 1. Third, still conditional on Hypothesis 4.2 (G), rounding the midpoint ratio bounds of Cheng’s Proposition 4.3 down at 10⁻⁵ instead of 10⁻³, with the sine evaluated by a degree-11 alternating Taylor lower bound, improves the far-regime coefficient of that proposition by nearly two percent (exact values appear in the body). We do not claim a global level-p replacement for Cheng’s Theorem 5.10, and every comparison is measured solely against Cheng’s constants (those of Proposition 4.3 and Theorem 5.10 being conditional on (G); Lemma 5.9 is unconditional). Closing the gap between the certified scalar constant C₇ = 6 and the self-dual witness ratio (7 + √(7))/5 ≈ 1.929 is the natural next step.

Open question. Closing the k = 1 gap at p = 7. Our certified scalar constant is C₇ = 6 (sharpened from 29), while the self-dual witness gives the lower bound C₇ > 19/10 = 1.900 (with witness ratio (7+√(7))/5 ≈ 1.929). Does a sharper analytic or subdivided certificate bring C₇ below 2, and does the ratio (p + √(p))/(p - 2) attain the supremum for every odd prime p ≥ 7?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| abrikosov-lll-constants-reproduction-1.0.4.zip |  | `3bc96cd36791e3fc1095d6d3ce5dd61a973560baa0b5f87b61ff954400a51179` | [Zenodo](https://zenodo.org/records/25776925/files/abrikosov-lll-constants-reproduction-1.0.4.zip?download=1) |
| Jung_2026_abrikosov-lll-constants.pdf |  | `c8637cfc105be863b82b4ee5365680e6072e427a4c92983534a4df610ab059c6` | [Zenodo](https://zenodo.org/records/25776925/files/Jung_2026_abrikosov-lll-constants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `code`, `lean`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_abrikosov_lll_replay.c` (-O0, -O3): `SUMMARY: 5/5 PASS`
- `AbrikosovLLLConstants.lean`: ` Quot.sound]`
- `certify_bound_N.py` (-ISB, -ISBO): `OVERALL: PASS`
- `check_independent_abrikosov_lll_constants.py` (-ISB, -ISBO): `RESULT: ALL PASS`
- `verify_abrikosov_lll_constants.py` (-ISB, -ISBO): `CANONICAL_DIGEST: fa3d17c96c050cbb2b281bb5c1a86469e22cf27c800e0b7c5a93cc88ce93c048`
- `verify_abrikosov_lll_constants_second.py` (-ISB, -ISBO): `OVERALL: ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25776925](https://doi.org/10.5281/zenodo.25776925) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25740900](https://doi.org/10.5281/zenodo.25740900) |
| 1.0.2 | 2026-12-28 | [10.5281/zenodo.25699342](https://doi.org/10.5281/zenodo.25699342) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25658053](https://doi.org/10.5281/zenodo.25658053) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25615459](https://doi.org/10.5281/zenodo.25615459) |

## Cite

```bibtex
@misc{jung25615458,
  author = {Jung, Henry Chan},
  title = {Certified Prime-Level Stability Constants for the Lowest Landau Level Abrikosov Ratio},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25776925}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
