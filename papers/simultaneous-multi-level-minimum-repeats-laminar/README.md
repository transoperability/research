# Simultaneous Multi-Level Minimum Repeats in Laminar Hierarchical Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-29 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25724957](https://doi.org/10.5281/zenodo.25724957) · [All versions: 10.5281/zenodo.25405163](https://doi.org/10.5281/zenodo.25405163) · [Zenodo record](https://zenodo.org/records/25724957)

**Keywords:** hierarchical scheduling, laminar partition, fault-tolerant swap network, quantum routing, axis crosstalk, module crosstalk, multiset ordering, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Question. When plaquettes in a weighted lockstep fault detour are grouped into a nested hardware hierarchy—such as plaquette → axis → module → rack, modeled by any refinement chain of partitions Π₁ ≼ Π₂ ≼ … ≼ Π_(L)—can a single schedule simultaneously minimize consecutive repeats at every level of the hierarchy without trade-offs? One-sentence answer. Yes: for every depth L ≥ 1, every refinement chain Π₁ ≼ … ≼ Π_(L), and every nonempty integer allocation h, a single recursive schedule S^(*) (top-down greedy inside the forced top block, even–odd fill otherwise) simultaneously attains all L individual global lower bounds R_(ℓ)(S^(*)) = max (0, 2H_(max)^((ℓ)) − μ − 1) for every ℓ ∈ {1, …, L}. Why it works. Whenever a block C at any inner level ℓ < L comes within one hit of violating its repeat invariant (2r(C) ≥ L_(rem) + R_(other) with R_(other) ≥ 1), it strictly dominates half of the remaining top-block load (2r(C) > L_(rem)), forcing every ancestor of C to be the unique heaviest block at its level inside M^(*) so top-down greedy selection cannot miss it. Scope and verification. generalizes the two-level double-minimum theorem of to arbitrary laminar refinement depth L ≥ 1. For crossing 2 × 2 partitions with zero individual bounds, Proposition characterizes exactly when (0, 0) is achievable and proves the Pareto frontier is {(0, 1), (1, 0)} otherwise. All 16 laminar verification instances (including L = 3 and L = 4 nested chains and the three forced optima from) are certified against exact multi-level lexicographic dynamic programming in pure integer arithmetic with zero floating-point operations, plus an exhaustive check of the crossing 2 × 2 counterexample (62 reachable pairs).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| simultaneous-multi-level-minimum-repeats-laminar-reproduction-1.0.3.zip |  | `d5a1c324708ca68a6e86cdab1051970a0bf64af6bb9f49093a5c5719d65eb1a4` | [Zenodo](https://zenodo.org/records/25724957/files/simultaneous-multi-level-minimum-repeats-laminar-reproduction-1.0.3.zip?download=1) |
| Jung_2026_simultaneous-multi-level-minimum-repeats-laminar.pdf |  | `b209b7bff0cef30b044a74be0d2a1dd662dc4a10c6ea635cecb978ff6ff59ba5` | [Zenodo](https://zenodo.org/records/25724957/files/Jung_2026_simultaneous-multi-level-minimum-repeats-laminar.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_laminar_minimum_repeats.py` (-ISB, -ISBO): `SUMMARY PASSED=17 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25724957](https://doi.org/10.5281/zenodo.25724957) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25678233](https://doi.org/10.5281/zenodo.25678233) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25495806](https://doi.org/10.5281/zenodo.25495806) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405164](https://doi.org/10.5281/zenodo.25405164) |

## Cite

```bibtex
@misc{jung25405163,
  author = {Jung, Henry Chan},
  title = {Simultaneous Multi-Level Minimum Repeats in Laminar Hierarchical Lockstep Fault Detours},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25724957}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
