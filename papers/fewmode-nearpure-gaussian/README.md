# Exact Complex-Disk Reduction and Few-Mode Near-Pure Lower Bounds for Non-Adaptive Bosonic Gaussian State Learning: Closing n=4 Under O(ε) Impurity; n=2,3 Gaps Remaining Open

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25606256](https://doi.org/10.5281/zenodo.25606256) · [All versions: 10.5281/zenodo.25584777](https://doi.org/10.5281/zenodo.25584777) · [Zenodo record](https://zenodo.org/records/25606256)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact complex-disk reduction, few-mode near-pure lower bounds, non-adaptive bosonic gaussian state learning

## Abstract

Pan, Zhang, Chen, and Preskill proved that single-copy non-adaptive Gaussian learning of n-mode zero-mean states with energy bound E requires Ω(E²log (1/δ)/ε²) copies under an O(ε) impurity promise for n ≥ 5, leaving few-mode systems (2 ≤ n < 5) open because dropping the anti-squeezed covariance term causes the inverse-moment bound to diverge at n ≤ 4. Retaining both the anti-squeezed rank-one block and the exact diagonal measurement spectrum, we reduce the Fisher sensitivity s(F, M) = F^(T)C_(F)⁻¹F to a closed-form expression in a single complex-disk variable W(F,M) ∈ D, bounded uniformly by min (2a, 12/|1 − W|). Directional independence on the sphere shifts the disk-boundary tail exponent by one half-power, yielding measurement-uniform sample-complexity lower bounds under O(ε) impurity of Ω(E²/ε²) for n = 4, Ω(E²/(ε²log (2E))) for n = 3, and Ω(E^(3/2)/ε²) for n = 2 (each times log (1/δ)). This settles n = 4 at the quadratic rate and rules out linear-in-E scaling for n ∈ {2, 3, 4} under the O(ε) impurity promise; for n = 2 and n = 3, a potential homodyne gain of up to √(E) and log (2E), respectively, remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_fewmode-nearpure-gaussian.pdf |  | `186edbedece691a94db9929a67b7017bf872d475c2daa8e818c373ed987d4377` | [Zenodo](https://zenodo.org/records/25606256/files/Jung_2026_fewmode-nearpure-gaussian.pdf?download=1) |
| fewmode-nearpure-gaussian-reproduction-1.0.3.zip |  | `5e81933baf129e4fc5cb4ae6a1144da767507d769a7a7031a12100d5eac3f4b2` | [Zenodo](https://zenodo.org/records/25606256/files/fewmode-nearpure-gaussian-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `lean`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `preskill_2612_18669_fewmode_nearpure.lean`: `'PreskillFewModeNearPure.near_pure_impurity_bound_k1' depends on axioms: [propext, Quot.sound]`
- `verify_preskill_2612_18669.c` (-O0, -O3): `TOTAL=200 FNV1A_64=85ae589f6eab8469`
- `check_independent_fewmode_gaussian.py` (-ISB, -ISBO): `CHECKS=1990 FAILS=0 MUTATION=0`
- `verify_preskill_2612_18669.py` (-ISB, -ISBO): `TOTAL=200 FNV1A_64=85ae589f6eab8469`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25606256](https://doi.org/10.5281/zenodo.25606256) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25585054](https://doi.org/10.5281/zenodo.25585054) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25584778](https://doi.org/10.5281/zenodo.25584778) |

## Cite

```bibtex
@misc{jung25584777,
  author = {Jung, Henry Chan},
  title = {Exact Complex-Disk Reduction and Few-Mode Near-Pure Lower Bounds for Non-Adaptive Bosonic Gaussian State Learning: Closing n=4 Under O(ε) Impurity; n=2,3 Gaps Remaining Open},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25606256}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
