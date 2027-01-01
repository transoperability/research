# A cubic bound for order-five Rényi differential privacy

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25009690](https://doi.org/10.5281/zenodo.25009690) · [All versions: 10.5281/zenodo.24871851](https://doi.org/10.5281/zenodo.24871851) · [Zenodo record](https://zenodo.org/records/25009690) · [한국어](README_KO.md)

**Keywords:** Renyi differential privacy, moment bounds, Poisson subsampling, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Mironov's formulation of Rényi differential privacy, the moments E_j=E_P[X^j] of a likelihood ratio X∈[a,b] satisfy E_5≤ c_3E_3+c_2E_2+c_1+c_0, with explicit coefficients for each interior contact u. Factoring the residual of the cubic majorant gives equality exactly for laws concentrated on {a,u,b} and recovers the one-sided cubic at a=0. Exact rational arithmetic checks an attaining three-point law and two five-point examples. On the pure ln 4-private example, the cap b^2E_3 is more than 7.81 times the two-sided bound when the actual second and third moments are used. With the same third moment and Jensen's lower bound E_2≥1, the factor is about 5.482283. The two-sided bound also improves on the one-sided cubic in both that example and its Poisson mixture at rate 1/10. Wang, Balle and Kasiviswanathan gave Rényi privacy bounds for subsampling. Applying the cubic to an unbounded Gaussian likelihood ratio requires separate tail control.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_renyi-order-five-cubic-majorant.pdf](Jung_2026_renyi-order-five-cubic-majorant.pdf) | 104,400 | `md5:677aaefad6675af84a5ba2b4048799b0` | [Zenodo](https://zenodo.org/records/25009690/files/Jung_2026_renyi-order-five-cubic-majorant.pdf?download=1) |
| renyi-order-five-cubic-majorant-1.0.1.zip | 111,644 | `md5:b7347a6f5bb6d65f548bcde178bc6ee6` | [Zenodo](https://zenodo.org/records/25009690/files/renyi-order-five-cubic-majorant-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.25009690](https://doi.org/10.5281/zenodo.25009690) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24871852](https://doi.org/10.5281/zenodo.24871852) |

## Cite

```bibtex
@misc{jung24871851,
  author = {Jung, Henry Chan},
  title = {A cubic bound for order-five Rényi differential privacy},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25009690}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
