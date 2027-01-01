# Subquadratic Non-Redundancy of GroupBCK over Elementary Abelian Groups via Prime-Subfield Polynomial Separation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25658019](https://doi.org/10.5281/zenodo.25658019) · [All versions: 10.5281/zenodo.25625423](https://doi.org/10.5281/zenodo.25625423) · [Zenodo record](https://zenodo.org/records/25658019)

**Keywords:** CSP non-redundancy, GroupBCK, elementary abelian groups, polynomial separation, degeneracy, kernelization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Brakensiek, Conlon, Guruswami, He, Nie, Sankar, and Yu (arXiv:2610.38664v1) introduced a two-query locally decodable/correctable code (LDC/LCC) framework for upper-bounding the non-redundancy NRD of constraint satisfaction predicates, proving NRD (BCK, n) = O(n^(4/3)) and asking in Section 6 whether a more general theory clarifies which CSP predicates admit such tools. For prime-order groups ℤ/pℤ, Brakensiek and Guruswami (STOC 2025, arXiv:2411.03451, Theorem 7.13) already established NRD (3LIN_(ℤ/p)^(*), n) = Õ(n^(2 − 2/(2p − 1))) via an ensemble polynomial bound of degree 2(p − 1) (Lemma 7.10), together with an Ω(n^(1.5)) lower bound for every abelian group with |G| ≥ 3 (Theorem 7.8). This short note records the extension to elementary abelian groups G = 𝔽_(p)^(r) with r ≥ 2 for fixed p, r: applying the zero-indicator product _j=1^r (1 - x_j^p-1)(1 - y_j^p-1) over the prime subfield 𝔽_(p) yields total degree ℓ = 2r(p − 1). Combining conditional non-redundancy reduction (Proposition 7.3 of Brakensiek–Guruswami / Proposition 2.4 of Brakensiek et al.) with the 𝔽_(p)-linear ensemble degeneracy argument of Brakensiek–Guruswami Section 7.4 yields NRD (GroupBCK_(𝔽_(p)^(r)), n) = Õ_(p, r)(n^(2 − 2/(2r(p − 1) + 1))) (and the same kernelization size bound). For the Klein four-group 𝔽₂², this gives Õ(n^(8/5)), placing its exponent in [1.5, 1.6] alongside the Ω(n^(1.5)) lower bound. We also state a conditional chain-decomposition remark for multiple forbidden tuples and note the absence of naive degree-1 real embeddings for finite groups. All asymptotic bounds are proved by hand; the accompanying Python and C99 scripts verify finite instances and algebraic identities.

Open question. Where in [1.5, 1.6] does the true non-redundancy exponent of GroupBCK_(𝔽₂²) lie?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| groupbck-prime-subfield-nrd-reproduction-1.0.1.zip |  | `1eb1815f7c347e003a2191b711ef1ae562bf3b436f530f2eafe26cd80536545f` | [Zenodo](https://zenodo.org/records/25658019/files/groupbck-prime-subfield-nrd-reproduction-1.0.1.zip?download=1) |
| Jung_2026_groupbck-prime-subfield-nrd.pdf |  | `21705413deab0713af8f292f9d1a6766b9c27c1992a9bfa4fdc7f5e19b3acd86` | [Zenodo](https://zenodo.org/records/25658019/files/Jung_2026_groupbck-prime-subfield-nrd.pdf?download=1) |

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
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25658019](https://doi.org/10.5281/zenodo.25658019) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25625424](https://doi.org/10.5281/zenodo.25625424) |

## Cite

```bibtex
@misc{jung25625423,
  author = {Jung, Henry Chan},
  title = {Subquadratic Non-Redundancy of GroupBCK over Elementary Abelian Groups via Prime-Subfield Polynomial Separation},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25658019}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
