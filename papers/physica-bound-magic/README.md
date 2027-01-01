# PPT Pauli channels generate the two-qubit stabilizer polytope

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.8 · 2026-12-31 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25820780](https://doi.org/10.5281/zenodo.25820780) · [All versions: 10.5281/zenodo.24706046](https://doi.org/10.5281/zenodo.24706046) · [Zenodo record](https://zenodo.org/records/25820780) · [한국어](README_KO.md)

**Keywords:** magic state distillation, stabilizer polytope, Pauli channels, Clifford group, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

The two-qubit bound-magic region of Kitzinger, Eisert and Kunjwal equals the two-qubit stabilizer polytope, and the convex hull of the outputs of entanglement-breaking Pauli channels equals the same polytope, as asserted by their Conjecture 4 for two qubits. We enumerate the channel vertices and stabilizer facet normals by following rational tangent-cone edges modulo Clifford symmetry. A standalone Python program reconstructs the four channel orbits and all 22,320 facet normals and checks the principal minors of 89,280 Hermitian matrices over the Gaussian integers. Kitzinger, Eisert and Kunjwal established the one-qubit equality analytically; for two qubits they report an explicit numerical verification and give a computer-assisted proof by vertex enumeration and facet comparison, and they note that an exact conceptual proof remains to be given. Lluis Eriksson’s preprint of 26 November 2026 reports an exact proof of the two-qubit PPT equality, and the computation here is a separate exact check. Conjecture 4 holds for two qubits (exact proofs here and, earlier, by L. Eriksson, AIRR, 26 November 2026, doi:10.5281/zenodo.24641988) and is false for seven or more qubits (J. Nistal, 3 December 2026). Whether it holds for three to six qubits remains open in the located literature, as does whether a state outside the stabilizer polytope for one or two qubits can resist distillation under arbitrary multi-copy stabilizer protocols.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_physica-bound-magic.pdf |  | `f991d6d6aa8b71b60b8eae6c0bea63bb8bccf7b13491474c4d44dd50bb96490c` | [Zenodo](https://zenodo.org/records/25820780/files/Jung_2026_physica-bound-magic.pdf?download=1) |
| physica-bound-magic-reproduction-1.0.8.zip |  | `86a064cad6ab98575b1fe6fe0b8b114a60874b2c5bda404114c90ee8ca81efd0` | [Zenodo](https://zenodo.org/records/25820780/files/physica-bound-magic-reproduction-1.0.8.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_bound_magic_v1.py` (-ISB, -ISBO): `ALL STANDALONE VERIFICATIONS PASSED (ZERO external deps, -I -B -O safe)!`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.8 | 2026-12-31 | [10.5281/zenodo.25820780](https://doi.org/10.5281/zenodo.25820780) |
| 1.0.7 | 2026-12-31 | [10.5281/zenodo.25816660](https://doi.org/10.5281/zenodo.25816660) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25794426](https://doi.org/10.5281/zenodo.25794426) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25770053](https://doi.org/10.5281/zenodo.25770053) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25722052](https://doi.org/10.5281/zenodo.25722052) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25666262](https://doi.org/10.5281/zenodo.25666262) |

## Cite

```bibtex
@misc{jung24706046,
  author = {Jung, Henry Chan},
  title = {PPT Pauli channels generate the two-qubit stabilizer polytope},
  year = {2026},
  version = {1.0.8},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25820780}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
