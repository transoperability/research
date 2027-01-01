# Exact Multi-Level Laminar Pareto Frontier for Weighted Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25624016](https://doi.org/10.5281/zenodo.25624016) · [All versions: 10.5281/zenodo.25624015](https://doi.org/10.5281/zenodo.25624015) · [Zenodo record](https://zenodo.org/records/25624016)

**Keywords:** lockstep fault detours, laminar hierarchy, Pareto frontier, discrete convexity, polymatroid, axis repeats, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When simultaneous consecutive-repeat budgets R = (R₁, …, R_(L)) ∈ ℤ_(≥ 0)^(L) are imposed across an L-level laminar refinement tree of crosstalk axes, the resulting constraints appear to form a multi-level coupling. We show that under any separable integer-convex cost C(h) = ∑_(p)f_(p)(h_(p)) with ∑_(p)h_(p) = μ, the problem collapses to a single nested chain of violating nodes S₁ ⊃ S₂ ⊃ … ⊃ S_(m). Tightening the level caps top-down (W_(r) = min_(s ≤ r)U_(s)) and executing greedy backward-to-forward hit migration strictly bottom-up (from the deepest node S_(m) up to the coarsest node S₁) produces an exact global minimizer C^(*)(R) while guaranteeing automatic feasibility at every non-chain node across all L levels. Pure-integer dual-mode verification across five L ∈ {2, 3} laminar hierarchies (506 integer compositions, 28 exact budget-vector checks) confirms zero discrepancy against exhaustive enumeration.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-multi-level-laminar-pareto-frontier.pdf](Jung_2026_exact-multi-level-laminar-pareto-frontier.pdf) | 121,816 | `8bb6531da261ae2b183fbe351c32e7dabb40d1b9314e0a4c8eb3de406eca5a0d` | [Zenodo](https://zenodo.org/records/25624016/files/Jung_2026_exact-multi-level-laminar-pareto-frontier.pdf?download=1) |
| exact-multi-level-laminar-pareto-frontier-reproduction-1.0.0.zip | 127,442 | `dc299d4b46144765899249f13ae73879e2aee7794e3fdd15d14e4a9116d95613` | [Zenodo](https://zenodo.org/records/25624016/files/exact-multi-level-laminar-pareto-frontier-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq15.py` (-ISB, -ISBO): `SUMMARY PASSED=5 FAILED=0 COMPOSITIONS=506 BUDGET_CHECKS=28`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624016](https://doi.org/10.5281/zenodo.25624016) |

## Cite

```bibtex
@misc{jung25624015,
  author = {Jung, Henry Chan},
  title = {Exact Multi-Level Laminar Pareto Frontier for Weighted Lockstep Fault Detours},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25624016}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
