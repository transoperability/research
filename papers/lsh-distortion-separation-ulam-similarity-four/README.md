# LSH Distortion Separation for Ulam Similarity on Four-Element Permutations

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-01 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25857206](https://doi.org/10.5281/zenodo.25857206) · [All versions: 10.5281/zenodo.25819502](https://doi.org/10.5281/zenodo.25819502) · [Zenodo record](https://zenodo.org/records/25857206)

**Keywords:** Ulam similarity, locality-sensitive hashing (LSH), distortion, positive semidefinite relaxation, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT, ToT.\\

## Abstract

Building on Ming Yang’s bounds on the optimal multiplicative LSH distortion Δ_(*)(n) of Ulam similarity sim (π, σ) = LCS (π, σ)/n on 𝔖_(n) (How Much Common Order Can a Hash Preserve? The LSH Distortion of Ulam Similarity, arXiv:2612.40672v1, 2026), we establish four exact finite and asymptotic results. First, we prove an exact realizability dichotomy for all n ≥ 1: Δ_(vec)(n) = Δ_(psd)(n) = Δ_(*)(n) = 1 for n ≤ 3 (certified at n = 3 by a 5-partition rational distribution matching all 36/36 entries), whereas Δ_(*)(n) ≥ Δ_(psd)(n) ≥ Δ_(vec)(n) > 1 for every n ≥ 4 via an explicit zero-sum eigenvector w ∈ {2, −1}²⁴ of 4S₄ lifted universally by suffix fixing together with a compactness/closedness bridge. Second, we determine the exact integer characteristic polynomial of M₄ = 4S₄ via six mutually orthogonal small-integer eigenspaces, construct a primary block-PSD upper bound proving Δ_vec(4) ≤ (43 + 3√(13))/48 < 2693/2400, and exhibit a rank-5 integer Gram dual V ∈ {−2, …, 2}^(24 × 5) proving Δ_(*)(4) ≥ Δ_(psd)(4) ≥ 321/286 > 2693/2400, yielding the strict separation Δ_(*)(4) ≥ Δ_(psd)(4) > Δ_(vec)(4) > 1. Third, aligning the two Möbius sign conventions, we replace the 3^(L) Boolean extrapolation factor in Yang’s Lemma 12 by the alternating-binomial sum ∑_(s ≤ r)C(L, s)C(L − s − 1, r − s), at most 2^(r)C(L, r), collapsing the lower-bound exponent constant inside Yang’s Theorem 7 and Lemmas 8–9 from 180 to 3(48ln 2)^(1/3) ≈ 9.6489 < 10. Fourth, we verify every hypothesis of Yang’s Theorem 16 and Lemma 13 to collapse the upper-bound leading constant from 8192 to 128e ≈ 347.940 < 348, which cannot be lowered by choosing parameters in Theorem 16 alone.

Open question. (1) Does Δ_(*)(n)/Δ_(vec)(n) diverge as n → ∞, or does the nuclear-norm bound ∥S_(n)∥_(*)/n! grow strictly slower than Δ_(psd)(n)? (2) Can correlated priority choices across consecutive opposite-direction scans (Yang §9.2) beat the 128e constant of independent-band Theorem 16 or improve the nlog log n/log n order? Start here. Reproduce the n = 4 exact baseline from the top directory of the companion package by running: python3 -I -B verify_yang_2612_40672_exact.py

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_lsh-distortion-separation-ulam-similarity-four.pdf](Jung_2026_lsh-distortion-separation-ulam-similarity-four.pdf) | 125,725 | `3b108b979fe16a2deb68f897f537a344b765b166a4f42d71727463ee6924a4f1` | [Zenodo](https://zenodo.org/records/25857206/files/Jung_2026_lsh-distortion-separation-ulam-similarity-four.pdf?download=1) |
| lsh-distortion-separation-ulam-similarity-four-reproduction-1.0.4.zip | 153,629 | `7c4d8cb9e8704150eb12bd7be71acb282007b544cbcf4f1c707da0ad6efc7b75` | [Zenodo](https://zenodo.org/records/25857206/files/lsh-distortion-separation-ulam-similarity-four-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verify_yang_2612_40672_c99.c`, `verify_yang_2612_40672_exact.py`, `yang_2612_40672_certificates.lean`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_yang_2612_40672_c99.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `yang_2612_40672_certificates.lean`: `'YangUlamLSH235.thm16_s3_mutant_counterexample_fails' does not depend on any axioms`
- `verify_yang_2612_40672_exact.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25857206](https://doi.org/10.5281/zenodo.25857206) |
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25855513](https://doi.org/10.5281/zenodo.25855513) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25840562](https://doi.org/10.5281/zenodo.25840562) |
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25829706](https://doi.org/10.5281/zenodo.25829706) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25819503](https://doi.org/10.5281/zenodo.25819503) |

## Cite

```bibtex
@misc{jung25819502,
  author = {Jung, Henry Chan},
  title = {LSH Distortion Separation for Ulam Similarity on Four-Element Permutations},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25857206}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
