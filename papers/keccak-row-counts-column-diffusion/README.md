# Five-bit row counts and low-weight column diffusion in Keccak

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-07 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.24902496](https://doi.org/10.5281/zenodo.24902496) · [All versions: 10.5281/zenodo.24902495](https://doi.org/10.5281/zenodo.24902495) · [Zenodo record](https://zenodo.org/records/24902496) · [한국어](README_KO.md)

**Keywords:** Keccak, SHA-3, Boolean permutations, boomerang uniformity, column parity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the five-bit Keccak row map χ_5 of Bertoni, Daemen, Peeters and Van Assche, every nonzero component has algebraic degree 2, the inverse has degree 3, and the differential uniformity, linearity and boomerang uniformity are 8, 16 and 16, respectively. The boomerang count is at least the differential count on all 961 pairs of nonzero differences. The mixing step θ sends every weight-one state to weight 11 and fixes every state with two active bits in a single column. These claims follow from the explicit row table and the invariance of the column update under cyclic translation. An integer computation checks the row table and the two low-weight families in a single slice. Daemen's odd-width criterion gives the bijectivity of χ_5, and the Keccak reference identifies the column parity kernel as a fixed subspace of θ. Practical collision and preimage bounds at high and full round counts remain open.

## Files of this version

| File | Bytes | Checksum (Zenodo) | Download |
|---|---:|---|---|
| [Jung_2026_keccak-row-counts-column-diffusion.pdf](Jung_2026_keccak-row-counts-column-diffusion.pdf) | 85,393 | `md5:0480e9cafa8446814cbca322f43179f3` | [Zenodo](https://zenodo.org/records/24902496/files/Jung_2026_keccak-row-counts-column-diffusion.pdf?download=1) |
| keccak-row-counts-column-diffusion-1.0.0.zip | 91,992 | `md5:e1e44012b936e906949a460674e8d2a8` | [Zenodo](https://zenodo.org/records/24902496/files/keccak-row-counts-column-diffusion-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its MD5 above, unzip it and follow its README.

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-07 | [10.5281/zenodo.24902496](https://doi.org/10.5281/zenodo.24902496) |

## Cite

```bibtex
@misc{jung24902495,
  author = {Jung, Henry Chan},
  title = {Five-bit row counts and low-weight column diffusion in Keccak},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.24902496}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
