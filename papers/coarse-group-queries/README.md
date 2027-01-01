# Coarse Properties of Finite Groups from Random Multiplication-Table Queries: Root-Count Proof, One-Sided Abelian Testing, and a Two-Phase Isomorphism-Type Bound

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25673209](https://doi.org/10.5281/zenodo.25673209) · [All versions: 10.5281/zenodo.25628678](https://doi.org/10.5281/zenodo.25628678) · [Zenodo record](https://zenodo.org/records/25673209)

**Keywords:** finite groups, random queries, multiplication table, Berge forest, abelian testing, isomorphism type, square roots, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study two questions posed by Balister, Illingworth, Scott, and Tamitegama in Reconstructing Groups (arXiv:2612.23357v1, §6, Problem 25, PDF p. 23): how many uniformly random multiplication-table queries are needed to determine a finite group G of order n up to isomorphism, and to decide whether G is abelian. We contribute five results: (1) a self-contained six-line proof of the known square-root proportion bound | ∈ H: h^2 = g| ≤ (3)/(4)|H| for g ≠ 1 (≤ (1)/(2)|H| if H is abelian), crediting Hart–McVeagh (2020); (2) a greedy linear Berge-forest embedding showing that every simple-linear-Berge-forest transcript embeds into both G₁ and G₂ (yielding an Ω(n) lower bound conditional on the labelled-transcript coupling step); (3) a commutator-pair test with zero error on abelian groups, yielding Θ(n) complexity (conditional on the lower-bound coupling of) for one-sided detection of non-abelianness, with m ≥ c(ε)n and c(ε)=(16)/(3)(1/ε) achieving detection probability ≥ 1 − ε − o(1); certifying abelianness with zero error is a different task, not settled here; (4) a self-contained zero-error upper bound for isomorphism type (m ≥ 4nln n for all sufficiently large n) via a union bound over candidate tables, together with the consequence of Lemmas 1–2 of arXiv:2612.23357v1 that o(nlog n) queries suffice with probability 1 − o(1); and (5) exact multiplication-table agreement examples, including a proof of exact (3)/(4)n^2 agreement for C₄ × C₂ × C_(k) versus D₈ × C_(k) for all k ≥ 1 (checked directly for k = 2, 3), contextualized with Drápal (2000). We also cite and compare against two earlier unreviewed preprints on Problem 25 (Staggs, Zenodo 10.5281/zenodo.25393713; Little, Zenodo 10.5281/zenodo.25399558), noting explicitly that if their claimed linear upper bounds hold, our Proposition is weaker than theirs.

Open question. Exact query complexity of zero-error abelian certification. Theorem (in the paper) determines the complexity of one-sided non-abelian detection (Θ(n), conditional on the lower-bound coupling). What is the exact query complexity of zero-error certification that an unknown group is abelian—Θ(n) or Θ(nlog n)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| coarse-group-queries-reproduction-1.0.2.zip |  | `cc6a0a94bd0d33a2bde14560bdd1d0970498fbe94543d274b33af54061d579ef` | [Zenodo](https://zenodo.org/records/25673209/files/coarse-group-queries-reproduction-1.0.2.zip?download=1) |
| Jung_2026_coarse-group-queries.pdf |  | `80be7d7d1d6e4840e6965590f98e805e8635f72e8eae031395ab20e23698dfbd` | [Zenodo](https://zenodo.org/records/25673209/files/Jung_2026_coarse-group-queries.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `CoarseGroupQueries.lean`: `'BalisterScott261223357.thm12_sublog_total_queries' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `check_independent_coarse_group_queries.py` (-ISB, -ISBO): `RESULT ALL PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673209](https://doi.org/10.5281/zenodo.25673209) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25663915](https://doi.org/10.5281/zenodo.25663915) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25628679](https://doi.org/10.5281/zenodo.25628679) |

## Cite

```bibtex
@misc{jung25628678,
  author = {Jung, Henry Chan},
  title = {Coarse Properties of Finite Groups from Random Multiplication-Table Queries: Root-Count Proof, One-Sided Abelian Testing, and a Two-Phase Isomorphism-Type Bound},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673209}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
