# Non-Unimodal Bounded-Support Mean–MAD–Variance Risk Envelopes and the Unimodality Gap

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25397608](https://doi.org/10.5281/zenodo.25397608) · [All versions: 10.5281/zenodo.25397607](https://doi.org/10.5281/zenodo.25397607) · [Zenodo record](https://zenodo.org/records/25397608)

**Keywords:** Mean-MAD-variance envelopes, Expectiles, Bounded support, Unimodality gap, risk envelopes, mean-MAD-variance, bounded support, stop-loss, expectile, B2AGI, Transoperability, Theory of Transoperability, ToT, Mean--MAD--variance

## Abstract

We determine the exact joint feasibility interval and sharp bounded-support stop-loss, expectile, and CVaR envelopes over all probability laws Y ∈ 𝒫([0, 1]; μ, d, σ²) supported on [0, 1] with prescribed mean μ ∈ (0, 1), mean absolute deviation (MAD) d = 𝔼[|Y − μ|], and variance σ² = Var(Y), without unimodality or symmetry assumptions. Using a one-line pointwise inequality on [0, 1], we prove the universal sharp lower MAD bound d_(min)^(gen)(μ, σ²) = 2σ² attained by {0, μ, 1}, complementing the upper bound d_(max)^(gen)(μ, σ²) = σ (when [μ − σ, μ + σ] ⊆ [0, 1]) or its boundary truncation. We then establish a closed-form two-regime stop-loss and expectile inversion separated by d_2pt^gen(1)=(2σ^2(1-μ))/((1-μ)^2+σ^2): below d_(2pt)^(gen)(1), the upper stop-loss envelope is linear and exact for all x ∈ [μ, 1]; above d_(2pt)^(gen)(1), variance coupling yields a closed-form quadratic two-point upper support b_+(d)=μ+(σ^2+σ√(σ^2-d^2))/d. Comparing against the asymmetric-mode unimodal MMV envelope yields an exact rational unimodality gap Δ_(E)^(uni, MMV) = 1/12.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_non-unimodal-bounded-support-mean-mad.pdf |  | `b4cb9f64ec73245084a366cbea949df77649fa98735a56af61d3cb3f0e4ae107` | [Zenodo](https://zenodo.org/records/25397608/files/Jung_2026_non-unimodal-bounded-support-mean-mad.pdf?download=1) |
| non-unimodal-bounded-support-mean-mad-reproduction-1.0.2.zip |  | `8caa4786add899dba61dc1890e50f79cc1eb22fbcf4f9e4daea4ef8645d00e2f` | [Zenodo](https://zenodo.org/records/25397608/files/non-unimodal-bounded-support-mean-mad-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_release.py` (-ISB, -ISBO): `ALL_PASS d_min_1=2/25 d_2pt_gen_1=4/29 e_gen_3=5/6 e_uni_3=3/4 gap_3=1/12 e_gen_4=139/200`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-19 | [10.5281/zenodo.25397608](https://doi.org/10.5281/zenodo.25397608) |

## Cite

```bibtex
@misc{jung25397607,
  author = {Jung, Henry Chan},
  title = {Non-Unimodal Bounded-Support Mean–MAD–Variance Risk Envelopes and the Unimodality Gap},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25397608}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
