# Stop-loss profile recovery from mean observations: a sharp grid bound and strike placement

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-08 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.24942165](https://doi.org/10.5281/zenodo.24942165) · [All versions: 10.5281/zenodo.24885446](https://doi.org/10.5281/zenodo.24885446) · [Zenodo record](https://zenodo.org/records/24942165) · [한국어](README_KO.md)

**Keywords:** optimal recovery, moment matching, stop-loss premiums, minimax duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the optimal recovery setting surveyed by Micchelli and Rivlin, the largest second-moment gap between laws with the same mean on {0,1/4,1/2,3/4,1} is 1/4. On {-1,0,1}, the minimax error for recovering the second moment from a mean observed with additive error of magnitude at most 1/4 is 1/2. Uniform approximation bounds both errors from above, and pairs of laws with a common observation give the matching lower bounds. The note then treats the recovery of a stop-loss profile from a known mean and from profile values at a finite grid of strikes. Three statements are proved. First, for any grid whose largest cell has width g, the worst-case profile error over all means and all strikes is at most g/8, and the bound is attained when the mean and the strike coincide at the midpoint of a cell; for the uniform grid of k interior strikes on an interval of length L this is L/(8(k+1)). Second, the error at a single strike has the closed form ½ e(c)min {m/c, (1-m)/(1-c)}, where e(c) is the triangular height of the cell. Third, when the mean is itself a strike, equalising the cell ratios gives the grid c_i=1-(1-m)^(i/(k_L+1)) on [0,m] and its mirror image on [m,1], and no grid containing the mean does better. That last optimality is confined to grids that contain the mean. At mean 1/9 with a single interior strike, the mean-node grid attains 1/36, the uniform grid attains 7/162, and the single strike 1/5 attains approximately 0.02477, below both. The global optimum over arbitrary placements is left open. A companion script checks the witness pairs, the cell bound, three exact closed-form values and the numerical comparison in rational arithmetic. Kaas and Goovaerts study extremal stop-loss premiums at a prescribed retention. The placement question here concerns which retentions to observe for recovery across the support interval.
Version note. Packaging cleanup: internal working labels and file paths were removed from the replay archive and file names. The mathematical content, certificates and verification results are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_stop-loss-strike-placement.pdf](Jung_2026_stop-loss-strike-placement.pdf) | 99,590 | `md5:857d0a86505d65905ecfc820f10820a0` | [Zenodo](https://zenodo.org/records/24942165/files/Jung_2026_stop-loss-strike-placement.pdf?download=1) |
| stop-loss-strike-placement-1.0.0.zip | 115,485 | `md5:b1918ed3e64ad4c91a423e0f58a35467` | [Zenodo](https://zenodo.org/records/24942165/files/stop-loss-strike-placement-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-08 | [10.5281/zenodo.24942165](https://doi.org/10.5281/zenodo.24942165) |
| 1.0.0 | 2026-12-06 | [10.5281/zenodo.24885447](https://doi.org/10.5281/zenodo.24885447) |

## Cite

```bibtex
@misc{jung24885446,
  author = {Jung, Henry Chan},
  title = {Stop-loss profile recovery from mean observations: a sharp grid bound and strike placement},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24942165}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
