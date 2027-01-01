# Universal Hermite Upper Bounds for Non-Integer and Exponential Absolute Moments Under Prescribed Mean, Mean Absolute Deviation, and Variance

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25547590](https://doi.org/10.5281/zenodo.25547590) · [All versions: 10.5281/zenodo.25521982](https://doi.org/10.5281/zenodo.25521982) · [Zenodo record](https://zenodo.org/records/25547590)

**Keywords:** moment problem, Hermite interpolation, Markov-Krein theorem, mean absolute deviation, moment generating function, absolute moments, B2AGI, Transoperability, Theory of Transoperability, ToT, Markov--Krein theorem, mean

## Abstract

Earlier work established a Hermite quadratic upper bound H_(2k)(L, d, v) for even central moments μ_(2k)(Y) = 𝔼[Y^(2k)] (k ≥ 1) of a centered random variable Y = X − μ on [−L, R] (L, R > 0, L + R = 1) with prescribed mean absolute deviation d = 𝔼|Y| and variance v = 𝔼[Y²] in the feasible trapezoid 𝒯_(L). We observe that the underlying interpolation argument depends solely on the sign of the third derivative: applied to W = |Y| ∈ [0, T], it is the classical Markov–Krein two-moment bound; see also for Laplace transforms. For every function ϕ ∈ C¹([0, T]) three times differentiable on (0, T) (T:= max (L, R)) satisfying ϕ^(‴) ≥ 0 on (0, T), and every (d, v) ∈ 𝒯_(L) with d < T, setting c:= (Td − v)/(T − d) ∈ [0, d] and p_(T):= (d − c)/(T − c) yields 𝔼[ϕ(|Y|)] ≤ H_(ϕ)(L, d, v):= p_(T) ϕ(T) + (1 − p_(T)) ϕ(c), while ϕ^(‴) ≤ 0 reverses the inequality to a universal lower bound. Both bounds are attained simultaneously for all such ϕ on the entire symmetric trapezoid 𝒯_(1/2) (L=R=(1)/(2)) via the symmetric four-point law γ_(d, v), and on every asymmetric point satisfying 0 < c ≤ S:= min (L, R) and p_same:=1-p_T-(d)/(2c)≥ 0 via the three-point law β_(T, d, v). Immediate corollaries deliver fractional L^(p) bounds (p > 2), the exact cubic absolute-moment identity, two-sided moment-generating-function bounds 𝔼[cosh (λY)], exponential Chernoff tail bounds, and rational resolvent enclosures. All sample identities, residuals, sign reversals, and exact witnesses are certified by a pure exact-rational verifier using only fractions and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| universal-hermite-upper-bounds-non-integer-reproduction-1.0.1.zip |  | `8c66014ee89bd9ce265d18deb9eb39d94a6440d353ce7ca75c05c78c8529d230` | [Zenodo](https://zenodo.org/records/25547590/files/universal-hermite-upper-bounds-non-integer-reproduction-1.0.1.zip?download=1) |
| Jung_2026_universal-hermite-upper-bounds-non-integer.pdf |  | `1fcf43c54628264fc256e364c1180b783b2815206fe539361ff5269152b95484` | [Zenodo](https://zenodo.org/records/25547590/files/Jung_2026_universal-hermite-upper-bounds-non-integer.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_general_hermite.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_general_hermite.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547590](https://doi.org/10.5281/zenodo.25547590) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25521983](https://doi.org/10.5281/zenodo.25521983) |

## Cite

```bibtex
@misc{jung25521982,
  author = {Jung, Henry Chan},
  title = {Universal Hermite Upper Bounds for Non-Integer and Exponential Absolute Moments Under Prescribed Mean, Mean Absolute Deviation, and Variance},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547590}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
