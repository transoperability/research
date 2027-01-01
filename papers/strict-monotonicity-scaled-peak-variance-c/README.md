# Strict Monotonicity of the Scaled Peak Variance c(m) and Exact Non-Monotonicity of d1(m)

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25488773](https://doi.org/10.5281/zenodo.25488773) · [All versions: 10.5281/zenodo.25469634](https://doi.org/10.5281/zenodo.25469634) · [Zenodo record](https://zenodo.org/records/25488773)

**Keywords:** moment problem, asymmetric support, even moments, harmonic boundary, universal gap shape, peak scaling, monotonicity, implicit differentiation, counterexample, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every real parameter m ≥ 2, the unique root θ_(m)^(*) ∈ (0, 1) of the critical equation F(m, θ):= mθ² + (1 − θ)^(m)(1 + mθ) − 1 = 0 governs the exact peak location of the universal Phase I even-moment gap shape G_(2k)(θ) at m = 2k − 1 (k ≥ 2). We resolve the monotonicity structure of the scaled peak-variance families c(m):= m(θ_(m)^(*))² and d₁(m):= (m + 1)(θ_(m)^(*))². First, using implicit differentiation and an exact cancellation of the leading 2uθ² term in θ²F_(θ) − 2uF_(m), we prove that c(m) is strictly increasing for all real m ≥ 2, rising from c(2) = 1/2 to lim_(m → ∞)c(m) = 1. Consequently, for every level p ∈ (1/2, 1), θ_(m)^(*) crosses √(p/m) at a unique parameter m^(*)(p) ∈ (2, ∞). Second, we refute global monotonicity of d₁(m) = (m + 1)(θ_(m)^(*))²: it crosses above 1 between m = 15 (k = 8) and m = 16 (odd m = 17, k = 9), attains an interior maximum exceeding 1.017 near m = 36, and descends back toward 1 from above—explicitly certified in exact rational arithmetic by d₁(15) < 1 < d₁(17) and d₁(35) > d₁(51). All chain checks, algebraic identities, radical brackets, and non-monotonicity witnesses are certified over ℚ with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| strict-monotonicity-scaled-peak-variance-c-reproduction-1.0.1.zip | 329,770 | `38988b060eaa5386fe14ad619218ca7283e645ec2d2f9d1d9df2255613b1eb73` | [Zenodo](https://zenodo.org/records/25488773/files/strict-monotonicity-scaled-peak-variance-c-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_strict-monotonicity-scaled-peak-variance-c.pdf](Jung_2026_strict-monotonicity-scaled-peak-variance-c.pdf) | 220,473 | `ac6744fed1421acd249040db180ea0c88aba37c73563fa69cc6c5604ed37aa4b` | [Zenodo](https://zenodo.org/records/25488773/files/Jung_2026_strict-monotonicity-scaled-peak-variance-c.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_scaled_peak_monotonicity.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_scaled_peak_monotonicity.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25488773](https://doi.org/10.5281/zenodo.25488773) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469635](https://doi.org/10.5281/zenodo.25469635) |

## Cite

```bibtex
@misc{jung25469634,
  author = {Jung, Henry Chan},
  title = {Strict Monotonicity of the Scaled Peak Variance c(m) and Exact Non-Monotonicity of d1(m)},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25488773}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
