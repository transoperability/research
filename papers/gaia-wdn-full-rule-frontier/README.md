# Zero forcing and minimum sensor counts in elastic water column networks

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.24981041](https://doi.org/10.5281/zenodo.24981041) · [All versions: 10.5281/zenodo.24730067](https://doi.org/10.5281/zenodo.24730067) · [Zenodo record](https://zenodo.org/records/24981041) · [한국어](README_KO.md)

**Keywords:** zero forcing, strong structural observability, elastic water column, sensor placement, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the elastic water column model used by van Gemert, Breschi, Yntema, Keesman and Lazar, the minimum number of dedicated sensors under the full pattern rule is the zero forcing number of the graph obtained by subdividing each pipe once. The same count holds when the original diagonal is specified entirely nonzero. Both models share an all-arbitrary diagonal test, and the Lean 4 kernel checks that specifying nonzero diagonal entries preserves all forces needed for this test. Subdivided stars with d≥ 2 arms require d-1 sensors by the tree path-cover identity, so the gap above the one-sensor incidence-rank bound grows without bound. Lean checks the three- and four-arm minima. An explicit placement and an exhaustive exclusion establish a minimum of five for the archived Hanoi graph. Van Gemert et al. give a six-sensor placement for their Hanoi benchmark. Checked placements bound the minima from above on five other archived networks, whose exact minima remain open here.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_gaia-wdn-full-rule-frontier.pdf](Jung_2026_gaia-wdn-full-rule-frontier.pdf) | 106,201 | `md5:ad2c3ded6df8fb383cbfc5c7cd86af15` | [Zenodo](https://zenodo.org/records/24981041/files/Jung_2026_gaia-wdn-full-rule-frontier.pdf?download=1) |
| gaia-wdn-full-rule-frontier-1.0.1.zip | 150,625 | `md5:d6347c03f74de05db21aa2233a6d6ff6` | [Zenodo](https://zenodo.org/records/24981041/files/gaia-wdn-full-rule-frontier-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24981041](https://doi.org/10.5281/zenodo.24981041) |
| 1.0.0 | 2026-12-02 | [10.5281/zenodo.24730068](https://doi.org/10.5281/zenodo.24730068) |

## Cite

```bibtex
@misc{jung24730067,
  author = {Jung, Henry Chan},
  title = {Zero forcing and minimum sensor counts in elastic water column networks},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24981041}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
