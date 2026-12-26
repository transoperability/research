# Four-slot obstructions and residue bounds for fault-tolerant Nyquist cadences

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-16 · Preprint · 16 pages

[Version DOI: 10.5281/zenodo.25278532](https://doi.org/10.5281/zenodo.25278532) · [All versions: 10.5281/zenodo.24706781](https://doi.org/10.5281/zenodo.24706781) · [Zenodo record](https://zenodo.org/records/25278532) · [한국어](README_KO.md)

**Keywords:** irregular sampling, Nyquist frequency, slot deletion, residue classes, bipartite flow, fractional matching, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the common-step Nyquist criterion of Eyer and Bartholdi, the repeating window {0, 6, 7, 13} modulo 15 needs four slots to withstand one deletion, while {0, 1, 2} (three slots) suffices on the full grid. The difference is a missing residue class: the full grid occupies all three classes modulo 3, whereas {0, 6, 7, 13} omits 2 mod 3, so every triple repeats a class modulo 3 and raises both the integer and fractional minima to four. By a separate condition, the three-prime window {0, 16, 21, 25} modulo 30 needs three slots at deletion budget zero while its fractional relaxation has minimum two: here half-weights meet every prime-residue constraint, yet every pair of slots shares a residue modulo 2, 3, or 5. The Lean 4 kernel checks the finite obstructions and the underlying occupancy arithmetic, and a Python verifier checks both explicit windows. The cap-one packing maxima modulo 30 recover the integer value one and fractional value two of Füredi’s truncated Fano plane. This record does not determine minimal facet descriptions in slot coordinates or the dependence of search time on the deletion budget and prime count; candidate upper- and lower-bound arguments for the latter are sketched without a check.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_astra-fault-tolerant-nyquist-cadence.pdf](Jung_2026_astra-fault-tolerant-nyquist-cadence.pdf) | 157,507 | `5793246d92d945efd8bf48587609b1922b19a2fc83e0a6d194689696c00ad7a0` | [Zenodo](https://zenodo.org/records/25278532/files/Jung_2026_astra-fault-tolerant-nyquist-cadence.pdf?download=1) |
| astra-fault-tolerant-nyquist-cadence-reproduction-1.0.3.zip | 181,198 | `c09ee96dcae1ee13646b7ee8c2eaa9380aa6e0c40f5479b3dde567bb10bb3c4c` | [Zenodo](https://zenodo.org/records/25278532/files/astra-fault-tolerant-nyquist-cadence-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AstraNyquistCadence.lean`: `'AstraNyquistCadence.three_prime_30_d0_witness' does not depend on any axioms`
- `verify_astra_nyquist_v1.py` (-IB, -IBO): `ASTRA_NYQUIST_VERIFIED grid=99 even2=1725 two_prime=450 thmA=200 w15_opt=4 w30_gap=3/2.0`
- `verify_nyquist_exact_v2.py` (-IB, -IBO): `NYQUIST_EXACT_V2_PASS grid=99/99 l6_flow=189/189 w15_int_lp=4/4 w30_int_lp=3/2 controls=2/2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25278532](https://doi.org/10.5281/zenodo.25278532) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25246120](https://doi.org/10.5281/zenodo.25246120) |

## Cite

```bibtex
@misc{jung24706781,
  author = {Jung, Henry Chan},
  title = {Four-slot obstructions and residue bounds for fault-tolerant Nyquist cadences},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25278532}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.
