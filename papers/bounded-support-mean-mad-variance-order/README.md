# Bounded-Support Mean–MAD–Variance Order-Statistic and Range Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-21 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25459242](https://doi.org/10.5281/zenodo.25459242) · [All versions: 10.5281/zenodo.25459241](https://doi.org/10.5281/zenodo.25459241) · [Zenodo record](https://zenodo.org/records/25459242)

**Keywords:** order statistics, sample range, moment envelope, bounded support, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We determine sharp envelopes for the expected sample maximum 𝔼[Y_(n: n)], expected sample minimum 𝔼[Y_(1: n)], and expected sample range 𝔼[R_(n)(Y)] = 𝔼[Y_(n: n) − Y_(1: n)] of n ≥ 2 i.i.d. draws from a distribution Y ∈ [0, 1] with prescribed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = 𝔼[(Y − μ)²]. First, using concavity of u ↦ u − u^(n) on [0, F(μ)] and the tail bound F(μ^-)≥(d)/(2μ), we prove the exact geometric-series lower bound E[Y_n:n]≥μ+(d)/(2)∑_k=0^n-2((d)/(2μ))^k (and symmetrically E[Y_1:n]≤μ-(d)/(2)∑_k=0^n-2((d)/(2(1-μ)))^k), which is attained whenever the two-point boundary law {0, b} (resp. {a, 1}) is moment-feasible. Second, for the four-draw sample range R₄(Y), Cauchy–Schwarz on [0, 1] yields E[R_4(Y)]≤ 2Δ(Y)-(1)/(2)Δ(Y)^2, which combines with the exact GMD upper bound Δ(Y)≤ 2d-(8d^3)/(9v) to give a closed-form upper envelope. Finally, at ((1)/(2),(1)/(4),(1)/(12)), μ-unimodality forces Unif[0, 1], separating 𝔼[Y_(3: 3)] from (21)/(32) to (3)/(4) ((8)/(7)×) and 𝔼[R₄] from (29)/(64) to (3)/(5) ((192)/(145)×).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| bounded-support-mean-mad-variance-order-reproduction-1.0.2.zip |  | `493f3932ccccb44893d255568acf2e18ee070da78fde8fd77456c2e34686e1a4` | [Zenodo](https://zenodo.org/records/25459242/files/bounded-support-mean-mad-variance-order-reproduction-1.0.2.zip?download=1) |
| Jung_2026_bounded-support-mean-mad-variance-order.pdf |  | `2c04aaad56cf52e9bcdec7fac471514540c36ec29ca89503210e7b256432cedb` | [Zenodo](https://zenodo.org/records/25459242/files/Jung_2026_bounded-support-mean-mad-variance-order.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_order_stat_envelopes.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-21 | [10.5281/zenodo.25459242](https://doi.org/10.5281/zenodo.25459242) |

## Cite

```bibtex
@misc{jung25459241,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean–MAD–Variance Order-Statistic and Range Envelopes},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25459242}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
