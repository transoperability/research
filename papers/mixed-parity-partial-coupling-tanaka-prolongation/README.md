# Mixed-Parity and Partial-Coupling Tanaka Prolongation of Multi-Chain Nilpotent Lie Algebras

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-24 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25602244](https://doi.org/10.5281/zenodo.25602244) · [All versions: 10.5281/zenodo.25311162](https://doi.org/10.5281/zenodo.25311162) · [Zenodo record](https://zenodo.org/records/25602244)

**Keywords:** Tanaka prolongation, graded nilpotent Lie algebras, mixed parity, partial coupling, Jacobi obstruction, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We generalize the all-or-nothing coupling dichotomy of multi-chain Tanaka prolongation over ℝ (building on the bracket-table series with baseline Concept DOI 10.5281/zenodo.25066510, v1.0.1 10.5281/zenodo.25079032) to the mixed-parity, partial-coupling regime. Given m ≥ 2 chains of lengths a = (a₁, …, a_(m)) partitioned into a coupled subset C (odd a_(i) ≥ 3 with self-terminal brackets [v_(i), c_(i, a_(i))] = w_(i)) and an uncoupled subset U = {1, …, m} C (arbitrary even or odd lengths a_(j) ≥ 2 with w_(j) = 0), we prove three exact structural results: (1) a closed-form 𝔤₀ dimension formula dim 𝔤₀(a, C) = 1 + m + |U|+|{(i, j): i ≠ j, j ∈ U, a_(i) ≥ a_(j)}|, accounting for the |U| degree-0 shift derivations e ↦ v_(j) (j ∈ U) as well as off-diagonal maps into shorter or equal uncoupled chains (M_(ij) free for j ∈ U, a_(i) ≥ a_(j); M_(ij) = 0 for j ∈ C, i ≠ j); (2) persistence of the universal degree-+1 prolongation ϕ_(e) ∈ 𝔤₁ across all mixed-parity configurations; and (3) a Jacobi parity obstruction showing that even-length chains a_(i) = 2r ≥ 2 are admissible precisely in U and fail the Jacobi identity on (e, c_(i, r − 1), c_(i, r)) (with c_(i, 0):= v_(i)) if placed in C. All claims are verified by an exact rational Python suite (23 checks on 13 configurations, zero floats, dual-mode invariant); revision history from v1.0.0 and v1.0.1 is recorded in CHANGELOG.md.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| mixed-parity-partial-coupling-tanaka-prolongation-reproduction-1.0.2.zip | 131,340 | `5eb461651a183f9726a377d6f6b14012bf674d4f52ff32407345644b2349b620` | [Zenodo](https://zenodo.org/records/25602244/files/mixed-parity-partial-coupling-tanaka-prolongation-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_mixed-parity-partial-coupling-tanaka-prolongation.pdf](Jung_2026_mixed-parity-partial-coupling-tanaka-prolongation.pdf) | 119,743 | `a5a9380ee615bf637e922532ecb13a2a96d982546d1414de27cf29952566cb6e` | [Zenodo](https://zenodo.org/records/25602244/files/Jung_2026_mixed-parity-partial-coupling-tanaka-prolongation.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_mixed_parity_prolongation_20261215.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mixed_parity_prolongation_20261215.py` (-ISB, -ISBO): `OVERALL: ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25602244](https://doi.org/10.5281/zenodo.25602244) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25548325](https://doi.org/10.5281/zenodo.25548325) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25311163](https://doi.org/10.5281/zenodo.25311163) |

## Cite

```bibtex
@misc{jung25311162,
  author = {Jung, Henry Chan},
  title = {Mixed-Parity and Partial-Coupling Tanaka Prolongation of Multi-Chain Nilpotent Lie Algebras},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25602244}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
