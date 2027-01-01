# Exact Multi-Level Laminar Pareto Frontier for Weighted Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25673952](https://doi.org/10.5281/zenodo.25673952) · [All versions: 10.5281/zenodo.25624015](https://doi.org/10.5281/zenodo.25624015) · [Zenodo record](https://zenodo.org/records/25673952)

**Keywords:** lockstep fault detours, laminar hierarchy, Pareto frontier, discrete convexity, polymatroid, axis repeats, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When simultaneous consecutive-repeat budgets R = (R₁, …, R_(L)) ∈ ℤ_(≥ 0)^(L) are imposed across an L-level laminar refinement tree of crosstalk axes, the resulting constraints appear to form a multi-level coupling. We first characterize exact feasibility: the constrained problem is feasible if and only if no level has the trivial partition Π_(ℓ) = {𝒫} with cap U_(ℓ):= ⌊(μ + R_(ℓ) + 1)/2⌋ < μ. On every feasible instance, under any separable integer-convex cost C(h) = ∑_(p)f_(p)(h_(p)) with ∑_(p)h_(p) = μ, the problem collapses to a single strictly nested chain of violating blocks S₁ ⊃ S₂ ⊃ … ⊃ S_(m). Tightening the strongest block caps top-down (W_(r) = min_(s ≤ r)U(S_(s))) and executing greedy backward-to-forward hit migration strictly bottom-up (from the deepest block S_(m) up to the coarsest block S₁) produces an exact global minimizer C^(*)(R) while guaranteeing automatic feasibility at every non-chain block across all L levels. Pure-integer dual-mode verification across five L ∈ {2, 3} laminar hierarchies (506 integer compositions, 28 exact budget-vector checks, and the full 35-point grid of) plus 3 exact infeasibility checks confirms zero discrepancy against exhaustive enumeration.

Open question. Non-laminar crosstalk hypergraphs. When plaquettes belong to overlapping crosstalk constraints that violate laminarity, Lemma (in the paper) no longer forces all violating blocks onto a single chain. Characterizing the exact integrality gap of the Lagrangian relaxation for overlapping two-level hypergraphs remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-multi-level-laminar-pareto-frontier.pdf |  | `13f38bfc546e8482fd5fbf2613652abde5eb94b149683b5beadbca75825e78d8` | [Zenodo](https://zenodo.org/records/25673952/files/Jung_2026_exact-multi-level-laminar-pareto-frontier.pdf?download=1) |
| exact-multi-level-laminar-pareto-frontier-reproduction-1.0.2.zip |  | `099991a87a967e2ee945461703c51ee7d6f82da44b8e46e94b896117020e32e8` | [Zenodo](https://zenodo.org/records/25673952/files/exact-multi-level-laminar-pareto-frontier-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq15.py` (-ISB, -ISBO): `SUMMARY PASSED=5 FAILED=0 COMPOSITIONS=506 BUDGET_CHECKS=28 GRID_CHECKS=35 INFEAS_CHECKS=3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673952](https://doi.org/10.5281/zenodo.25673952) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25659510](https://doi.org/10.5281/zenodo.25659510) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624016](https://doi.org/10.5281/zenodo.25624016) |

## Cite

```bibtex
@misc{jung25624015,
  author = {Jung, Henry Chan},
  title = {Exact Multi-Level Laminar Pareto Frontier for Weighted Lockstep Fault Detours},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673952}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
