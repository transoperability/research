# Cyclic rotation limits a length-21 binary code at distance ten to 32 words

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-14 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25173487](https://doi.org/10.5281/zenodo.25173487) · [All versions: 10.5281/zenodo.25070729](https://doi.org/10.5281/zenodo.25070729) · [Zenodo record](https://zenodo.org/records/25173487)

**Keywords:** cyclic-invariant binary code, Hamming distance, orbit enumeration, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How much does cyclic symmetry cost a binary code? At length 21 and minimum Hamming distance ten, the largest rotation-invariant code has 32 words. We give four representatives attaining the bound. Of the 99,880 rotation orbits, only 2,816 meet the internal distance requirement. Exact enumeration excludes two distinct compatible orbits of the same nonconstant size, and a weight argument handles the two constant words. The archive includes Python and C11 enumerations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| cyclic-invariant-binary-21-10-reproduction-1.0.1.zip | 46,875 | `829274def3da16f5e5b3eeee61d64b4cf9fecbc3a073157975e5e59890a4ebcd` | [Zenodo](https://zenodo.org/records/25173487/files/cyclic-invariant-binary-21-10-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_cyclic-invariant-binary-21-10.pdf](Jung_2026_cyclic-invariant-binary-21-10.pdf) | 39,992 | `2d5329ec6988fe4d076dce859494cfed000470c630f863ef3d5f9da024e3bc16` | [Zenodo](https://zenodo.org/records/25173487/files/Jung_2026_cyclic-invariant-binary-21-10.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `inputs`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `census.c`: `orbits[21]=2808`
- `verify.py` (-ISB, -ISBO): `CYCLIC_21_10_PASS max_size=32 total_orbits=99880 admissible=2816 compatible_pairs=5315 witness=32 min_distance=10`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-14 | [10.5281/zenodo.25173487](https://doi.org/10.5281/zenodo.25173487) |

## Cite

```bibtex
@misc{jung25070729,
  author = {Jung, Henry Chan},
  title = {Cyclic rotation limits a length-21 binary code at distance ten to 32 words},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25173487}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
