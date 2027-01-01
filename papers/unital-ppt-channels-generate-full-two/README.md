# Unital PPT Channels Generate the Full Two-Qubit State Space and Break the Separable Bound-Magic Ceiling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25482459](https://doi.org/10.5281/zenodo.25482459) · [All versions: 10.5281/zenodo.25398544](https://doi.org/10.5281/zenodo.25398544) · [Zenodo record](https://zenodo.org/records/25482459)

**Keywords:** magic state distillation, stabilizer polytope, PPT channels, entanglement-breaking channels, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

What happens to the two-qubit bound-magic region when both unitality and the PPT Choi condition (across in ∣ out) are preserved, while Pauli-diagonality and output separability are dropped? In the baseline Pauli+Unital+PPT theorem (Jung 2026, Concept DOI 10.5281/zenodo.24706046), ℬ₂ = STAB₂; under product-EB (H1) and non-unital EB (H2), the generated region expands first strictly beyond STAB₂ and then to SEP₂, remaining strictly inside the separable ceiling. Here we prove that retaining unitality and PPT (even with separable in ∣ out Choi state) collapses the bound to the entire state space: ℬ_(n)^(Unital, PPT) = 𝒟(ℂ^(2^(n))) for every n ≥ 1, so the unital-PPT region strictly contains STAB₂, ℬ₂^(H1) and SEP₂ (which are not nested, since STAB₂ contains the stabilizer Bell states). Second, using an exact sum-of-squares identity, we prove that the valid stabilizer inequality y_stab = (1)/(2)(IZ + ZI + XX - YY) ≤ 1 (a supporting hyperplane of STAB₂ that meets it only in the edge joining |00⟩⟨00| and |Φ⁺⟩⟨Φ⁺|, not one of its 22,320 facets) holds not only over all 60 pure stabilizer states but over all of SEP₂, where equality holds only at |00⟩⟨00|. Yet Pythagorean unital-PPT measure-and-prepare channels on |00⟩⟨00| attain y_(stab) = 31/25 (Bell fidelity 16/25 > 1/2) for (3, 4, 5) and y_(stab) = 239/169 (Bell fidelity 144/169 > 1/2, approaching √(2)) for (5, 12, 13), simultaneously witnessing escape from STAB₂, escape from SEP₂, and bipartite output entanglement. Third, Pauli twirling collapses the (5, 12, 13) channel to a unital PPT Pauli channel with λ_(IZ) = 60/169 (output in STAB₂ with y_(stab) = 30/169), yielding exact thresholds t_(twirl)^(*) = 139/209 and t_(dep)^(*) = 169/239 for violating the witness y_(stab) ≤ 1; the outputs leave STAB₂ exactly at t = 109/249 and t = 169/309, and leave SEP₂ at t = √(24961)/(238+√(24961)) ≈ 0.399 and t = 169/407.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unital-ppt-channels-generate-full-two-reproduction-1.0.1.zip | 111,462 | `488478db34e6b02827293ef33faf4d1d0df6433dff402d2839a234fae5f05b5b` | [Zenodo](https://zenodo.org/records/25482459/files/unital-ppt-channels-generate-full-two-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_unital-ppt-channels-generate-full-two.pdf](Jung_2026_unital-ppt-channels-generate-full-two.pdf) | 103,628 | `3282ffede88071e1d534e17a5be7595eca5919cf90d825fa3523ec8b9ecc3a64` | [Zenodo](https://zenodo.org/records/25482459/files/Jung_2026_unital-ppt-channels-generate-full-two.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFIED_UNITAL_PPT_MAGIC scan_5zero=PASS stab60=60 max_stab=1 y_345=31/25 bell_345=16/25 y_512=239/169 bell_512=144/169`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25482459](https://doi.org/10.5281/zenodo.25482459) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25398545](https://doi.org/10.5281/zenodo.25398545) |

## Cite

```bibtex
@misc{jung25398544,
  author = {Jung, Henry Chan},
  title = {Unital PPT Channels Generate the Full Two-Qubit State Space and Break the Separable Bound-Magic Ceiling},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25482459}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
