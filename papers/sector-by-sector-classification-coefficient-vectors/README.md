# Sector-by-Sector Classification of Coefficient Vectors in One-Loop HVBM Polarized Gluon Mixing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25610892](https://doi.org/10.5281/zenodo.25610892) · [All versions: 10.5281/zenodo.25588590](https://doi.org/10.5281/zenodo.25588590) · [Zenodo record](https://zenodo.org/records/25610892)

**Keywords:** HVBM, polarized gluon mixing, quasi-PDF, pseudo-PDF, coefficient vectors, renormalization, perturbative QCD, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Monahan and Neumann (arXiv:2612.35849v1) compute the one-loop matching of polarized gluon quasi- and pseudo-distributions in the ’t Hooft–Veltman–Breitenlohner–Maison (HVBM) γ₅ scheme and observe in Table 1 (p. 25) that among three published gluon operators, only M̃₀₀ is both multiplicatively renormalizable and free of the exterior divergence coefficient K_(∞). Here we record a short note classifying all tree-normalized coefficient vectors in the 7 × 7 mixing matrix of Eq. (21) (p. 10) at one loop in MS with c_(ev) = 0. Each of the Z_(∥ ⟂)² and non-evanescent Z_(⟂ ⟂)² sectors contains a unique tree-normalized vector, with K_(∞) = 3 and K_(∞) = −1 respectively (so neither is K_(∞)-free; allowing c_(ev) ≠ 0 admits the Z_(⟂ ⟂)² vector pp + pz − ev with K_(∞) = 0). In the Z_(∥ ⟂)Z_(⟂ ⟂) sector, vectors take the form c = (1, α, α, α, β, γ, 0), and K_(∞) = 0 holds if and only if γ = −2α, giving a two-parameter family whose form factors all collapse to M_(pp) under the symmetry relations of p. 18 (for g/g) and Eqs. (82)–(86) of p. 40 (for g/q, identically in d). We also note that the matrix representation R(a, b) is not faithful on (ℝ^(×))² because R(−a, −b) = R(a, b) (kernel {±(1, 1)}; in particular R is injective on positive Z), distinguish the annihilating cubic from its minimal degree at a = ±b, credit the one-loop n_(f)-independence and Mellin-moment identities to the target paper, its ancillary file, and the unpolarized predecessor arXiv:2609.40205, and state explicitly that lattice-operator realizability is not addressed.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sector-by-sector-classification-coefficient-vectors-reproduction-1.0.2.zip |  | `9b137aef04bd047c59203ffaa9749c1dcb441a5016b3b79562088477f54cb95e` | [Zenodo](https://zenodo.org/records/25610892/files/sector-by-sector-classification-coefficient-vectors-reproduction-1.0.2.zip?download=1) |
| Jung_2026_sector-by-sector-classification-coefficient-vectors.pdf |  | `4adec345fb2e7c728ab252631c766be843255d54aef44bdf5bc9cc36d04b5391` | [Zenodo](https://zenodo.org/records/25610892/files/Jung_2026_sector-by-sector-classification-coefficient-vectors.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `HVBMGluonMixing.lean`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `check_independent_hvbm_gluon.py`, `hvbm-polarized-gluon-sectors.tex`, `verify_hvbm_gluon_release.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `HVBMGluonMixing.lean`: `'HVBMGluonMixing.thm4_idempotents_tripotent_and_su3_roots' depends on axioms: [propext]`
- `check_independent_hvbm_gluon.py` (-ISB, -ISBO): `SUMMARY 20/20 PASS`
- `verify_hvbm_gluon_release.py` (-ISB, -ISBO): `C07_ALL_GATES: PASS (8/8 GATES VERIFIED, EXACT FRACTION)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25610892](https://doi.org/10.5281/zenodo.25610892) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25589323](https://doi.org/10.5281/zenodo.25589323) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25588591](https://doi.org/10.5281/zenodo.25588591) |

## Cite

```bibtex
@misc{jung25588590,
  author = {Jung, Henry Chan},
  title = {Sector-by-Sector Classification of Coefficient Vectors in One-Loop HVBM Polarized Gluon Mixing},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25610892}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
