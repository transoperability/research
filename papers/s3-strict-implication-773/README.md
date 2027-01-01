# At least (773) one-variable equivalence classes in S3 strict implication

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.12 · 2026-12-29 · Preprint · 19 pages

[Version DOI: 10.5281/zenodo.25735022](https://doi.org/10.5281/zenodo.25735022) · [All versions: 10.5281/zenodo.24706033](https://doi.org/10.5281/zenodo.24706033) · [Zenodo record](https://zenodo.org/records/25735022)

**Keywords:** strict implication, modal logic, free algebras, subdirectly irreducible algebras, Hilbert algebras, endomorphism monoids, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Kowalski and Slaney proved that the one-variable strict implication fragment S3_(→) has finitely many equivalence classes and obtained a lower bound of 517 using algebras of order at most eight. We obtain a lower bound of 773—an increase of 256 classes—by adjoining a ten-element subdirectly irreducible algebra B to the twelve encoded smaller factors and closing the generator tuple under implication. The projection onto the twelve encoded smaller factors splits into 261 singleton fibers and 256 doubleton fibers, each differing solely on the monolith pair (0, 3) of B; we also show that no one-generated subdirectly irreducible S3_(→)-algebra has order nine. Structurally, we determine the S4_(→)-class partition, irredundant non-S4_(→) generating sets, global fiberwise Boolean-cube decompositions (modulo four A₇-monolith exceptions), and the uniqueness of B over its nine-element Hilbert subreduct. We further establish coatom–factor duality, the exact left-implication spectrum (seven values) in F₁(S3_(→)), automorphism rigidity (|End (Q)| = 773, |End (P)| = 517), and exact implication-depth spectra showing that the 256 fiber splits occur at depths 8, 9, 10. The encoded algebras and separating evaluations were checked with the Lean 4 kernel in version 1.0.2 (file preserved unchanged;), and Python verifiers replay the product sizes, fiber decomposition, order-nine exclusion, and structural theorems. The exact class count and the least order sufficient for separation remain open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_s3-strict-implication-773.pdf |  | `ae957d35c74776cac5d4d3c17650974268cce656a488e16c57e19249f414af1b` | [Zenodo](https://zenodo.org/records/25735022/files/Jung_2026_s3-strict-implication-773.pdf?download=1) |
| s3-strict-implication-773-reproduction-1.0.12.zip |  | `b487e121eb820006ce902d206648cd7c2e0c2386d8632634630a1cf160bc2a30` | [Zenodo](https://zenodo.org/records/25735022/files/s3-strict-implication-773-reproduction-1.0.12.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `inputs`, `paper`, `proof_files`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `S3OneVarSeparation.lean`: `'S3OneVar.cand10_terms_separate' does not depend on any axioms`
- `verify_order9_exclusion.py` (-ISB, -ISBO): `ORDER9_EXCLUSION_VERIFIED posets_m8=2045 hilberts_m8=4128 non_s4_le8=8(+1_I_lt_g) order9_non_s4=0 neg_ctrl=1/1`
- `verify_s3_onevar_v1.py` (-ISB, -ISBO): `S3_ONEVAR_ALL_VERIFIED s4=9 ks_le8=517 order9_si_stored=0 n10_si=1 new_lb=773 fibers=261+256*(0,3) split_80_3=(0,3) neg_`
- `verify_s3_structure_104.py` (-ISB, -ISBO): `S3_STRUCTURE_104_VERIFIED row_g=7 col_g=16 s4_P=[1,4,4,8,18,32,64,128,258] s4_Q=[1,4,4,8,18,32,64,128,514] i_s4_singleto`
- `verify_s3_structure_105.py` (-ISB, -ISBO): `S3_STRUCTURE_105_VERIFIED N8=517 N9=773 cube_P=256+2 cube_Q=512+2 col_g_proj=16 neg_ctrl=2/2`
- `verify_s3_structure_106.py` (-ISB, -ISBO): `S3_STRUCTURE_106_VERIFIED Q_cube=769+4 P_cube=513+4 isotone_H_S4=1 Q_mu_A7=765 P_mu_A7=509 non_A7_drop_match=8/8 neg_ctr`
- `verify_s3_structure_107.py` (-ISB, -ISBO): `S3_STRUCTURE_107_VERIFIED coatoms_Q=9 coatoms_P=8 mins_Q=2 img_pow2=8 img_pow2_p1=765 max_img=512 neg_ctrl=2/2`
- `verify_s3_structure_108.py` (-ISB, -ISBO): `S3_STRUCTURE_108_VERIFIED end_Q=773 end_P=517 aut_Q=1 aut_P=1 max_depth=10 first_sep_depth=8 d8_split=24 d9_split=132 d1`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.12 | 2026-12-29 | [10.5281/zenodo.25735022](https://doi.org/10.5281/zenodo.25735022) |
| 1.0.11 | 2026-12-28 | [10.5281/zenodo.25720055](https://doi.org/10.5281/zenodo.25720055) |
| 1.0.10 | 2026-12-27 | [10.5281/zenodo.25661255](https://doi.org/10.5281/zenodo.25661255) |
| 1.0.9 | 2026-12-26 | [10.5281/zenodo.25638007](https://doi.org/10.5281/zenodo.25638007) |
| 1.0.8 | 2026-12-25 | [10.5281/zenodo.25625415](https://doi.org/10.5281/zenodo.25625415) |
| 1.0.5 | 2026-12-23 | [10.5281/zenodo.25548491](https://doi.org/10.5281/zenodo.25548491) |

## Cite

```bibtex
@misc{jung24706033,
  author = {Jung, Henry Chan},
  title = {At least (773) one-variable equivalence classes in S3 strict implication},
  year = {2026},
  version = {1.0.12},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25735022}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
