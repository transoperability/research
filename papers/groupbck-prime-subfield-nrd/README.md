# Subquadratic Non-Redundancy of GroupBCK over Elementary Abelian Groups via Prime-Subfield Polynomial Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25625424](https://doi.org/10.5281/zenodo.25625424) · [All versions: 10.5281/zenodo.25625423](https://doi.org/10.5281/zenodo.25625423) · [Zenodo record](https://zenodo.org/records/25625424)

**Keywords:** CSP non-redundancy, locally decodable codes, GroupBCK, elementary abelian groups, polynomial separation, two-query LDC, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Brakensiek, Conlon, Guruswami, He, Nie, Sankar, and Yu (arXiv:2610.38664v1) introduced a two-query locally decodable/correctable code (LDC/LCC) framework for upper-bounding the non-redundancy NRD of constraint satisfaction predicates, proving NRD (BCK, n) = O(n^(4/3)) and asking in Section 6 whether a more general theory clarifies which CSP predicates admit such tools. For prime-order groups ℤ/pℤ, Brakensiek and Guruswami (STOC 2025, arXiv:2411.03451, Theorem 7.13) already established NRD (AffBCK_(3, p), n) = Õ(n^(2 − 2/(2p − 1))) via a degree-2(p − 1) separating polynomial (Lemma 7.10), together with an Ω(n^(1.5)) lower bound for every abelian group with |G| ≥ 3 (Theorem 7.8). This short remark-level note records the elementary extension to elementary abelian groups G = 𝔽_(p)^(r) with r ≥ 2: applying the same product-of-missing-values polynomial over the prime subfield 𝔽_(p) yields total degree ℓ = 2r(p − 1) rather than 2(p^(r) − 1), giving NRD (GroupBCK_(𝔽_(p)^(r)), n) = Õ(n^(2 − 2/(2r(p − 1) + 1))) (for the Klein four-group 𝔽₂², Õ(n^(8/5)), placing its exponent in [1.5, 1.6] when combined with Brakensiek–Guruswami Theorem 7.8). We also state a multi-tuple chain-decomposition remark for the Section 3 method over general fields, citing the two-query LDC/LCC bounds of Goldreich–Karloff–Schulman–Trevisan and Dvir–Shpilka, and note two brief remarks on the absence of non-constant real embeddings of this form for finite groups and an O(n) bound for the permutation predicate S_(r). All main asymptotic bounds are proved by hand; the accompanying scripts verify finite instances and algebraic identities.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| groupbck-prime-subfield-nrd-reproduction-1.0.0.zip | 139,894 | `8de00e0a50aa98078a2726be35f81ef559022f7f25e0a226d9077cb4c9afa0b5` | [Zenodo](https://zenodo.org/records/25625424/files/groupbck-prime-subfield-nrd-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_groupbck-prime-subfield-nrd.pdf](Jung_2026_groupbck-prime-subfield-nrd.pdf) | 112,458 | `ff0c77ef69c7e1f52c85db463cf014c01479646bef5f70b282658851b87964ca` | [Zenodo](https://zenodo.org/records/25625424/files/Jung_2026_groupbck-prime-subfield-nrd.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `BrakensiekEtAlCspLdcTheory.lean`: ` Quot.sound]`
- `verify_cg_csp_ldc_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_independent_csp_ldc.py` (-ISB, -ISBO): `CHECKS=40/40`
- `verify_cg_csp_ldc.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625424](https://doi.org/10.5281/zenodo.25625424) |

## Cite

```bibtex
@misc{jung25625423,
  author = {Jung, Henry Chan},
  title = {Subquadratic Non-Redundancy of GroupBCK over Elementary Abelian Groups via Prime-Subfield Polynomial Separation},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25625424}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
