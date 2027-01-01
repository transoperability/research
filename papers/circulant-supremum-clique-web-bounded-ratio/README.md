# Circulant Supremum for the Clique-Web Bounded Ratio CW7^1 and Independent Rank-Two Hypermetric Proofs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25617232](https://doi.org/10.5281/zenodo.25617232) · [All versions: 10.5281/zenodo.25582351](https://doi.org/10.5281/zenodo.25582351) · [Zenodo record](https://zenodo.org/records/25617232)

**Keywords:** Lorentzian polynomials, bounded ratios, clique-web inequality, hypermetric inequality, Schur complement, circulant matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Huang, Huh, Soskin, and Wang (arXiv:2510.25030v3, 6 November 2026) formulated Conjecture 5.5 (PDF p. 22) on coefficientwise nonnegativity for rank-two bounded ratios of Lorentzian matrices, and asked in footnote 3 (p. 8) whether a universal constant c exists after counterexamples to Conjecture 1.10 (p. 8) by Baldi–Kummer and Zhou. We give independent proofs matching results of Vaseghi (doi:10.5281/zenodo.24346395) for all integral hypermetric exponents via the dual Cauchy identity and a staircase Schur product (Theorems and), and for the seven-index clique-web facet CW₇¹ at rank two ((1)). Our main new result determines the exact supremum of the normalized CW₇¹ ratio over the Baldi–Kummer three-parameter Lorentzian circulant family P(r, q, t): _P(r,q,t)∈L_7^+ P(r,q,t)^(1)/(4)CW_7^1 = ((5+√(5))/(4))^5/4 ≈ 2.097989.This value is approached (though not attained) by boundary matrices of rank at most 3 (checked exactly overQ({5})), and exceeds both the Baldi–Kummer witness (2.01638) and Zhou’s rank-3 example (2.0249); an explicit integer matrix P(1720, 4500, 50) achieves 1.8^(5/4) ≈ 2.08493. Finally, we record an LP-duality restatement of the footnote 3 question ((1)) and a two-apex regular-graph family bounded by 4 when λ₂(G) ≥ 0 ((2)). Primary reproduction uses an independent Python checker that directly tests the Lorentzian eigenvalue property of the witnesses.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| circulant-supremum-clique-web-bounded-ratio-reproduction-1.0.2.zip |  | `6258d0d87f055daebb47547062a0a1130f38146e31ab356d3930e0ed437e403a` | [Zenodo](https://zenodo.org/records/25617232/files/circulant-supremum-clique-web-bounded-ratio-reproduction-1.0.2.zip?download=1) |
| Jung_2026_circulant-supremum-clique-web-bounded-ratio.pdf |  | `a22053a5a9aa316c48d64b01c6ef674dd34bcd69c1fe01dfc1dcf3f9319a93dc` | [Zenodo](https://zenodo.org/records/25617232/files/Jung_2026_circulant-supremum-clique-web-bounded-ratio.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `RankTwoBoundedRatios.lean`: `'HuangHuh251025030.thm12_cw7_rank2_partition' does not depend on any axioms`
- `rank_two_bounded_ratio_checks.c` (-O0, -O3): `TOTAL_FNV1A_64=39919e211d2d00e9`
- `check_independent_lorentzian_bounded_ratios.py` (-ISB, -ISBO): `ALL PASS`
- `rank_two_bounded_ratio_checks.py` (-ISB, -ISBO): `TOTAL_FNV1A_64=39919e211d2d00e9`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25617232](https://doi.org/10.5281/zenodo.25617232) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25609168](https://doi.org/10.5281/zenodo.25609168) |
| 1.0.0 | 2026-12-24 | [10.5281/zenodo.25582352](https://doi.org/10.5281/zenodo.25582352) |

## Cite

```bibtex
@misc{jung25582351,
  author = {Jung, Henry Chan},
  title = {Circulant Supremum for the Clique-Web Bounded Ratio CW7^1 and Independent Rank-Two Hypermetric Proofs},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617232}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
