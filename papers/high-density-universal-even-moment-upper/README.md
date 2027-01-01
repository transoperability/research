# High-Density Universal Even-Moment Upper Envelope on Asymmetric Supports [-L, M]: The Three-Phase k-Invariant Theorem and Complete Classification

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25469499](https://doi.org/10.5281/zenodo.25469499) · [All versions: 10.5281/zenodo.25469498](https://doi.org/10.5281/zenodo.25469498) · [Zenodo record](https://zenodo.org/records/25469499)

**Keywords:** moment problem, asymmetric support, even moments, high-density regime, divided difference, concavity duality, k-invariance, three-phase transition, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let 0 < L < M, L ≤ d < d_harm(L,M):= (2LM)/(L+M), and let 𝒫(L, M, d, v) be the class of Borel probability measures supported on [−L, M] with 𝔼_(μ)[X] = 0, 𝔼_(μ)[|X|] = d, and 𝔼_(μ)[X²] = v over the exact feasible variance interval [v_(sat), v_(hi)], where v_sat:= (L^2 d)/(2L - d) and v_hi:= (d(L+M))/(2). We solve the global upper extremal problem K_(2k)^(max)(L, M, d, v):= sup_(μ ∈ 𝒫(L, M, d, v))𝔼_(μ)[X^(2k)] simultaneously for every integer k ≥ 2, proving a three-phase, completely k-invariant classification separated by the exact thresholds v_(L):= d(L + M) − LM and v_R:= (M^2 d)/(2M - d), which satisfy v_(sat) ≤ v_(L) < v_(R) < v_(hi) (with v_(sat) = v_(L) iff d = L). On Phase I ([v_(sat), v_(L)]), the unique maximizer is μ_(I) on {−L, b, M} certified by a piecewise degree-2k dual using strict concavity on [0, L] and a confluent Newton divided-difference factorization on [0, M]; on Phase II ([v_(L), v_(R)]), it is the symmetric-magnitude law μ_(II) on {−a, a, M}; and on Phase III ([v_(R), v_(hi)]), it is the left-pinned law μ_(III) on {−L, −a, M}. Together with the low-density theory (0 < d < L), this completes the exact closed-form two-sided envelope of all even moments across the entire admissible domain 0 < L < M, 0 < d < d_(harm)(L, M), v ∈ [v_(min), v_(hi)]. All claims are certified over ℚ with zero floating-point arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_high-density-universal-even-moment-upper.pdf |  | `08a1de0596b6e4b722bc108b52bb4c335e1c0dbb275506a6450c37f589e6e6b6` | [Zenodo](https://zenodo.org/records/25469499/files/Jung_2026_high-density-universal-even-moment-upper.pdf?download=1) |
| high-density-universal-even-moment-upper-reproduction-1.0.0.zip |  | `67ecfa7cadca28b019ddeb24dd2011e95ada3d6ce7d4bf715e1cd4ca1181f9e4` | [Zenodo](https://zenodo.org/records/25469499/files/high-density-universal-even-moment-upper-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_high_density_upper.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_high_density_upper.py` (-ISB, -ISBO): `STATUS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25469499](https://doi.org/10.5281/zenodo.25469499) |

## Cite

```bibtex
@misc{jung25469498,
  author = {Jung, Henry Chan},
  title = {High-Density Universal Even-Moment Upper Envelope on Asymmetric Supports [-L, M]: The Three-Phase k-Invariant Theorem and Complete Classification},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25469499}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
