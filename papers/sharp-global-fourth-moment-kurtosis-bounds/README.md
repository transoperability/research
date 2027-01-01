# Sharp Global Fourth-Moment and Kurtosis Bounds, Exact Slack Polynomials, and Skewness-Dependent Attainment on Bounded Zero-Mean Three-Moment Domains

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25466677](https://doi.org/10.5281/zenodo.25466677) · [All versions: 10.5281/zenodo.25466676](https://doi.org/10.5281/zenodo.25466676) · [Zenodo record](https://zenodo.org/records/25466677)

**Keywords:** moment problem, mean absolute deviation, variance, kurtosis, skewness, Chebyshev-Markov duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For zero-mean random variables X supported on [−M, M] (M > 0) with fixed mean absolute deviation d = 𝔼[|X|] and variance v = 𝔼[X²] over the open feasible domain Ω_(M) = {(d, v): 0 < d < M, d² < v < Md}, we establish exact, gap-free global bounds on the fourth moment 𝔼[X⁴] and kurtosis Kurt(X) = 𝔼[X⁴]/v² via explicit piecewise-quartic Chebyshev–Markov dual slacks. The global minimum κ_(min)(M, d, v) = v³/d² (Kurt_(min) = v/d²) is strictly independent of the support bound M and is attained uniquely by the symmetric three-point law on {−v/d, 0, v/d} (hence forcing skewness γ = 𝔼[X³] = 0). By contrast, the global maximum κ_(max)(M, d, v) = v² + (M + c)²(v − d²) (Kurt_(max) = 1 + (M + c)²(v − d²)/v², where c = (Md − v)/(M − d) ∈ (0, M)) is attained simultaneously by a compact one-parameter family supported on {−M, −c, c, M} spanning the exact skewness interval [−γ_(crit)(M, d, v), γ_(crit)(M, d, v)]. Moreover, the exact kurtosis gap factors identically as ΔKurt = Mc(v − d²)((M + c)d + v)/(d²v²) > 0. All identities, dual slacks, skewness-endpoint laws, and non-unit scaling witnesses—including the triple junction (d,v)=((2)/(3)M,(1)/(2)M^2) where Kurt∈[(9)/(8),(3)/(2)]—are verified in pure exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-global-fourth-moment-kurtosis-bounds.pdf |  | `dc92b3213ca4202fa2b78c23b7a2014067b33fe8fa6d9f0cb4443d257cea3161` | [Zenodo](https://zenodo.org/records/25466677/files/Jung_2026_sharp-global-fourth-moment-kurtosis-bounds.pdf?download=1) |
| sharp-global-fourth-moment-kurtosis-bounds-reproduction-1.0.0.zip |  | `841b1c9828a3ec22aaefb978b3b9c51a184c688e35cd387d42448205700c5462` | [Zenodo](https://zenodo.org/records/25466677/files/sharp-global-fourth-moment-kurtosis-bounds-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_kurt_bounds.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kurt_bounds.py` (-ISB, -ISBO): `SUMMARY=5/5`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466677](https://doi.org/10.5281/zenodo.25466677) |

## Cite

```bibtex
@misc{jung25466676,
  author = {Jung, Henry Chan},
  title = {Sharp Global Fourth-Moment and Kurtosis Bounds, Exact Slack Polynomials, and Skewness-Dependent Attainment on Bounded Zero-Mean Three-Moment Domains},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466677}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
