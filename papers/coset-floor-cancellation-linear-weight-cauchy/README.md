# Correction and Algebraic Sieve Record for Coset-Floor Cancellation in Linear-Weight Cauchy–Schwarz Sieves

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25679778](https://doi.org/10.5281/zenodo.25679778) · [All versions: 10.5281/zenodo.25397191](https://doi.org/10.5281/zenodo.25397191) · [Zenodo record](https://zenodo.org/records/25679778)

**Keywords:** binary linear codes, minimum distance 6, Sidon sets, counterexample, correction, coset-floor cancellation, linear-weight Cauchy-Schwarz, polynomial identities, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

This Version 1.0.5 correction retracts the even-redundancy code-length bounds claimed in Version 1.0.0, certifies the explicit 192-point Sidon set counterexample of Czerwinski and Pott giving a binary [192,176, 6] code (n₀(16) ≥ 193 > 155, A₆ = 2,028,096, doubly-even dual [192, 16, 64]), and preserves the valid algebraic core of the coset-floor linear-weight Cauchy–Schwarz calculation. Within any finite integer configuration satisfying the stated Case 3 incidence-sieve hypotheses, retaining the exact coset floor a_(x_(j)) ≥ 2k on every cross-pair in stratum k recovers a partition-independent +6δ term in the linear-weight numerator, lowering the lower bound for Δ_(ι)(δ) to (n + ι − 9)(t − δ) and cancelling both δ and (t − δ) identically. As an algebraic identity of the resulting sieve polynomials, this reduces the Case 3 leading constant from C₃ = 54 to C₃ = 42 and yields 70 exact-integer polynomial positivity certificates. Because the reduction from general binary linear [n, n − 2m, ≥ 6] codes to the external three-case sieve framework fails—as demonstrated by the [192,176, 6] code—these algebraic identities do not bound n₀(2m). All 81 pure-integer checks (11 counterexample and weight-structure checks and 70 algebraic sieve identities) are verified by a standalone zero-float Python script.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| coset-floor-cancellation-linear-weight-cauchy-reproduction-1.0.5.zip |  | `3c04f59ea25d5af0bbebc1acb4c5d1257c019897ebae3c42e7eed2333eab276b` | [Zenodo](https://zenodo.org/records/25679778/files/coset-floor-cancellation-linear-weight-cauchy-reproduction-1.0.5.zip?download=1) |
| Jung_2026_coset-floor-cancellation-linear-weight-cauchy.pdf |  | `8f2f5b2e97a740c701fad3a0b67d772a384c001a670ed2f233de294da73a2c9f` | [Zenodo](https://zenodo.org/records/25679778/files/Jung_2026_coset-floor-cancellation-linear-weight-cauchy.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_coset_floor_even_wall.py` (-ISB, -ISBO): `VERIFICATION_PASSED (total_checks: 81)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25679778](https://doi.org/10.5281/zenodo.25679778) |
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25671900](https://doi.org/10.5281/zenodo.25671900) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25647543](https://doi.org/10.5281/zenodo.25647543) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25643618](https://doi.org/10.5281/zenodo.25643618) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25641250](https://doi.org/10.5281/zenodo.25641250) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25397192](https://doi.org/10.5281/zenodo.25397192) |

## Cite

```bibtex
@misc{jung25397191,
  author = {Jung, Henry Chan},
  title = {Correction and Algebraic Sieve Record for Coset-Floor Cancellation in Linear-Weight Cauchy–Schwarz Sieves},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25679778}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
