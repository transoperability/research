# Bounded-Support Mean-MAD-Variance Expected Shortfall Envelopes: Rockafellar-Uryasev Minimax Certificates and Quadratic Unimodal Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-18 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25323129](https://doi.org/10.5281/zenodo.25323129) · [All versions: 10.5281/zenodo.25323128](https://doi.org/10.5281/zenodo.25323128) · [Zenodo record](https://zenodo.org/records/25323129)

**Keywords:** expected shortfall, conditional value-at-risk, Rockafellar-Uryasev minimax, mean-MAD-variance envelopes, unimodal separation, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We derive sharp lower and upper envelopes for the lower-tail Expected Shortfall (CVaR) ES_α^-(Y)=(1)/(α)_0^α F^-1(u) du at confidence level α ∈ (0, 1] over all distributions Y ∈ [0, 1] with prescribed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼[|Y − μ|] > 0, and variance v = 𝔼[(Y − μ)²]. Via the Rockafellar–Uryasev representation and Sion's minimax theorem, minimizing ES_(α)⁻(Y) reduces to max_t∈[0,1]-(1)/(α)[(t-Y)_+], yielding the universal baseline ES_α^-(Y)(0,μ-(d)/(2α)) and variance-tightened positive floors when two-point support exceeds 0. For the upper envelope when 2v > (1 − μ)d, semivariance decomposition proves ess(Y)≤μ-(2v-(1-μ)d)/(d), giving sharp two-point attainability (e.g., (3)/(8) at ((1)/(2),(1)/(5),(1)/(16)) for α≤(4)/(5)). Finally, for μ-unimodal laws Y = μ + U(T − μ), we prove the elementary quadratic shortfall bound E[(t-Y)_+]≤(d)/(2μ^2)t^2 on [0, μ], which yields the sharp piecewise unimodal lower envelope ES_α^-(Y)≥(αμ^2)/(2d) for α≤(d)/(μ) and μ-(d)/(2α) for α≥(d)/(μ). At ((1)/(2),(1)/(5),(1)/(16)), unimodality lifts inf ES_(1/5)⁻ from 0 to (1)/(8) and inf ES_(1/4)⁻ from (1)/(10) to (5)/(32) (a (25)/(16)× separation).
Open question. Open Questions: (1) extending the quadratic unimodal CVaR floor of Theorem 3 to general log-concave or alpha-concave distributions on [0, 1]; (2) characterizing exact worst-case CVaR distributions under higher-order moment constraints (e.g. prescribed skewness or kurtosis). First challenge: log-concave / alpha-concave extension of the quadratic unimodal CVaR floor Start from: verify_mmv_cvar_es_envelopes.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_bounded-support-mean-mad-variance-expected.pdf](Jung_2026_bounded-support-mean-mad-variance-expected.pdf) | 91,480 | `md5:281ec76ea4c79f00ff8da40bcc7a4e8d` | [Zenodo](https://zenodo.org/records/25323129/files/Jung_2026_bounded-support-mean-mad-variance-expected.pdf?download=1) |
| bounded-support-mean-mad-variance-expected-reproduction-1.0.1.zip | 98,114 | `md5:22038e768ad7d379a8ed6721725c752a` | [Zenodo](https://zenodo.org/records/25323129/files/bounded-support-mean-mad-variance-expected-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper.tex`, `verify_mmv_cvar_es_envelopes.py`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25323129](https://doi.org/10.5281/zenodo.25323129) |

## Cite

```bibtex
@misc{jung25323128,
  author = {Jung, Henry Chan},
  title = {Bounded-Support Mean-MAD-Variance Expected Shortfall Envelopes: Rockafellar-Uryasev Minimax Certificates and Quadratic Unimodal Separation},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25323129}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
