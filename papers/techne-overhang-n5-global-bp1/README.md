# The exact maximum overhang of five blocks on a single base

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-09 · Preprint · 13 pages

[Version DOI: 10.5281/zenodo.24981304](https://doi.org/10.5281/zenodo.24981304) · [All versions: 10.5281/zenodo.24781022](https://doi.org/10.5281/zenodo.24781022) · [Zenodo record](https://zenodo.org/records/24981304) · [한국어](README_KO.md)

**Keywords:** maximum overhang, block stacking, loaded spines, equilibrium, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The five-block case of Zha, Zhuang, and Chang's single-root overhang problem has maximum (12-√30)/5, the value in their Theorem 30. We give an algebraic proof by reducing seven layer profiles to spinal stacks, bounding the remaining non-spinal case by 13/10, and treating the spinal load faces with exact inequalities. The Lean 4 kernel checks the integer algebra for the five-block bounds and for a deletion argument showing that, at total load N≥128, every maximizing loaded spine has height at most N/4. Rational interval arithmetic, with floating-point bisection used only to propose brackets, excludes, under the prescribed contacts, a tower on the top shield of the specified height-seven spine at 22 blocks and of the stationary score winners among the tested heights at 23 through 130 blocks. For every N≥2,031, a Paterson–Zwick parabolic stack with centred blocks beneath its base exceeds the spinal optimum. The proof combines a four-load score bound with an exact rational interval check. Extending the tower exclusion to the infinite range requires uniform recurrence bounds.
Version note. The opening was rewritten to explain the problem, the earlier work it builds on and our question in plain words, and the acknowledgements and references were completed. The mathematics, certificates and replay files are unchanged.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_techne-overhang-n5-global-bp1.pdf](Jung_2026_techne-overhang-n5-global-bp1.pdf) | 135,588 | `md5:08ae08cd3bcdc946c7948ad19e980b1a` | [Zenodo](https://zenodo.org/records/24981304/files/Jung_2026_techne-overhang-n5-global-bp1.pdf?download=1) |
| techne-overhang-n5-global-bp1-1.0.1.zip | 178,683 | `md5:716014731a2f344b2a8a21bde42e202c` | [Zenodo](https://zenodo.org/records/24981304/files/techne-overhang-n5-global-bp1-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-09 | [10.5281/zenodo.24981304](https://doi.org/10.5281/zenodo.24981304) |
| 1.0.0 | 2026-12-03 | [10.5281/zenodo.24781023](https://doi.org/10.5281/zenodo.24781023) |

## Cite

```bibtex
@misc{jung24781022,
  author = {Jung, Henry Chan},
  title = {The exact maximum overhang of five blocks on a single base},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24981304}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
