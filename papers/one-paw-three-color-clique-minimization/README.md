# The paw graph decides clique minimization for every three-color binary model

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-14 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25180254](https://doi.org/10.5281/zenodo.25180254) · [All versions: 10.5281/zenodo.25071301](https://doi.org/10.5281/zenodo.25071301) · [Zenodo record](https://zenodo.org/records/25180254)

**Keywords:** graph homomorphisms, clique minimization, antiferromagnetic models, paw graph, independence polynomial, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For symmetric binary models on three colors, testing the clique lower bound on a triangle with one pendant edge decides whether it holds on every finite simple graph. Exactly 36 of the 64 labeled models pass. The paw is the unique smallest test up to isomorphism. Exact integer enumeration establishes the exclusions and minimality. Two inequalities of Lee and Seo give sufficiency on graphs of every order. This revision separates these arguments and adds checks for the exceptional model and for isolated vertices.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_one-paw-three-color-clique-minimization.pdf](Jung_2026_one-paw-three-color-clique-minimization.pdf) | 101,413 | `191cac84cedf165310759dd7facb7fa5c9c36d211707f4e8c43b6280bafedae9` | [Zenodo](https://zenodo.org/records/25180254/files/Jung_2026_one-paw-three-color-clique-minimization.pdf?download=1) |
| one-paw-three-color-clique-minimization-reproduction-1.0.1.zip | 113,288 | `c782229c01d95320333661f5158015142869ceac811362eec5bf8aeb252df470` | [Zenodo](https://zenodo.org/records/25180254/files/one-paw-three-color-clique-minimization-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_isomorphism_and_hstar.py` (-ISB, -ISBO): `ONE_PAW_COMPANION_PASS iso_classes=1+2+4+11=18 paw_orbit=12(aut=2,iso=1) hstar_charpoly=1,-2,-1,1 hstar_4pt_det=4/4 hsta`
- `verify.py` (-ISB, -ISBO): `ONE_PAW_PASS targets=64 passes=36 rejects=28 graphs=75 comparisons=4800 universal_paws=12 other_max=22 contractions=64`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-14 | [10.5281/zenodo.25180254](https://doi.org/10.5281/zenodo.25180254) |

## Cite

```bibtex
@misc{jung25071301,
  author = {Jung, Henry Chan},
  title = {The paw graph decides clique minimization for every three-color binary model},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25180254}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
