# Equality in the spanning-tree weight bound for T-Robinson balls

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.24981835](https://doi.org/10.5281/zenodo.24981835) · [All versions: 10.5281/zenodo.24773523](https://doi.org/10.5281/zenodo.24773523) · [Zenodo record](https://zenodo.org/records/24981835) · [한국어](README_KO.md)

**Keywords:** T-Robinson spaces, hypertrees, spanning trees, Lean 4, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the ball hypergraphs of Asenjo, Cavero, Soto-Gomez and Thraves Caro, weight each spanning-tree edge by the number of balls containing both endpoints. The total weight is at most the sum of the ball sizes minus the number of balls, with equality exactly when each ball of size s contains s-1 tree edges. At equality, each ball has a unique minimum-depth vertex and every other vertex has its parent in the ball. We count edge–ball incidences and assign each internal edge to its child. For arbitrary finite lists of nonempty subsets, the Lean 4 kernel checks the edge bound, the incidence double count, the simultaneous equality criterion and the one-step parent statement; uniqueness of the minimum-depth vertex and termination of parent iteration rest on the paper proof. Asenjo et al. gave an O(Kn^2) recognizer, where n is the number of points and K is the number of minimum spanning trees for the original dissimilarities. Asenjo et al. ask for faster recognition in general; O(n^2 log n) and O(n^2) time are targets we leave for future work.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_historia-t-robinson-on3.pdf](Jung_2026_historia-t-robinson-on3.pdf) | 117,941 | `md5:76602447a7e793243a6e44c67d0ebc9d` | [Zenodo](https://zenodo.org/records/24981835/files/Jung_2026_historia-t-robinson-on3.pdf?download=1) |
| historia-t-robinson-on3-1.0.1.zip | 138,521 | `md5:34e6cd19b4054e2112b55e10d0aa1c1e` | [Zenodo](https://zenodo.org/records/24981835/files/historia-t-robinson-on3-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24981835](https://doi.org/10.5281/zenodo.24981835) |
| 1.0.0 | 2026-12-03 | [10.5281/zenodo.24773524](https://doi.org/10.5281/zenodo.24773524) |

## Cite

```bibtex
@misc{jung24773523,
  author = {Jung, Henry Chan},
  title = {Equality in the spanning-tree weight bound for T-Robinson balls},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24981835}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
