# Zero-Clearance Rigidity and Exact Algebraic Centre-Coincidence of Colliding Quarter Turns in the Magic Photo Cube

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25311901](https://doi.org/10.5281/zenodo.25311901) · [All versions: 10.5281/zenodo.25311900](https://doi.org/10.5281/zenodo.25311900) · [Zenodo record](https://zenodo.org/records/25311901)

**Keywords:** Magic Photo Cube, piano hinge, clearance gap, centre coincidence, Bernstein polynomials, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior continuous kinematics of the eight-cube Magic Photo Cube assume rigid unit cubes (half-width h = 1, clearance gap g = 0) and find that, across the 24 reachable poses, 672 of 704 endpoint-valid parallel-cut quarter turns pass while 32 simultaneous counter-rotations collide. A natural physical question is whether shrinking the cubes symmetrically about their centres to half-width h = 1 − g ∈ (0, 1) while keeping the piano-hinge skeleton intact rescues any colliding turn. We prove that the answer is no: zero of the 32 colliding parallel-cut turns and zero of the 124 colliding non-parallel two-line quarter turns are rescued for any h ∈ (0, 1]. Every single colliding turn exhibits exact interior centre coincidence Δc_(i, j)(t_(*)) = 0 at an angle t_(*) = tan (θ_(*)/2) ∈ (0, 1) solving one of exactly three irreducible quadratics: 1 − 6t − t² = 0 (tan θ_(*) = 1/3), 1 − 2t − t² = 0 (θ_(*) = 45^(∘)), or 3 − 2t − 3t² = 0 (tan θ_(*) = 3). Consequently, the collision-free graph G_(all)(h) = G_(all)(1) (24 poses, 128 directed edges) is strictly invariant across the entire open shrinkage range h ∈ (0, 1].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-clearance-rigidity-exact-algebraic-centre-reproduction-1.0.0.zip | 94,047 | `a332fcb33b1abb4ef5b7322c1485d763f56ebc16aabdae033ad4ccd20fb5285e` | [Zenodo](https://zenodo.org/records/25311901/files/zero-clearance-rigidity-exact-algebraic-centre-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_zero-clearance-rigidity-exact-algebraic-centre.pdf](Jung_2026_zero-clearance-rigidity-exact-algebraic-centre.pdf) | 84,725 | `0973c9baa1b145f285038b87db1cb593609ed03da2f4f114aef73dc1d8f08d13` | [Zenodo](https://zenodo.org/records/25311901/files/Jung_2026_zero-clearance-rigidity-exact-algebraic-centre.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SHRINKAGE_RIGIDITY_PASS poses=24 par_pass=672 par_fail=32 nonpar_pass=1356 nonpar_fail=124 par_pairs=4/72/4 nonpar_pairs`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25311901](https://doi.org/10.5281/zenodo.25311901) |

## Cite

```bibtex
@misc{jung25311900,
  author = {Jung, Henry Chan},
  title = {Zero-Clearance Rigidity and Exact Algebraic Centre-Coincidence of Colliding Quarter Turns in the Magic Photo Cube},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25311901}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
