# PPT Pauli channels generate the two-qubit stabilizer polytope

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-15 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25222390](https://doi.org/10.5281/zenodo.25222390) · [All versions: 10.5281/zenodo.24706046](https://doi.org/10.5281/zenodo.24706046) · [Zenodo record](https://zenodo.org/records/25222390) · [한국어](README_KO.md)

**Keywords:** magic state distillation, stabilizer polytope, Pauli channels, Clifford group, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For two qubits, the convex hull of outputs of Pauli channels with positive partial transpose equals the stabilizer polytope. Restricting to entanglement-breaking Pauli channels gives the same set. This independent exact verification enumerates 252 channel vertices and 22,320 stabilizer facets. Four channel orbits reduce the forward inclusion to 89,280 positivity checks over the Gaussian integers. Dephasing in a stabilizer basis proves the reverse inclusion. A worked example decomposes a boundary output of a rank-six channel into three stabilizer states. The archive includes a standalone Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| physica-bound-magic-reproduction-1.0.2.zip | 146,133 | `eced459bcc92449578a0fed23a5f467a9359f4d2533a564172f67cb081225bab` | [Zenodo](https://zenodo.org/records/25222390/files/physica-bound-magic-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_physica-bound-magic.pdf](Jung_2026_physica-bound-magic.pdf) | 124,876 | `fcb27df4fd759f2d70bf2b424c7cba880ff976d834c00c6a4ca1d46ce548540f` | [Zenodo](https://zenodo.org/records/25222390/files/Jung_2026_physica-bound-magic.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bound_magic_v1.py` (-ISB, -ISBO): `ALL STANDALONE VERIFICATIONS PASSED (ZERO external deps, -I -B -O safe)!`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-15 | [10.5281/zenodo.25222390](https://doi.org/10.5281/zenodo.25222390) |

## Cite

```bibtex
@misc{jung24706046,
  author = {Jung, Henry Chan},
  title = {PPT Pauli channels generate the two-qubit stabilizer polytope},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25222390}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
