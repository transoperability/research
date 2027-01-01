# Correction and Algebraic Sieve Record for Coset-Floor Cancellation in Linear-Weight Cauchy–Schwarz Sieves

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25647543](https://doi.org/10.5281/zenodo.25647543) · [All versions: 10.5281/zenodo.25397191](https://doi.org/10.5281/zenodo.25397191) · [Zenodo record](https://zenodo.org/records/25647543)

**Keywords:** binary linear codes, minimum distance 6, Sidon sets, counterexample, correction, coset-floor cancellation, linear-weight Cauchy-Schwarz, polynomial identities, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

This Version 1.0.3 correction retracts the even-redundancy code-length bounds claimed in Version 1.0.0, certifies the explicit 192-point Sidon set counterexample of Czerwinski and Pott giving a binary [192,176, ≥ 6] code (n₀(16) ≥ 193 > 155), and preserves the valid algebraic core of the coset-floor linear-weight Cauchy–Schwarz calculation. Within any finite integer configuration satisfying the stated Case 3 incidence-sieve hypotheses, retaining the exact coset floor a_(x_(j)) ≥ 2k on every cross-pair in stratum k recovers a partition-independent +6δ term in the linear-weight numerator, lowering the lower bound for Δ_(ι)(δ) to (n + ι − 9)(t − δ) and cancelling both δ and (t − δ) identically. As an algebraic identity of the resulting sieve polynomials, this reduces the Case 3 leading constant from C₃ = 54 to C₃ = 42 and yields 70 exact-integer polynomial positivity certificates. Because the reduction from general binary linear [n, n − 2m, ≥ 6] codes to the external three-case sieve framework fails—as demonstrated by the [192,176, ≥ 6] code—these algebraic identities do not bound n₀(2m). All 78 pure-integer checks (8 counterexample checks and 70 algebraic sieve identities) are verified by a standalone zero-float Python script.

Open question. (1) What are the exact values of n₀(14) above 87, n₀(16) above 193, and n₀(18) above 285? (2) Which restricted classes of binary linear [n, n − 2m, ≥ 6] codes actually satisfy the three-case incidence-sieve hypotheses? (3) Can the Case 1 constants C₁^(odd) = 34 and C₁^(even) = 31 be re-derived self-containedly inside a corrected code-theoretic moment inequality? Start here. Reproduce all 78 checks by running python3 -I -S -B verification/verify_coset_floor_even_wall.py (with --negative for the m = 8 refutation and --mutate for the Sidon collision control), then evaluate the dual-weight strata of ker (H) …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| coset-floor-cancellation-linear-weight-cauchy-reproduction-1.0.3.zip | 134,290 | `711545c326bc1e94a8f08b308812bc75d109b24d14344b6c7eee0b951e8ec601` | [Zenodo](https://zenodo.org/records/25647543/files/coset-floor-cancellation-linear-weight-cauchy-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_coset-floor-cancellation-linear-weight-cauchy.pdf](Jung_2026_coset-floor-cancellation-linear-weight-cauchy.pdf) | 116,148 | `108b17ffd9e2c5903d7308f8954167fca1293ba7a48c9a53bcb775a43855b6df` | [Zenodo](https://zenodo.org/records/25647543/files/Jung_2026_coset-floor-cancellation-linear-weight-cauchy.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_coset_floor_even_wall.py` (-ISB, -ISBO): `VERIFICATION_PASSED (total_checks: 78)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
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
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25647543}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
