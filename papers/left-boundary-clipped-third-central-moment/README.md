# Left-Boundary Clipped Third Central Moment and Skewness Envelopes Under Fixed Mean–MAD–Variance on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25401043](https://doi.org/10.5281/zenodo.25401043) · [All versions: 10.5281/zenodo.25401042](https://doi.org/10.5281/zenodo.25401042) · [Zenodo record](https://zenodo.org/records/25401043)

**Keywords:** moment problem, skewness envelope, mean absolute deviation, linear programming duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We close the left-boundary clipped regime of the sharp upper envelope M⁺(μ, d, v) = sup_(Y ∈ 𝒫_(MMV)(μ, d, v))𝔼[(Y − μ)³] for random variables Y on [0, 1] with fixed mean μ ∈ (0, 1), mean absolute deviation (MAD) d = 𝔼[|Y − μ|], and variance v = 𝔼[(Y − μ)²]. Writing L = μ and R = 1 − μ, we construct an explicit piecewise-quadratic dual certificate Q(z) = a + bz + c|z|+ez² dominating z³ on [−L, R] with active left-boundary contact at z = −L, an interior right contact x₊ ∈ [x_(crit), R), and right-boundary contact at z = R. The regime is nonempty if and only if μ < 1/3, with critical threshold x_(crit) = L + 2L²/R. Unlike the interior-contact branch, the contact point admits a purely rational linear recovery x₊ = (d/2 − v)/(R − d/(2L)) with zero square roots. We prove sharpness via uniqueness of the three-point maximizer on {0, μ + x₊, 1}, establish exact continuous matching with the interior-contact branch at x₊ = x_(crit), and verify four exact witness configurations and three negative controls using pure rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_left-boundary-clipped-third-central-moment.pdf |  | `e3f8692b923c4f9c6ef4470861f5ba95685850e309e4a7c795aa26d8d7f717cb` | [Zenodo](https://zenodo.org/records/25401043/files/Jung_2026_left-boundary-clipped-third-central-moment.pdf?download=1) |
| left-boundary-clipped-third-central-moment-reproduction-1.0.0.zip |  | `4ac594bb0a2f192ad8bc37cce251368e4e3617f6e4520af3661031b1252e9818` | [Zenodo](https://zenodo.org/records/25401043/files/left-boundary-clipped-third-central-moment-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `out_norm.txt`, `paper.tex`, `verify_mmv_third_moment_left_clipped.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_third_moment_left_clipped.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25401043](https://doi.org/10.5281/zenodo.25401043) |

## Cite

```bibtex
@misc{jung25401042,
  author = {Jung, Henry Chan},
  title = {Left-Boundary Clipped Third Central Moment and Skewness Envelopes Under Fixed Mean–MAD–Variance on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25401043}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
