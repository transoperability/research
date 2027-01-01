# What Linear Trade-Off Weights Cannot Select: Exact Separations for Plural Preferences

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-26 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25657123](https://doi.org/10.5281/zenodo.25657123) · [All versions: 10.5281/zenodo.25526271](https://doi.org/10.5281/zenodo.25526271) · [Zenodo record](https://zenodo.org/records/25657123)

**Keywords:** pluralistic alignment, linear scalarisation, Pareto optimality, Condorcet cycle, total variation, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Sorensen et al. (ICML 2024) decompose pluralistic alignment into three modes (Overton, steerable, and distributional pluralism) and three benchmark regimes (multi-objective, trade-off steerable, and jury-pluralistic). We present four self-contained, exact rational separation theorems that isolate concrete algebraic boundaries between these regimes. (1) On three options, the 27 score vectors in {0, 1, 2}³ quotient to the 13 canonical weak orders (ordered Bell number a(3) = 13), partitioning by violated Condorcet-cycle pairs as 3/9/1: every scalar weak order violates at least 1/3 of pairwise comparisons, whereas a group-conditioned vector reward retaining the three cycle-generating group orders A ≻ B ≻ C, B ≻ C ≻ A, C ≻ A ≻ B violates 0/3. (2) While it is a classical fact of multi-objective optimisation that nonnegative linear scalarisation misses unsupported Pareto points, we exhibit an explicit two-juror instance with three Pareto-optimal (nondominated) responses (9/10, 1/10), (2/5, 2/5), and (1/10, 9/10) where every nonnegative linear weighting misses the balanced option by at least (1)/(10)(w_1+w_2), whereas harmonic-mean welfare (the Atkinson ε = 2 equally-distributed-equivalent for two equal-weight jurors) selects it uniquely by margin 11/50 (and every Atkinson EDE with ε > 1/2 selects it uniquely, with exact tie at ε = 1/2) and max-min welfare selects it uniquely by margin 3/10. (3) In total variation distance, a uniform response set U₃ = (1/3, 1/3, 1/3) and a collapsed single mode δ₁ = (1, 0, 0) do not dominate one another: U₃ beats δ₁ by 31/60 on a balanced population (2/5, 7/20, 1/4) but trails δ₁ by 4/15 on a skewed population (4/5, 1/10, 1/10). (4) For any single scalar policy π ∈ ℚ, the exact continuous minimax identity max_c |π - p_c| = (1)/(2)(p_max-p_min) + |π - π^*| holds globally, and conditioning on a group attribute beats the best single policy in expected regret (worst case over the true group, misclassification to the opposing extreme) if and only if the misclassification rate satisfies η < 1/2. All finite witnesses and exhaustive weak-order enumerations are verified in exact rational arithmetic with zero floating-point operations and zero assert statements.

Open question. For an arbitrary finite set of G ≥ 3 groups and a fixed Atkinson inequality-aversion parameter ε > 0, what is the tightest worst-case loss ratio between optimal nonnegative linear scalarisation and the optimal Atkinson-ε policy across all Pareto frontiers with minimum component utility bounded away from zero? Start here. For the witness of Theorem (in the paper), the Atkinson threshold is exact: EDE_(ε)(y₂) = 2/5 for all ε, while EDE_(ε)(y₁) = EDE_(ε)(y₃) is the power mean M_(1 − ε)(9/10, 1/10), strictly decreasing in ε and equal to 2/5 at ε = 1/2, since …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| what-linear-trade-off-weights-cannot-reproduction-1.0.4.zip |  | `5a8b31fb181d2f8c0aea45a5137f40495b5ffa1c6c4192893a1f441069899ea4` | [Zenodo](https://zenodo.org/records/25657123/files/what-linear-trade-off-weights-cannot-reproduction-1.0.4.zip?download=1) |
| Jung_2026_what-linear-trade-off-weights-cannot.pdf |  | `b95b7e0a5b5238ebc0f9790bf9d1df926b705f18b48cc2767aec7b7101e11b61` | [Zenodo](https://zenodo.org/records/25657123/files/Jung_2026_what-linear-trade-off-weights-cannot.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_plural_separations.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_plural_separations.py` (-ISB, -ISBO): `PLURAL_SEPARATIONS_PASS checks=4/4 preorders=13 hist=3:9:1 min_viol=1/3 lin_gap>=1/10_at_w1+w2=1 harm_margin=11/50 maxmi`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25657123](https://doi.org/10.5281/zenodo.25657123) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25621851](https://doi.org/10.5281/zenodo.25621851) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25615598](https://doi.org/10.5281/zenodo.25615598) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25547218](https://doi.org/10.5281/zenodo.25547218) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25526272](https://doi.org/10.5281/zenodo.25526272) |

## Cite

```bibtex
@misc{jung25526271,
  author = {Jung, Henry Chan},
  title = {What Linear Trade-Off Weights Cannot Select: Exact Separations for Plural Preferences},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25657123}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
