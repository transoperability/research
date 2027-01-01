# Single-line swing transients and a five-node nodal Braess cascade

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-09 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.24982937](https://doi.org/10.5281/zenodo.24982937) · [All versions: 10.5281/zenodo.24729960](https://doi.org/10.5281/zenodo.24729960) · [Zenodo record](https://zenodo.org/records/24982937) · [한국어](README_KO.md)

**Keywords:** swing equation, cascading failures, nodal Braess paradox, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the single-line power step of 0.93 in Brandner et al., at inertia 10 and damping 0.1, the nonlinear trajectory gives a sampled peak load of 2.000000. Their linear formula gives 1.575889, a deficit of 21.2%. The undamped potential gives a saddle-escape threshold of 0.724611354, and the linear step response gives the peak frequency at and beyond critical damping and an inertia cutoff for line overload. Brandner et al. illustrated the nodal Braess effect within a 100-node network. On the five-node test network, fixed-step fourth-order Runge–Kutta runs with relays checked at step boundaries give 2, 8, and 3 secondary trips over 40 seconds at frequency tolerances of 0.02, 0.04, and 0.50 Hz. The counts agree at steps of 0.002 and 0.001 seconds. The dependence of expected cascade size on frequency tolerance in grids with voltage and reactive-power dynamics remains open.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_gaia-swing-braess.pdf](Jung_2026_gaia-swing-braess.pdf) | 114,117 | `md5:729a5d62e07a03d9ae773d44e057afce` | [Zenodo](https://zenodo.org/records/24982937/files/Jung_2026_gaia-swing-braess.pdf?download=1) |
| gaia-swing-braess-1.0.2.zip | 127,185 | `md5:7926f8ceda823fd9ea4f921eff36917d` | [Zenodo](https://zenodo.org/records/24982937/files/gaia-swing-braess-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-09 | [10.5281/zenodo.24982937](https://doi.org/10.5281/zenodo.24982937) |
| 1.0.1 | 2026-12-07 | [10.5281/zenodo.24935974](https://doi.org/10.5281/zenodo.24935974) |
| 1.0.0 | 2026-12-02 | [10.5281/zenodo.24729961](https://doi.org/10.5281/zenodo.24729961) |

## Cite

```bibtex
@misc{jung24729960,
  author = {Jung, Henry Chan},
  title = {Single-line swing transients and a five-node nodal Braess cascade},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24982937}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
