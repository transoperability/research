# A Quarter-Quadratic Universal Ceiling and All-Parity Realization for k-Fold Multiple Apéry Reference Elements in Numerical Semigroups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 15 pages

[Version DOI: 10.5281/zenodo.25677762](https://doi.org/10.5281/zenodo.25677762) · [All versions: 10.5281/zenodo.25523709](https://doi.org/10.5281/zenodo.25523709) · [Zenodo record](https://zenodo.org/records/25677762)

**Keywords:** numerical semigroups, Apery sets, Cohen-Macaulay type, embedding dimension, symmetry drop, k-fold multiples, Sidon sets, Kunz coordinates, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a numerical semigroup S ≠ ℕ and a nonzero reference element m ∈ S {0}, the symmetry drop d_(m)(S):= m − max_(C)N_(m)(C) quantifies the deviation of the Apéry set Ap (S, m) from additive symmetry. While the unconditional ceiling t(S) − e(S) ≤ T^(*)(d) ∼ d²/2 holds for all m ∈ S {0} and is sharp whenever m is a minimal generator, the behavior of reducible reference elements m ∉ MinGen (S) for d ≥ 5 remained bracketed only between d²/8 (along even d ≥ 10) and d²/2, with no quadratic lower bound along odd d and with d = 5 open between 2 and 3. Building on the universal ceiling, triangular convolution identity, and even-d family of, we resolve these questions for the entire k-fold multiple regime m = km₀ (m₀ ∈ S {0}, k ≥ 2); reducible reference elements that are not multiples remain open, including T_(max)^(non-mingen)(5) ∈ {2, 3}. First, we prove a universal quarter-quadratic ceiling: for every S ≠ ℕ, every m₀ ∈ S {0}, and every integer k ≥ 2, letting d = d_(km₀)(S), we have t(S) − e(S) ≤ K^(*)(d), where K^(*)(d) = −1 for d ∈ {0, 1, 2}, K^(*)(d) = d − 3 for d ∈ {3, 4, 5}, and K^(*)(d) = ⌊(d² − 4d + 8)/4⌋ for d ≥ 6. In particular, the asymptotic quadratic constant drops by an exact factor of 2 from 1/2 to at most 1/4, and at d = 5 we determine the exact k = 2 ceiling T_(max)^(mult-2)(5) = 2 (and T_(max)^(mult-k)(5) ≤ 2 for all k ≥ 2). The proof combines an exact k-fold decomposed drop identity with a fixed-point-free involution pair-halving lemma on the unit-shift defect set U₁ and a boundary-shift obstruction for C₀ − m₀. Second, we construct two explicit height-3 Kunz families with an isolated midpoint unit-shift (N_(m₀)(C₀^(*) − m₀) = 1) covering every odd drop d ≥ 7 (d = 4q + 3 and d = 4q + 5), proving t(S) − e(S) = (d² − 10d + 13)/8 and (d² − 12d + 19)/8 with exact K-lifting. Combined with the prior even-d doubled height-4 family, this establishes the all-parity asymptotic bracket 1/8 ≤ liminf_(d → ∞)T_(max)^(mult-2)(d)/d² ≤ limsup_(d → ∞)T_(max)^(mult-k)(d)/d² ≤ 1/4 along all integers d → ∞.

Open question. Open: Does T_(max)^(mult-2)(d)/d² converge to 1/8 as d → ∞, or can a U₁-dominated numerical semigroup strictly exceed 1/8 (and, in parallel, does the quarter-quadratic ceiling K^(*)(d) ∼ d²/4 and T_(max)^(non-mingen)(5) = 2 extend to all non-multiple reducible reference elements m = a + b ∉ MinGen (S) with gcd (a, b) = 1)? Start here: Two concrete entry points are immediately testable: (i) for the [1/8, 1/4] gap, the smallest unresolved drop is d = 6 (comparing K^(*)(6) = 5 against the k = 2 witnesses in Table (in the paper) and Families A/B at d = 7, 9, 11 in Table …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| quarter-quadratic-universal-ceiling-all-parity-reproduction-1.0.2.zip |  | `6736044974274c006ab86e34674f2ea9bff5999cab670a4b629afd9d800441ad` | [Zenodo](https://zenodo.org/records/25677762/files/quarter-quadratic-universal-ceiling-all-parity-reproduction-1.0.2.zip?download=1) |
| Jung_2026_quarter-quadratic-universal-ceiling-all-parity.pdf |  | `88f1ec8df79f358f893639f30e57d2b73471b9cb6dcc8438adf8e3c0e1873dee` | [Zenodo](https://zenodo.org/records/25677762/files/Jung_2026_quarter-quadratic-universal-ceiling-all-parity.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `REPRODUCE.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `manifest.json`, `verify_kfoldquad.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_kfoldquad.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED=TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25677762](https://doi.org/10.5281/zenodo.25677762) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25637250](https://doi.org/10.5281/zenodo.25637250) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25523710](https://doi.org/10.5281/zenodo.25523710) |

## Cite

```bibtex
@misc{jung25523709,
  author = {Jung, Henry Chan},
  title = {A Quarter-Quadratic Universal Ceiling and All-Parity Realization for k-Fold Multiple Apéry Reference Elements in Numerical Semigroups},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25677762}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
