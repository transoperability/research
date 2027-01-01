# Proportional Cake Cutting with Linearly Many Queries, Except with Probability exp(-n^(1-ε))

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25679342](https://doi.org/10.5281/zenodo.25679342) · [All versions: 10.5281/zenodo.25671183](https://doi.org/10.5281/zenodo.25671183) · [Zenodo record](https://zenodo.org/records/25679342)

**Keywords:** cake cutting, proportional division, burnt cake, chores, Robertson-Webb model, linear query complexity, high probability, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For every ε ∈ (0, 1), we show that there exist constants c_(ε) and n_(ε) such that, for both goods (cake) and chores (burnt cake), there is a randomized Robertson–Webb protocol that terminates on every execution, returns a complete proportional division with O_(ε)(n) intervals, makes O_(ε)(n) queries in expectation, and, for every n ≥ n_(ε) and every valuation profile, makes at most c_(ε)n queries except with probability at most exp (−n^(1 − ε)). Fixing any ε ∈ (0, 1) yields a single constant c_(ε) that serves every fixed failure probability δ ∈ (0, 1) for all sufficiently large n, answering Open Question 1 in Section 8 of Shah (arXiv:2612.40953v1, 24 December 2026) affirmatively for both problems. The construction strengthens an inductive high-probability guarantee H(a) (failure probability at most 2^(−max {1, ck^(a)}) at linear cost) by using larger cells of size ⌈k^(β)⌉, realizing each cell via copy splitting with the available protocol inside the cell, and bootstrapping the exponent via a ↦ 1/(1 + (1 − a)(2 − a)). Starting from Shah’s linear-expected protocol (a = 0), this sequence runs 1/3, 9/19,361/651, … with limit 1; a single step (1/3) already answers the question. The constants inherited from Shah’s construction are enormous (for example, γ = 2⁻⁴¹ in the round construction) and no attempt is made to optimize them. The proof is by hand, with no formal theorem-prover verification, and rests directly on the lemmas of Shah’s v1 preprint, which is two days old at the time of writing. Two accompanying standard-library Python scripts check exact division mechanics on small test constants and verify numerical inequalities used in the proof; they do not demonstrate linear growth of query counts or the asymptotic failure probability.

Open question. Exponential concentration. Is exp (−Ω(n)) possible with at most cn queries and an always-correct protocol? In Theorem (in the paper), c_(ε) grows without bound as ε → 0.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| proportional-cake-cutting-linearly-many-queries-reproduction-1.0.1.zip |  | `64f3af2b5ef20de54391e259ef97d57eae34a52634b385c2d0fbfedadadfa8a4` | [Zenodo](https://zenodo.org/records/25679342/files/proportional-cake-cutting-linearly-many-queries-reproduction-1.0.1.zip?download=1) |
| Jung_2026_proportional-cake-cutting-linearly-many-queries.pdf |  | `b3d28cd7ed9f95da8f85f2105279ca64c45f27bd0996decd74a7e56037a25b6c` | [Zenodo](https://zenodo.org/records/25679342/files/Jung_2026_proportional-cake-cutting-linearly-many-queries.pdf?download=1) |

## Machine check before release

- `check_bounds.py` (-ISB, -ISBO): `quantile sandwich with ties: 32471 thresholds, 0 violations`
- `divide_exact.py` (-ISB, -ISBO): `negative control: false entitlement rejected`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25679342](https://doi.org/10.5281/zenodo.25679342) |
| 1.0.0 | 2026-12-27 | [10.5281/zenodo.25671184](https://doi.org/10.5281/zenodo.25671184) |

## Cite

```bibtex
@misc{jung25671183,
  author = {Jung, Henry Chan},
  title = {Proportional Cake Cutting with Linearly Many Queries, Except with Probability exp(-n^(1-ε))},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25679342}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
