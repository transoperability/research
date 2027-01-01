# Coarse Properties of Finite Groups from Random Multiplication-Table Queries: Root-Count Proof, One-Sided Abelian Testing, and a Two-Phase Isomorphism-Type Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25628679](https://doi.org/10.5281/zenodo.25628679) · [All versions: 10.5281/zenodo.25628678](https://doi.org/10.5281/zenodo.25628678) · [Zenodo record](https://zenodo.org/records/25628679)

**Keywords:** finite groups, random queries, multiplication table, Berge forest, abelian testing, isomorphism type, square roots, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study two questions posed by Balister, Illingworth, Scott, and Tamitegama in Reconstructing Groups (arXiv:2612.23357v1, §6, Problem 25, PDF p. 23): how many uniformly random multiplication-table queries are needed to determine a finite group G of order n up to isomorphism, and to decide whether G is abelian. We contribute five results: (1) a self-contained six-line proof of the known square-root proportion bound | ∈ H: h^2 = g| ≤ (3)/(4)|H| for g ≠ 1 (≤ (1)/(2)|H| if H is abelian), crediting Hart–McVeagh (2020); (2) a greedy linear Berge-forest embedding yielding an Ω(n) lower bound for both one-sided abelian testing and zero-error isomorphism certification; (3) a commutator-pair test with zero error on abelian groups, yielding Θ(n) complexity (tight up to constant factors by Theorems and) for one-sided testing and zero-error certification of abelianness (and ε-testing sample size up to o(1)); (4) an asymptotic O(n√(n) n) zero-error upper bound for isomorphism type (valid for n ≥ e²⁵⁶), built on the two-phase structure of Lemmas 1–2 and Theorem 4 of arXiv:2612.23357v1; and (5) exact multiplication-table agreement examples, including (3)/(4)n^2 agreement for C₄ × C₂ × C_(k) versus D₈ × C_(k) (verified for k = 2, 3 on the tested grid), contextualized with Drápal (2000). We also cite and compare against two earlier unreviewed preprints on Problem 25 (Staggs, Zenodo 10.5281/zenodo.25393713; Little, Zenodo 10.5281/zenodo.25399558), noting explicitly that if their claimed linear upper bounds hold, our is weaker than theirs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| coarse-group-queries-reproduction-1.0.0.zip | 114,883 | `582444e459e3f5e32c1fe623545b02feaafd829ee21af9352e25e4914ead9a42` | [Zenodo](https://zenodo.org/records/25628679/files/coarse-group-queries-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_coarse-group-queries.pdf](Jung_2026_coarse-group-queries.pdf) | 99,536 | `b4f8d80e8ba606053b66b7d89aacc5fde99ff2d4c92bf9616c4d5a1f27f020a6` | [Zenodo](https://zenodo.org/records/25628679/files/Jung_2026_coarse-group-queries.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CoarseGroupQueries.lean`: `'BalisterScott261223357.thm12_sublog_total_queries' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_coarse_group_queries.py` (-ISB, -ISBO): `RESULT ALL PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25628679](https://doi.org/10.5281/zenodo.25628679) |

## Cite

```bibtex
@misc{jung25628678,
  author = {Jung, Henry Chan},
  title = {Coarse Properties of Finite Groups from Random Multiplication-Table Queries: Root-Count Proof, One-Sided Abelian Testing, and a Two-Phase Isomorphism-Type Bound},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628679}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
