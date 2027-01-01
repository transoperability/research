# Exact Zero-Repeat and Minimum-Repeat Axis Scheduling for Weighted Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25766551](https://doi.org/10.5281/zenodo.25766551) · [All versions: 10.5281/zenodo.25623899](https://doi.org/10.5281/zenodo.25623899) · [Zenodo record](https://zenodo.org/records/25766551)

**Keywords:** quantum routing, fault-tolerant swap network, k-dimensional grid, axis scheduling, crosstalk mitigation, multiset ordering, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, $k$-dimensional grid

## Abstract

Question. Given an arbitrary weighted integer plaquette allocation h = (h₀, …, h_(P − 1)) ∈ ℤ_(≥ 0)^(P) with total hits μ = ∑_(p)h_(p) and any grouping of plaquettes into partner axes α: {0, …, P − 1} → 𝒜, what is the exact minimum number of consecutive same-axis repeats over all valid linear schedules, and when can both consecutive same-axis and consecutive same-plaquette repeats be eliminated simultaneously? One-sentence answer. Writing H_(a) = ∑_(α(p) = a)h_(p) and H_(max) = max_(a ∈ 𝒜)H_(a), the exact minimum number of consecutive same-axis repeats is R_(axis)^(min)(h, α) = max (0, 2H_(max) − μ − 1), attained constructively in time linear in the output length μ after sorting the axes and forming the within-axis streams by the classical heaviest-axis-first even–odd fill whenever 2H_(max) ≤ μ + 1 (with zero same-plaquette repeats as well) and by heaviest-axis alternation with excess tail when 2H_(max) > μ + 1; moreover, axis optimality and plaquette optimality are always simultaneously attainable. Why it is beautiful. Recognized as the axis-notation form of the classical multiset rearrangement criterion, the entire weighted axis-crosstalk feasibility problem collapses to a single division-free integer inequality 2H_(max) ≤ μ + 1 depending only on the heaviest axis load, decoupling physical error/fatigue optimization from temporal crosstalk scheduling whenever 2H_(max) ≤ μ + 1. Exact scope. and Corollary hold unconditionally for every P ≥ 1, every nonempty allocation μ ≥ 1, and every axis partition α. All numerical witnesses and classifications of the eight optimal allocations from Section 3, Table 1 of are certified in exact integer arithmetic with zero floating-point operations.

Open question. Joint error–fatigue–crosstalk Pareto frontier. When an optimal allocation h^(*) from [cited in the paper] violates 2H_(max) ≤ μ + 1, what is the minimum increase in quadratic cost ΔC_(quad) required to restore R_(axis)^(min) = 0? (Since R_(axis)^(min) = 0 requires H_(max) ≤ ⌈μ/2⌉, at least ⌈(2H_(max) − μ − 1)/2⌉ hits must leave the heaviest axis.)

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-zero-repeat-minimum-repeat-axis-reproduction-1.0.2.zip |  | `63f6bd1c9f0983cc60fafd2accc798be515fc1c0fba3003a7cb8c045118ae724` | [Zenodo](https://zenodo.org/records/25766551/files/exact-zero-repeat-minimum-repeat-axis-reproduction-1.0.2.zip?download=1) |
| Jung_2026_exact-zero-repeat-minimum-repeat-axis.pdf |  | `0f5dfb324b88d7fa67eac0b97f76ec4a01cb63916d2c9524730f3d5025c902e5` | [Zenodo](https://zenodo.org/records/25766551/files/Jung_2026_exact-zero-repeat-minimum-repeat-axis.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `out_neg.txt`, `out_norm.txt`, `out_opt.txt`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq11.py` (-ISB, -ISBO): `OQ10 steep_6_4 mu=6 h=(3, 2, 1, 0) Hmax=5 Rmin=3 status=FORCED wit=[0, 2, 1, 0, 1, 0] plaq_rep=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25766551](https://doi.org/10.5281/zenodo.25766551) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25639679](https://doi.org/10.5281/zenodo.25639679) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623900](https://doi.org/10.5281/zenodo.25623900) |

## Cite

```bibtex
@misc{jung25623899,
  author = {Jung, Henry Chan},
  title = {Exact Zero-Repeat and Minimum-Repeat Axis Scheduling for Weighted Lockstep Fault Detours},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25766551}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
