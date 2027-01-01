# Four-Point Impossibility and Exact Zero-Radical Upper Bounds for Asymmetric Bounded Fourth Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25430233](https://doi.org/10.5281/zenodo.25430233) · [All versions: 10.5281/zenodo.25430232](https://doi.org/10.5281/zenodo.25430232) · [Zenodo record](https://zenodo.org/records/25430233)

**Keywords:** fourth central moment, kurtosis, asymmetric support, mean absolute deviation, Stieltjes dual, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a centered random variable Y ∈ [−L, R] (L, R > 0, L + R = 1) with fixed mean absolute deviation d = 𝔼|Y| and fixed variance v = 𝔼[Y²], the universal symmetric majorant U₄^(sym)(M, d, v) with M = max (L, R) is exact when L = R = 1/2 but can be strictly loose when L ≠ R. Writing s = min (L, R) < M = max (L, R), we prove an exact four-point impossibility theorem: no valid piecewise-quadratic dual majorant ϕ(t) = a₀ + a₂t² + a₁t₊ + b₁t₋ ≥ t⁴ on [−s, M] can simultaneously attain four-point contact on {−s, −y, x, M} with 0 < y < s and 0 < x < M. Every strictly asymmetric interior extremizer therefore collapses to at most three support points across three completely radical-free, pure-rational regimes: (S) {−x, x, M} recovering U₄^(sym)(M, d, v) exactly whenever x = (Md − v)/(M − d) ≤ s; (B) {−s, x, M} with x = (ds² + dMs − 2vs)/(2Ms − d); and (C) {−s, −y, M} with y = (dM² + dsM − 2vM)/(2sM − d). Non-negativity of the opposite-side quartic residual reduces to a single cubic q(u) = u³ + Su² + A₁u + A₀ ≥ 0 on [0, S], certified exactly without radicals via P² ≥ 4D³ (D = S² − 3A₁, P = 27A₀ − 9SA₁ + 2S³). Pure-rational verification confirms 9/9 checks across all 1,230/1,230 feasible grid points (zero uncovered, 1,230/1,230 strong-duality certified, 438/984 asymmetric strict wins over U₄^(sym), 546 exact ties, 0 violations), with maximum drops of 11/27 = 40.74% on the pinned lower wall, 33.15% in regime (B), and 22.08% in regime (C).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_four-point-impossibility-exact-zero-radical.pdf |  | `d73bf1ae2df62d1b1f33ffdcc8a1394bb256094fe13fdba15c1e09c661c73191` | [Zenodo](https://zenodo.org/records/25430233/files/Jung_2026_four-point-impossibility-exact-zero-radical.pdf?download=1) |
| four-point-impossibility-exact-zero-radical-reproduction-1.0.0.zip |  | `29381d62bd9489d563d922d547c0f6d53bfddb3bb40725e289fb149c660bc185` | [Zenodo](https://zenodo.org/records/25430233/files/four-point-impossibility-exact-zero-radical-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_kurtosis_asym.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_kurtosis_asym.py` (-ISB, -ISBO): `EX_S=(Fraction(1, 5), Fraction(4, 75), Fraction(43, 12500), Fraction(4357997163, 9800000000000), Fraction(4357997163, 98`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25430233](https://doi.org/10.5281/zenodo.25430233) |

## Cite

```bibtex
@misc{jung25430232,
  author = {Jung, Henry Chan},
  title = {Four-Point Impossibility and Exact Zero-Radical Upper Bounds for Asymmetric Bounded Fourth Central Moments},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25430233}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
