# The Parseval–Simplex Barrier: A Quadratic Redundancy Lower Bound, Analytic Exclusion of High-Rate [n,k,≥ 3] Codes from L3, and Complete Classification for Redundancy r ≤ 4

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25676569](https://doi.org/10.5281/zenodo.25676569) · [All versions: 10.5281/zenodo.25310846](https://doi.org/10.5281/zenodo.25310846) · [Zenodo record](https://zenodo.org/records/25676569)

**Keywords:** linear fixed-point codes, Parseval-Simplex barrier, dual weight-3 codewords, binary linear codes, redundancy lower bounds, locally repairable codes, B2AGI, Transoperability, Theory of Transoperability, ToT, Parseval--Simplex barrier, dual weight-$3$ codewords

## Abstract

A binary linear [n, k] code C ⊆ 𝔽₂^(n) belongs to the linear fixed-point class ℒ₃ (equivalently, its coordinate–triple incidence graph admits a matching of n distinct weight-3 dual codewords saturating all n coordinates) only if its dual code C^(⟂) contains at least n codewords of Hamming weight 3, i.e., A₃(C^(⟂)) ≥ n. Prior exclusions of half-rate and above-half-rate [n, k, ≥ 3] codes for n ≤ 10 relied on exhaustive systematic enumeration over up to 65,780 matrices. In this paper we replace those finite searches with a five-line Fourier-analytic inequality on the binary simplex code Simplex (r) and place it alongside an elementary linear support-covering bound. Viewing the n distinct nonzero columns of a parity-check matrix H ∈ 𝔽₂^(r × n) (r = n − k ≥ 3) as a subset S ⊆ 𝔽₂^(r) {0} with complement S̄ of size m = 2^(r) − 1 − n, an exact Parseval second-moment identity on 𝔽₂^(r) {0} combined with Cauchy–Schwarz on S and S̄ undergoes an exact algebraic cancellation to yield the closed-form denominator D(n, r) = 2^(r − 2)n(n − 11) + 9(2^(r) − 1) and the universal upper bound A₃(C^(⟂)) ≤ ⌊nm ⋅ 2^(r − 2)/D(n, r)⌋ whenever D(n, r) > 0. Consequently, every [n, k, ≥ 3] code in ℒ₃ with redundancy r ≥ 3 must satisfy 2^(r − 2)n(n − 10) ≤ (2^(r − 2) − 9)(2^(r) − 1), implying n(n − 10) < 2^(r) − 1 and, for all n ≥ 11, r ≥ ⌈log₂(n(n − 10) + 1)⌉. Alongside this second-moment barrier, a basis-support covering argument gives the universal linear bound n ≤ 3r (so r ≥ ⌈n/3⌉ and k ≤ ⌊2n/3⌋) for every C ∈ ℒ₃. The two bounds are complementary: the Parseval–Simplex barrier is strictly sharper than n ≤ 3r for all 3 ≤ r ≤ 8, ties it at (r, n) = (9, 28), and is overtaken by the linear bound for r ≥ 10. Without computer search, the Parseval–Simplex barrier excludes all [n, k, ≥ 3] codes with r = 3 (n ≠ 5), r = 4 (n ≥ 8), and r = 5 (n ≥ 10), all half-rate or above-half-rate codes (k ≥ n/2) for n ≤ 11, and all strictly above-half-rate codes (k > n/2) for n ≤ 14 and n = 16. We further prove sharp simplex-complement vanishing (A₃(C^(⟂)) = 0 for all n ≥ 2^(r − 1) + 3) and boundary rigidity (A₃(C^(⟂)) ≤ 1 at n = 2^(r − 1) + 2 for r ≥ 4, and at n = 2^(r − 1) + 1 for r ≥ 5), and complete the exhaustive ℒ₃ classification for all non-trivial (k ≥ 1) [n, k, ≥ 3] codes with r ≤ 4: none exist for r ≤ 3, while for r = 4 the codes in ℒ₃ are exactly 15 of the 16 [5, 1, ≥ 3] codes, 165 of the 175 [6, 2, ≥ 3] codes, and 30 of the 1,605 [7, 3, ≥ 3] codes (precisely the coordinate permutations of the Fano [7, 3, 4] simplex code), and none for n ∈ [8, 15] (in systematic form [I₄ ∣ M], with the columns of M unordered: 10/11, 52/55, 4/165; noting that at k = 0, the trivial zero code [4, 0] also lies in ℒ₃). All identities, thresholds, sharpness witnesses, and classifications are verified by a pure-integer, read-only Python script.

Open question. At r = 6, n = 12, the discrete Parseval–Simplex bound gives A₃(C^(⟂)) ≤ 12 = n with total second-moment slack at most 2,496 − (108 + 2,382) = 6. Does [12, 6, ≥ 3] ∩ ℒ₃ = ∅ hold (for example, by analyzing the near-equality rigidity of (in the paper)), and is R(C) < 1/2 a universal theorem for all [n, k, ≥ 3] codes in ℒ₃?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_linear-fixed-point-parseval-simplex-barrier.pdf |  | `e7f0635eea498941f0fae2dc6ddf6b418b4f059d9737d4dc5c6bf8b1211151bd` | [Zenodo](https://zenodo.org/records/25676569/files/Jung_2026_linear-fixed-point-parseval-simplex-barrier.pdf?download=1) |
| linear-fixed-point-parseval-simplex-barrier-reproduction-1.0.4.zip |  | `c1d005c83bb5061c7f4003f5b3673273667682dff701bda1b5b1817037bfd1e2` | [Zenodo](https://zenodo.org/records/25676569/files/linear-fixed-point-parseval-simplex-barrier-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_parseval_simplex.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25676569](https://doi.org/10.5281/zenodo.25676569) |
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25585470](https://doi.org/10.5281/zenodo.25585470) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552863](https://doi.org/10.5281/zenodo.25552863) |

## Cite

```bibtex
@misc{jung25310846,
  author = {Jung, Henry Chan},
  title = {The Parseval–Simplex Barrier: A Quadratic Redundancy Lower Bound, Analytic Exclusion of High-Rate [n,k,≥ 3] Codes from L3, and Complete Classification for Redundancy r ≤ 4},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25676569}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
