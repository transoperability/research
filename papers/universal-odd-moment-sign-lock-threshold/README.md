# Universal Odd-Moment Sign-Lock Threshold and Exact Two-Point Attainment for Bounded Centered Distributions

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25547314](https://doi.org/10.5281/zenodo.25547314) · [All versions: 10.5281/zenodo.25515353](https://doi.org/10.5281/zenodo.25515353) · [Zenodo record](https://zenodo.org/records/25547314)

**Keywords:** moment problem, odd central moments, MAD, Jensen inequality, sign lock, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Earlier work established that any centered random variable Y = X − μ on [−L, R] (L, R > 0, L + R = 1) with mean absolute deviation d = 𝔼|Y| ≥ R satisfies 𝔼[Y³] ≤ 0, leaving open both (i) the sharp sign-lock threshold d_(k)^(*)(R) for higher odd central moments μ_(2k + 1)(Y) = 𝔼[Y^(2k + 1)] (k ≥ 1) and (ii) how the negative ceiling compares with the variance-dependent bound U_(kc)(L, d, v) when k = 1. We resolve both questions in closed form. Setting x = d/(2R) ∈ (0, 1), we prove that for every integer k ≥ 1, μ_(2k + 1)(Y) ≤ J_(2k + 1)(R, d):= R^(2k + 1)x[1 − (x/(1 − x))^(2k)], with exact equality attained simultaneously across all k ≥ 1 by the two-point law (1 − x)δ_(−Rx/(1 − x)) + xδ_(R) whenever L ≥ dR/(2R − d). Consequently, the sign-lock threshold d_(k)^(*)(R) = R is independent of k and universally sharp: J_(2k + 1)(R, d) < 0 for all d > R, J_(2k + 1)(R, R) = 0, and J_(2k + 1)(R, d) > 0 is attained for every d < R (refuting the looser threshold d = (2)/(3)R). For k = 1, we show J₃(R, d) = 2R³d(R − d)/(2R − d)² equals U_(kc)(L, d, v_(*)) identically at v_(*) = R²d/(2R − d) (the lower variance boundary when d > R), and that U_(kc)(L, d, v) ≤ J₃(R, d) < 0 everywhere on d > R; exact checks, including the reflected cases d > L, pass all 287 eligible grid points. All identities and grid checks are certified using pure exact rational arithmetic (imports strictly fractions and sys; zero floating-point literals or assert statements).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_universal-odd-moment-sign-lock-threshold.pdf |  | `cb74349da37c48291f0dcd1705fbe9bcb6a0078d23f3665e1f5183fa430e2ae2` | [Zenodo](https://zenodo.org/records/25547314/files/Jung_2026_universal-odd-moment-sign-lock-threshold.pdf?download=1) |
| universal-odd-moment-sign-lock-threshold-reproduction-1.0.1.zip |  | `a409fc108ba990a17a21fe229355af9034c98b8c102ae9d09bfad858cfcf799c` | [Zenodo](https://zenodo.org/records/25547314/files/universal-odd-moment-sign-lock-threshold-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_odd_sign_lock.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_odd_sign_lock.py` (-ISB, -ISBO): `SUMMARY PASSED=11 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547314](https://doi.org/10.5281/zenodo.25547314) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25515354](https://doi.org/10.5281/zenodo.25515354) |

## Cite

```bibtex
@misc{jung25515353,
  author = {Jung, Henry Chan},
  title = {Universal Odd-Moment Sign-Lock Threshold and Exact Two-Point Attainment for Bounded Centered Distributions},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25547314}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
