# Strict contraction of lag asymmetry under Ornstein–Uhlenbeck driving in linear systems

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25208015](https://doi.org/10.5281/zenodo.25208015) · [All versions: 10.5281/zenodo.24704870](https://doi.org/10.5281/zenodo.24704870) · [Zenodo record](https://zenodo.org/records/25208015) · [한국어](README_KO.md)

**Keywords:** Ornstein–Uhlenbeck noise, lag covariance, time-reversal asymmetry, skew contraction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Dingjie Wu, Yaozu Wang, Rong Wang, and Ying Wu ask how temporal correlations in stochastic driving interact with network relaxation (arXiv:2611.32130v1). We consider stable linear systems driven by Ornstein–Uhlenbeck noise at fixed integrated covariance and a common correlation time. As that time increases, both the unweighted and the lag-weighted integrals of the squared skew lag covariance strictly decrease, unless the skew covariance vanishes at every lag. The result also covers directed systems with nonnormal drift. The proof uses an odd extension of the skew covariance and a positive integral kernel that preserves the first moment. A 16-vertex benchmark compares modal calculations with a Lyapunov solve and numerical quadrature. The archive includes the proof, exact rational examples, and verification programs.

Version 1.0.2 extends the earlier numerical benchmark to a general contraction theorem and adds exact examples at resonance. The earlier version is available at https://doi.org/10.5281/zenodo.24975810.
Open question. Quantitative spectral comparison constants for nonnormal drifts, sharp colored-driving bounds in terms of the spectrum and singular-value condition number of V, sharp bounds on the initial flux F, and whether a finite driving correlation time improves the fit to empirical lag covariances all remain open. Start from: verification/verify_skew_contraction.py

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_psyche-colored-noneq-response.pdf](Jung_2026_psyche-colored-noneq-response.pdf) | 138,731 | `md5:8f5ed90ee5f46d068304de65009e0ec6` | [Zenodo](https://zenodo.org/records/25208015/files/Jung_2026_psyche-colored-noneq-response.pdf?download=1) |
| psyche-colored-noneq-response-reproduction-1.0.2.zip | 157,891 | `md5:3f095c6d73f0e37e2d2a469f9306881d` | [Zenodo](https://zenodo.org/records/25208015/files/psyche-colored-noneq-response-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25208015](https://doi.org/10.5281/zenodo.25208015) |
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24975810](https://doi.org/10.5281/zenodo.24975810) |
| 1.0.0 | 2026-12-01 | [10.5281/zenodo.24704871](https://doi.org/10.5281/zenodo.24704871) |

## Cite

```bibtex
@misc{jung24704870,
  author = {Jung, Henry Chan},
  title = {Strict contraction of lag asymmetry under Ornstein–Uhlenbeck driving in linear systems},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25208015}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
