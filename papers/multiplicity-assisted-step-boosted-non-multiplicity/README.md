# Multiplicity-Assisted Step-Boosted Non-Multiplicity Type Explosion, Super-Linear Excess for All d ≥ 9, Exact Gap Rigidity, and Zero-Shift All-K Fixed-Drop Lifting

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25674126](https://doi.org/10.5281/zenodo.25674126) · [All versions: 10.5281/zenodo.25467288](https://doi.org/10.5281/zenodo.25467288) · [Zenodo record](https://zenodo.org/records/25674126)

**Keywords:** numerical semigroups, Apery set, Apery drop, Cohen-Macaulay type, non-multiplicity generators, fixed-drop lifting, B2AGI, Transoperability, Theory of Transoperability, ToT, Ap\'ery set, Ap\'ery drop, Cohen--Macaulay type

## Abstract

For a numerical semigroup S and a non-multiplicity minimal generator m ∈ G(S) {mult (S)}, let d_(m)(S) be the Apéry drop and T_(max)^(non-mult)(d) be the supremum of t(S) − e(S) over all non-multiplicity pairs (S, m) with d_(m)(S) = d. Recent asymmetric shifted-center constructions achieved liminf_(d → ∞)T_(max)^(non-mult)(d)/d² ≥ 1/4 and super-linear excess T_(max)^(non-mult)(d) > d − 2 for all d ≥ 11, leaving the low-drop window 7 ≤ d ≤ 10 open and fixed-drop unbounded-embedding-dimension lifting known only at drops d ≥ 16. We make progress on both problems: we obtain super-linear excess for every d ≥ 9, closing d = 9, 10 of the window, and zero-shift all-K fixed-drop lifting for every d ≥ 10, by introducing the multiplicity-assisted step-boosted height-(0, 1, 2) family W_(h, b)^(nm) (h ≥ 2, b ≥ 2), which actively uses the multiplicity m − 1 ∈ G(S) via (m − 1) + (m + a_(j)) = 2m + (a_(j) − 1) to expand every height-2 block from length h to length h + 1 with step h + 2 and base generator m = (h + 2)(b + 2). We prove exact invariants e = h + b + 2, t = (h + 1)(b + 1), g_(F) = 2m − 3, d_(m) = h + b + 3 = e + 1, and symmetric excess t − e = hb − 1. Balancing (h, b) yields T_(max)^(non-mult)(d) ≥ ⌊(d² − 6d + 5)/4⌋ > d − 2 for every d ≥ 9, strictly improving the prior Q_(h, b)^(*, nm) bound by ⌊(d − 1)/2⌋ ≥ 5 at every d ≥ 11 and lowering the universal super-linear non-multiplicity threshold to d ≥ 9 (first member of the family with super-linear excess at d = 9: W_(3, 3)^(nm) at m = 25, multiplicity 24, e = 8, t = 16, t − e = 8 > 7). We further prove exact runner-up gap rigidity Δ_(m)(W_(h, b)^(nm)) = min (h + 1, b + 1) for all h ≥ 3, b ≥ 3 with zero exceptions, and extend this to a complete boundary-gap classification across all h, b ≥ 2 (showing Δ_(m) = 3 for every min (h, b) = 2, max (h, b) ≥ 4, with exact exceptions 1 at (2, 2) and 2 at (2, 3), (3, 2)). At the zero-shift slice h = 2 (C^(*) = 5m), explicit all-K lifting preserves fixed drop d_(M) = b + 5 and invariant super-linear excess t − e = 2b − 1 (d ≥ 10) while driving e(ℒ_(K)) = (b + 4) + (K − 1)(m − 1) → ∞. In addition to the general proofs, a zero-dependency pure-integer and Fraction script independently verifies the closed-form formulas and bounds in --full mode across 100 exact-gap grid instances, 11 boundary pairs (including their exact gaps), 33 universal witnesses (including the d ≥ 11 improvement identity), 24 all-K lifts, and 4 negative-control traps.

Open question. The low drops. Theorem (in the paper) gives super-linear excess for every d ≥ 9. Small examples exist below this: S = ⟨22, 23, 26, 27, 28, 35, 37⟩, m = 23, has d_(m) = 8, t = 14, e = 7, t − e = 7 > 6; and S = ⟨19, 23, 24, 28, 30, 40⟩, m = 23, has d_(m) = 6, t = 11, e = 6, t − e = 5 > 4. Which other drops d ≤ 7 admit t(S) − e(S) > d − 2, and is there an infinite family at d = 6 or 8?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| multiplicity-assisted-step-boosted-non-multiplicity-reproduction-1.0.3.zip |  | `7d532a8457dd23e232d98958067bd16019ba3c5e8c88f556244dd5a6d0f84541` | [Zenodo](https://zenodo.org/records/25674126/files/multiplicity-assisted-step-boosted-non-multiplicity-reproduction-1.0.3.zip?download=1) |
| Jung_2026_multiplicity-assisted-step-boosted-non-multiplicity.pdf |  | `95d1b0da6b3084f98f52954267ca2657066a88fb9cd64eca75a6a1b9f81749a1` | [Zenodo](https://zenodo.org/records/25674126/files/Jung_2026_multiplicity-assisted-step-boosted-non-multiplicity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_nmstepboost.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_nmstepboost.py` (-ISB, -ISBO): `  TOTAL DEFECTS: 0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25674126](https://doi.org/10.5281/zenodo.25674126) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25547438](https://doi.org/10.5281/zenodo.25547438) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25511165](https://doi.org/10.5281/zenodo.25511165) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25467289](https://doi.org/10.5281/zenodo.25467289) |

## Cite

```bibtex
@misc{jung25467288,
  author = {Jung, Henry Chan},
  title = {Multiplicity-Assisted Step-Boosted Non-Multiplicity Type Explosion, Super-Linear Excess for All d ≥ 9, Exact Gap Rigidity, and Zero-Shift All-K Fixed-Drop Lifting},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25674126}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
