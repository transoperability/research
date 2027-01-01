# Coupled-Dinkelbach Regret, Integrality Gaps, and Cascade Reversal in Recalibrated Routing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2027-01-01 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25857900](https://doi.org/10.5281/zenodo.25857900) · [All versions: 10.5281/zenodo.25848580](https://doi.org/10.5281/zenodo.25848580) · [Zenodo record](https://zenodo.org/records/25857900)

**Keywords:** LLM judge routing, F-beta optimization, Dinkelbach algorithm, randomized routing, Boolean cascades, recalibration, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Vu, Lei, Zhao, Luo, and Huang (arXiv:2612.49041v1, December 30, 2026) introduce RECAL-ROUTE, a budget-constrained LLM-judge routing framework optimizing F_(β) via context partitioning, cross-fitted score estimation, coupled Dinkelbach threshold-routing iterations (Algorithm 1), and full-data threshold refitting (Step 6). We establish four exact structural theorems clarifying the boundary between Algorithm 1 and its theoretical guarantees. First, under score misspecification with zero estimation error and Bayes-optimal decisions on the true and working scores coinciding (with zero probability mass at the threshold), Algorithm 1’s coupled update t = ϕ/(1 + β²) locks in a suboptimal plan in the Step 5 iteration from ϕ = 0 (and at the root of the coupled threshold surplus), which the Step 6 full-data refit under the locked plan does not repair, incurring permanent regret V_(A)^(⋆) − V_(B)^(⋆) = 6/19 ≈ 0.3158 at the population level; even with perfectly calibrated scores, it enters a 2-cycle ϕ ∈ {2/3, 4/5} on a 4-item sample whose label pattern occurs with probability 7371/40000 ≈ 18.43% conditional on the fixed scores. Replacing binary labels Y_(i) by p̂_(ia) (the classical plug-in Dinkelbach construction) restores monotone convergence strictly for the plug-in/empirical surrogate objective, leaving a generalization gap to true population F_(β) that is O(n^(−1/2)) only under additional margin and complexity conditions and can remain constant under misspecification. Second, under an expected-budget constraint 𝔼[cost] ≤ B, relaxing deterministic routing to randomized routing yields a basic feasible solution with at most one fractional cell and achieves F₁^(rand) = 18/19 (as a ratio of expectations) versus F₁^(det) = 0 on a top-bin concentrated weak-judge baseline under ρ ≤ 1/K (or finite gap F_(rand) − F_(weak) when F_(weak) > 0). Third, beyond classical Smith-ratio cost ordering, post-hoc recalibration induces pure-binary informational order reversal: on an explicit joint law, the cheaper cascade (7/4 < 9/4) yields strictly lower recalibrated F₁ (3/5 < 9/10) and efficiency per unit cost (12/35 < 2/5). Fourth, as an algebraic consequence of the regret identity V_(π)^(⋆) − F_(β)(d) = L_(π)(d)/(𝔼[d] + β²ρ), under- vs. over-prediction regret obeys an exact denominator ratio bounded by (1 + β²ρ)/(β²ρ). The exact rational arithmetic cores are checked by standalone Python and ISO C99 verifiers; the accompanying pure-Init Lean 4 file formalizes arithmetic fragments of those cores, not the full theorems.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_coupled-dinkelbach-regret-integrality-gaps-cascade.pdf](Jung_2026_coupled-dinkelbach-regret-integrality-gaps-cascade.pdf) | 138,106 | `196c7a93df9ab5865f5f61c2f29e624e59b35840c574ece587b7bfcfbbe79152` | [Zenodo](https://zenodo.org/records/25857900/files/Jung_2026_coupled-dinkelbach-regret-integrality-gaps-cascade.pdf?download=1) |
| coupled-dinkelbach-regret-integrality-gaps-cascade-reproduction-1.0.3.zip | 164,110 | `b17fa2dc2c9d58a3074d313c075c2029286d6aa754e19808c8d2bde1f6d4cd74` | [Zenodo](https://zenodo.org/records/25857900/files/coupled-dinkelbach-regret-integrality-gaps-cascade-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verify_vu_lei_2612_49041_recal_route.c`, `verify_vu_lei_2612_49041_recal_route.py`, `vu_lei_2612_49041_recal_route_formal.lean`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_vu_lei_2612_49041_recal_route.c` (-O0, -O3): `ALL_CHECKS_PASSED_RECAL_ROUTE`
- `vu_lei_2612_49041_recal_route_formal.lean`: `'VuLeiZhaoLuoHuang261249041.thm_22_tighter_denominator_bound_dominance' depends on axioms: [propext, Quot.sound]`
- `verify_vu_lei_2612_49041_recal_route.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED_RECAL_ROUTE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2027-01-01 | [10.5281/zenodo.25857900](https://doi.org/10.5281/zenodo.25857900) |
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25855886](https://doi.org/10.5281/zenodo.25855886) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25853594](https://doi.org/10.5281/zenodo.25853594) |
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25848581](https://doi.org/10.5281/zenodo.25848581) |

## Cite

```bibtex
@misc{jung25848580,
  author = {Jung, Henry Chan},
  title = {Coupled-Dinkelbach Regret, Integrality Gaps, and Cascade Reversal in Recalibrated Routing},
  year = {2027},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25857900}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
