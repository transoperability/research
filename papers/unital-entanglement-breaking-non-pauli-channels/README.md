# Unital Entanglement-Breaking Non-Pauli Channels Break the Two-Qubit Stabilizer Polytope Equality

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-16 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25288369](https://doi.org/10.5281/zenodo.25288369) · [All versions: 10.5281/zenodo.25288368](https://doi.org/10.5281/zenodo.25288368) · [Zenodo record](https://zenodo.org/records/25288369)

**Keywords:** magic state distillation, stabilizer polytope, entanglement-breaking channels, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Does the two-qubit bound-magic equality B_2 = _2 (Jung 2026, Concept DOI 10.5281/zenodo.24706046) survive when the Pauli-diagonal assumption on positive-partial-transpose (PPT) channels is relaxed to general unital entanglement-breaking channels? While every Pauli-diagonal PPT channel on two qubits maps every input into _2, we prove that relaxing Pauli-diagonality while preserving both unitality and entanglement breaking immediately breaks the inclusion B_n ⊆ _n for every n ≥ 1. Using the Pythagorean (3, 4, 5) Bloch vector, we construct an explicit rational unital entanglement-breaking channel Λ̃₂ = Λ̃₁^(⊗2) whose output on the pure stabilizer state |+ +⟩ violates the single-qubit stabilizer inequality IX + IY ≤ 1 with value 7/5 and violates the two-qubit stabilizer facet inequality y_(ent) ⋅ c(ρ) ≤ 1 (verified against all 60 pure two-qubit stabilizer states) with exact rational value 119/75. We further prove that Pauli twirling collapses Λ̃₂ to the completely depolarizing channel, explaining why Pauli-diagonal PPT checks miss this obstruction, and establish exact instability (t^(*) = 0) along the Pauli-PPT boundary as well as the exact depolarized exit threshold t^(*) = 75/119.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_unital-entanglement-breaking-non-pauli-channels.pdf](Jung_2026_unital-entanglement-breaking-non-pauli-channels.pdf) | 79,621 | `f12178666bb63a133a1a5749f79e5a7a6845b169a11159d066f20097a09480cf` | [Zenodo](https://zenodo.org/records/25288369/files/Jung_2026_unital-entanglement-breaking-non-pauli-channels.pdf?download=1) |
| unital-entanglement-breaking-non-pauli-channels-reproduction-1.0.0.zip | 85,298 | `af5ae042edc45f5e4badb6964e5ad1d97be2ace6ed161f5458d953034f06967c` | [Zenodo](https://zenodo.org/records/25288369/files/unital-entanglement-breaking-non-pauli-channels-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED_NONPAULI_UNITAL_EB stab60=60 max_y1q_stab=1 max_yent_stab=1 val_1q=7/5 val_ent=119/75 t_star=75/119 bnd_samples`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25288369](https://doi.org/10.5281/zenodo.25288369) |

## Cite

```bibtex
@misc{jung25288368,
  author = {Jung, Henry Chan},
  title = {Unital Entanglement-Breaking Non-Pauli Channels Break the Two-Qubit Stabilizer Polytope Equality},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25288369}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
