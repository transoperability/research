# Exact Global Trisecant Classification, Countermonotone Identification, and Exponential Non-Identifiability in Finite Luce Mixtures

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25406518](https://doi.org/10.5281/zenodo.25406518) · [All versions: 10.5281/zenodo.25406517](https://doi.org/10.5281/zenodo.25406517) · [Zenodo record](https://zenodo.org/records/25406518)

**Keywords:** Luce mixtures, discrete choice identification, trisecant classification, countermonotone identification, bipartite graphs, formal verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When does a finite mixture of Luce (multinomial logit) decision-makers fail to be globally identified from menu variation? Suleymanov (2026, arXiv:2612.24954v1) established generic global identification once the menu design contains a pair-augmentation graph with at least K edges (for K mixture types) and proved sharpness via Example 2 and Proposition 2(b)–(c). Here we answer three exact structural questions left open by those sharpness constructions: (i) for K = 2 types observed on a single pair (e = 1 < K), we derive the exact closed-form third intersection point of any secant line with the Luce hypersurface in terms of three bilinear invariants (Δ₁, Δ₂, Δ₁₂), proving that every countermonotone pair of types—as well as the entire comonotone middle cone containing all proportional utilities—is globally identified even below the e ≥ K threshold, and characterizing the exact open-wedge iff condition for non-identifiability; (ii) at Suleymanov’s e = K − 1 disjoint-pair boundary, we show that open-set non-identifiability scales exponentially to at least 2^(K − 1) distinct, invertible, pairwise non-relabelable mixtures for every K ≥ 2; and (iii) we prove that Proposition 2(b)’s private-pair hypothesis can be replaced by bipartiteness: every bipartite pair-augmentation graph, even with zero private pairs and arbitrarily many edges e ≫ K, admits exact collinear non-identifiability, while any odd cycle breaks the construction. All algebraic identities and sign dichotomies are machine-checked in pure-Init Lean 4 (10 theorems, zero sorry, zero warnings) and cross-verified by an exact rational Python suite (2,512/2,512 checks passing, with 3/3 negative controls aborting cleanly).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-global-trisecant-classification-countermonotone-identification-reproduction-1.0.0.zip | 125,987 | `e91aa447454b1b938d874354e1d34c9b0d1f096d9d4450c9ed14ef420b319f04` | [Zenodo](https://zenodo.org/records/25406518/files/exact-global-trisecant-classification-countermonotone-identification-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_exact-global-trisecant-classification-countermonotone-identification.pdf](Jung_2026_exact-global-trisecant-classification-countermonotone-identification.pdf) | 106,435 | `602aa1798aceb8945f65baf0faa3f7ae319d467f6c4c38e16f9305e392da90af` | [Zenodo](https://zenodo.org/records/25406518/files/Jung_2026_exact-global-trisecant-classification-countermonotone-identification.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `LuceMixtureTrisecantClassificationAddendum.lean`: `'LuceMixtureTrisecantClassification.thm_bipartite_zero_private_pair_collinearity_and_odd_cycle_break' does not depend on`
- `verify_luce_mixture_trisecant_classification_addendum.py` (-ISB, -ISBO): `TOTAL_EXACT_CHECKS: 2512 / 2512 PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406518](https://doi.org/10.5281/zenodo.25406518) |

## Cite

```bibtex
@misc{jung25406517,
  author = {Jung, Henry Chan},
  title = {Exact Global Trisecant Classification, Countermonotone Identification, and Exponential Non-Identifiability in Finite Luce Mixtures},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406518}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
