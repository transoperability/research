# Coordinate Boxes and Fraction-Free Ellipsoidal Certificates for Exact Short Vectors

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-14 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25176928](https://doi.org/10.5281/zenodo.25176928) · [All versions: 10.5281/zenodo.24881204](https://doi.org/10.5281/zenodo.24881204) · [Zenodo record](https://zenodo.org/records/25176928) · [한국어](README_KO.md)

**Keywords:** Euclidean lattices, Gram matrices, bounded enumeration, shortest vectors, Bareiss elimination, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A change of lattice basis can enlarge a coordinate search box while leaving the shortest vectors unchanged. This paper gives sharp continuous coordinate bounds and derives a fraction-free residual recurrence for enumerating integer vectors inside a Gram ellipsoid. For the E8 Cartan basis at squared radius two, the enclosing box has 30,405,374 nonzero points and the ellipsoid contains 240. These are counts of full vectors, not a timing comparison. The archive includes a pure-integer Python verifier and boundary examples.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| lattice-short-vector-coordinate-boxes-reproduction-1.0.3.zip | 127,660 | `af17cb18d84b3b1624964a8e85c89e74d3e821f46d943ca6b3047ce0266e1bce` | [Zenodo](https://zenodo.org/records/25176928/files/lattice-short-vector-coordinate-boxes-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_lattice-short-vector-coordinate-boxes.pdf](Jung_2026_lattice-short-vector-coordinate-boxes.pdf) | 116,327 | `b4682aa2ba2ce1e28a3d4e2efdb52220812ba103fcacda8e2dd8fcf8c0872a51` | [Zenodo](https://zenodo.org/records/25176928/files/Jung_2026_lattice-short-vector-coordinate-boxes.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `check_lattice_box.py` (-ISB, -ISBO): `LATTICE_BOX_PASS checks=13 fails=0 bases2d=496 example=5/4 k0=1x1/8_vs_4 d4_skew=944_vs_24 e8_box=30405374_vs_ell=240_ki`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-14 | [10.5281/zenodo.25176928](https://doi.org/10.5281/zenodo.25176928) |

## Cite

```bibtex
@misc{jung24881204,
  author = {Jung, Henry Chan},
  title = {Coordinate Boxes and Fraction-Free Ellipsoidal Certificates for Exact Short Vectors},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25176928}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
