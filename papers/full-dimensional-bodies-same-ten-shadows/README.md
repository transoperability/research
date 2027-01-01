# Full-dimensional bodies with the same ten shadows as a hyperplane section

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-14 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25183865](https://doi.org/10.5281/zenodo.25183865) · [All versions: 10.5281/zenodo.25068317](https://doi.org/10.5281/zenodo.25068317) · [Zenodo record](https://zenodo.org/records/25183865)

**Keywords:** coordinate projection volumes, volume polynomials, B-spline, Minkowski mixed volume, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A five-dimensional polytope can have the same ten three-dimensional coordinate projections as its own hyperplane section, even as sets. For cyclic edge and diagonal volumes, the edge-to-diagonal ratio is at most two for bodies in a hyperplane. A family of full-dimensional examples attains this bound. We derive the one-sided slopes under a change of slab width and show why mixing two equality bodies can lower the ratio. This version adds rational finite-difference checks at three offsets to illustrate the analytic slope formula.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_full-dimensional-bodies-same-ten-shadows.pdf](Jung_2026_full-dimensional-bodies-same-ten-shadows.pdf) | 93,919 | `71604737b7d3e3693c38f7b4f88f0b549a23f49c2d6916d8da4690b635c59a49` | [Zenodo](https://zenodo.org/records/25183865/files/Jung_2026_full-dimensional-bodies-same-ten-shadows.pdf?download=1) |
| full-dimensional-bodies-same-ten-shadows-reproduction-1.0.2.zip | 112,326 | `27af87a4dd06863102a09f58b879f20a125045e649693b4cb1f58c62cb5c98a8` | [Zenodo](https://zenodo.org/records/25183865/files/full-dimensional-bodies-same-ten-shadows-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `mixed_volume.py` (-ISB, -ISBO): `MIXED_VOLUME_PASS boundary_checks=3/3`
- `polytope.py` (-ISB, -ISBO): `POLYTOPE_PASS perturbation_checks=3/3`
- `verify.py` (-ISB, -ISBO): `CYCLIC_PROJECTIONS_PASS`
- `parallelotope.py` (-ISB, -ISBO): `PARALLELOTOPE_PASS sub_phi_checks=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-14 | [10.5281/zenodo.25183865](https://doi.org/10.5281/zenodo.25183865) |

## Cite

```bibtex
@misc{jung25068317,
  author = {Jung, Henry Chan},
  title = {Full-dimensional bodies with the same ten shadows as a hyperplane section},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25183865}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
