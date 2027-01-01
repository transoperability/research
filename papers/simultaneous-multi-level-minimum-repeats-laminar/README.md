# Simultaneous Multi-Level Minimum Repeats in Laminar Hierarchical Lockstep Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-22 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25495806](https://doi.org/10.5281/zenodo.25495806) · [All versions: 10.5281/zenodo.25405163](https://doi.org/10.5281/zenodo.25405163) · [Zenodo record](https://zenodo.org/records/25495806)

**Keywords:** quantum routing, fault-tolerant swap network, hierarchical scheduling, laminar partition, axis crosstalk, module crosstalk, multiset ordering, exact integer arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Question. When plaquettes in a weighted lockstep fault detour are grouped into a nested hardware hierarchy—such as plaquette → axis → module → rack, modeled by any refinement chain of partitions Π₁ ≼ Π₂ ≼ … ≼ Π_(L)—can a single schedule simultaneously minimize consecutive repeats at every level of the hierarchy without trade-offs? One-sentence answer. Yes: for every depth L ≥ 1, every refinement chain Π₁ ≼ … ≼ Π_(L), and every nonempty integer allocation h, a single recursive top-down greedy schedule S^(*) simultaneously attains all L individual global lower bounds R_(ℓ)(S^(*)) = max (0, 2H_(max)^((ℓ)) − μ − 1) for every ℓ ∈ {1, …, L}. Why it is beautiful. Whenever a block C at any inner level ℓ < L comes within one hit of violating its repeat invariant (2r(C) ≥ L_(rem) + R_(other) with R_(other) ≥ 1), it strictly dominates half of the remaining top-block load (2r(C) > L_(rem)), forcing every ancestor of C to be the unique heaviest sibling so top-down greedy selection cannot miss it. Exact scope. generalizes the two-level double-minimum theorem of to arbitrary laminar refinement depth L ≥ 1 and resolves Open Question 2 of. All 16 verification instances (including L = 3 and L = 4 nested chains and the three forced optima of) are certified against exact multi-level lexicographic dynamic programming in pure integer arithmetic with zero floating-point operations.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| simultaneous-multi-level-minimum-repeats-laminar-reproduction-1.0.1.zip | 128,691 | `2db39b28ca2ce395a6fd1097906dbc1f1f1bef64aacea47b1bae0f928dedf903` | [Zenodo](https://zenodo.org/records/25495806/files/simultaneous-multi-level-minimum-repeats-laminar-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_simultaneous-multi-level-minimum-repeats-laminar.pdf](Jung_2026_simultaneous-multi-level-minimum-repeats-laminar.pdf) | 122,358 | `29bc52643e009c2643440235e586b59e655119191d9248437ec61dbc15e19319` | [Zenodo](https://zenodo.org/records/25495806/files/Jung_2026_simultaneous-multi-level-minimum-repeats-laminar.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq13.py` (-ISB, -ISBO): `SUMMARY PASSED=16 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25495806](https://doi.org/10.5281/zenodo.25495806) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405164](https://doi.org/10.5281/zenodo.25405164) |

## Cite

```bibtex
@misc{jung25405163,
  author = {Jung, Henry Chan},
  title = {Simultaneous Multi-Level Minimum Repeats in Laminar Hierarchical Lockstep Fault Detours},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25495806}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
