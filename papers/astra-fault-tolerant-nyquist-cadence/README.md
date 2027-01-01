# Four-slot obstructions and residue bounds for fault-tolerant Nyquist cadences

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-29 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25725482](https://doi.org/10.5281/zenodo.25725482) · [All versions: 10.5281/zenodo.24706781](https://doi.org/10.5281/zenodo.24706781) · [Zenodo record](https://zenodo.org/records/25725482) · [한국어](README_KO.md)

**Keywords:** irregular sampling, Nyquist frequency, slot deletion, residue classes, bipartite flow, fractional matching, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For the common-step Nyquist criterion of Eyer and Bartholdi, the repeating window {0, 6, 7, 13} modulo 15 needs four slots to withstand one deletion, while {0, 1, 2} (three slots) suffices on the full grid. The difference is a missing residue class: the full grid occupies all three classes modulo 3, whereas {0, 6, 7, 13} omits 2 mod 3, so every triple repeats a class modulo 3 and raises both the integer and fractional minima to four. By a separate condition, the three-prime window {0, 16, 21, 25} modulo 30 needs three slots at deletion budget zero while its fractional relaxation has minimum two: here half-weights meet every prime-residue constraint, yet every pair of slots shares a residue modulo 2, 3, or 5. The Lean 4 kernel checks the finite obstructions and the underlying occupancy arithmetic, and a Python verifier checks both explicit windows. The cap-one packing maxima modulo 30 recover the integer value one and fractional value two of Füredi’s truncated Fano plane. This record does not determine minimal facet descriptions in slot coordinates or the dependence of search time on the deletion budget and prime count; candidate upper- and lower-bound arguments for the latter are sketched without a check.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| astra-fault-tolerant-nyquist-cadence-reproduction-1.0.6.zip |  | `968138effc961335abf9b543ea1e9660d8ddc7877a861c325809c75df0c4f2de` | [Zenodo](https://zenodo.org/records/25725482/files/astra-fault-tolerant-nyquist-cadence-reproduction-1.0.6.zip?download=1) |
| Jung_2026_astra-fault-tolerant-nyquist-cadence.pdf |  | `f679acdc8483baedcd54599758f8f1e543728aea2d40234aec52453b59adf44b` | [Zenodo](https://zenodo.org/records/25725482/files/Jung_2026_astra-fault-tolerant-nyquist-cadence.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `AstraNyquistCadence.lean`: `'AstraNyquistCadence.three_prime_30_d0_witness' does not depend on any axioms`
- `verify_astra_nyquist_v1.py` (-IB, -IBO): `ASTRA_NYQUIST_VERIFIED grid=99 even2=1725 two_prime=450 thmA=200 w15_opt=4 w30_gap=3/2.0`
- `verify_nyquist_exact_v2.py` (-IB, -IBO): `NYQUIST_EXACT_V2_PASS grid=99/99 l6_flow=189/189 w15_int_lp=4/4 w30_int_lp=3/2 controls=2/2`
- `verify_nyquist_revision_v3.py` (-IB, -IBO): `NYQUIST_REVISION_V3_PASS checks=7 two_prime_lp_gap=3/2<2 w30_rounded_gap=2<3 w105_rounded_gap=3<4 w15_zero_gap=4/4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-29 | [10.5281/zenodo.25725482](https://doi.org/10.5281/zenodo.25725482) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25672288](https://doi.org/10.5281/zenodo.25672288) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25650958](https://doi.org/10.5281/zenodo.25650958) |

## Cite

```bibtex
@misc{jung24706781,
  author = {Jung, Henry Chan},
  title = {Four-slot obstructions and residue bounds for fault-tolerant Nyquist cadences},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25725482}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
