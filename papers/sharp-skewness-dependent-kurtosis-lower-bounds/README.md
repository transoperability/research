# Sharp Skewness-Dependent Kurtosis Lower Bounds on R via Global Quartic Duality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25870050](https://doi.org/10.5281/zenodo.25870050) · [All versions: 10.5281/zenodo.25455824](https://doi.org/10.5281/zenodo.25455824) · [Zenodo record](https://zenodo.org/records/25870050)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, sharp skewness-dependent kurtosis lower bounds, global quartic duality, kurtosis lower bound, skewness

## Abstract

We establish the exact global lower bound on the fourth moment and kurtosis of any zero-mean real random variable X with prescribed mean absolute deviation about the mean d = 𝔼[|X|] > 0, variance v = 𝔼[X²] > d², and third central moment γ = 𝔼[X³] satisfying γ² ≤ 4v³(v − d²)/d². Without imposing any bounded-support assumption, we prove 𝔼[X⁴] ≥ v³/d² + 3γ²/(4v), equivalently Kurt(X) ≥ v/d^2 + (3)/(4)S^2, where S = γ/v^(3/2) is the skewness. The proof is an explicit closed-form piecewise-quartic dual certificate on all of ℝ whose zero set is exactly {−a, 0, x}, isolating the unique minimizer supported on {−a, 0, x} (two-point, on {−a, x}, at the boundary p₀ = 0) with a = v/d − γ/(2v) and x = v/d + γ/(2v). The bound strictly improves Pearson’s classical inequality Kurt (X) ≥ 1 + S² whenever v/d² − 1 > S²/4 (equivalently p₀ > 0), and merges identically with 1 + S² on the two-point boundary p₀ = 0. All algebraic identities, dual-slack nonnegativity checks across positive, negative, and zero skewness, and witness comparisons are verified in exact rational arithmetic using Python’s standard-library fractions.Fraction.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_sharp-skewness-dependent-kurtosis-lower-bounds.pdf](Jung_2026_sharp-skewness-dependent-kurtosis-lower-bounds.pdf) | 148,230 | `35ef141cc4bced0da4b5d829ddc3eb760d43ccc0f23f5a38f87e59f5e0a8fc46` | [Zenodo](https://zenodo.org/records/25870050/files/Jung_2026_sharp-skewness-dependent-kurtosis-lower-bounds.pdf?download=1) |
| sharp-skewness-dependent-kurtosis-lower-bounds-reproduction-1.0.2.zip | 183,559 | `3e7014b36b5fa2e8e0546e701d55cd29a9090d19a4da9321cf6b058884244533` | [Zenodo](https://zenodo.org/records/25870050/files/sharp-skewness-dependent-kurtosis-lower-bounds-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_lower.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_lower.py` (-ISB, -ISBO): `SUMMARY=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-02 | [10.5281/zenodo.25870050](https://doi.org/10.5281/zenodo.25870050) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25858215](https://doi.org/10.5281/zenodo.25858215) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25455825](https://doi.org/10.5281/zenodo.25455825) |

## Cite

```bibtex
@misc{jung25455824,
  author = {Jung, Henry Chan},
  title = {Sharp Skewness-Dependent Kurtosis Lower Bounds on R via Global Quartic Duality},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25870050}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
