# Zero-Clearance Rigidity in the Magic Photo Cube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25726625](https://doi.org/10.5281/zenodo.25726625) · [All versions: 10.5281/zenodo.25311900](https://doi.org/10.5281/zenodo.25311900) · [Zenodo record](https://zenodo.org/records/25726625)

**Keywords:** Magic Photo Cube, piano hinge, clearance gap, centre coincidence, Bernstein polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

A prior continuous-collision analysis of the eight-cube piano-hinged Magic Photo Cube (a puzzle whose hinge geometry and folding sequences are also studied by Akleman) assumes rigid cubes (unit cubes, half-width h = 1 in doubled coordinates, clearance gap g = 0) and finds that, across the 24 reachable poses, 672 of 704 endpoint-valid parallel-cut quarter turns pass while 32 simultaneous counter-rotations collide. A natural physical question is whether shrinking the cubes symmetrically about their centres to half-width h = 1 − g^(′) ∈ (0, 1) while keeping the piano-hinge skeleton intact rescues any colliding turn. We prove that the answer is no: zero of the 32 colliding parallel-cut turns and zero of the 124 colliding non-parallel two-line quarter turns are rescued for any h ∈ (0, 1]. Every colliding turn exhibits exact interior centre coincidence Δc_(i, j)(t_(*)) = 0 at an angle t_(*) = tan (θ_(*)/2) ∈ (0, 1) solving one of exactly three irreducible quadratics: 1 − 6t − t² = 0 (tan θ_(*) = 1/3), 1 − 2t − t² = 0 (θ_(*) = 45^(∘)), or 3 − 2t − 3t² = 0 (tan θ_(*) = 3). Consequently, the collision-free graph G_(all)(h) = G_(all)(1) (24 poses, 128 directed edges between distinct poses) is strictly invariant across h ∈ (0, 1], and the same impossibility extends to any rigidly attached bodies whose interiors contain the cube centres.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-clearance-rigidity-exact-algebraic-centre-reproduction-1.0.3.zip |  | `559213753639e8603aad22e939ab6c0ed3054aaecee400fa359b540e98f67d23` | [Zenodo](https://zenodo.org/records/25726625/files/zero-clearance-rigidity-exact-algebraic-centre-reproduction-1.0.3.zip?download=1) |
| Jung_2026_zero-clearance-rigidity-exact-algebraic-centre.pdf |  | `05d4a9368d49e1c990b7d78a30dd5d39606de485ef0a0e3fe005652f3f5954a1` | [Zenodo](https://zenodo.org/records/25726625/files/Jung_2026_zero-clearance-rigidity-exact-algebraic-centre.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SHRINKAGE_RIGIDITY_PASS poses=24 par_pass=672 par_fail=32 nonpar_pass=1356 nonpar_fail=124 par_pairs=4/72/4 nonpar_pairs`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25726625](https://doi.org/10.5281/zenodo.25726625) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25674191](https://doi.org/10.5281/zenodo.25674191) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25655069](https://doi.org/10.5281/zenodo.25655069) |

## Cite

```bibtex
@misc{jung25311900,
  author = {Jung, Henry Chan},
  title = {Zero-Clearance Rigidity in the Magic Photo Cube},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25726625}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
