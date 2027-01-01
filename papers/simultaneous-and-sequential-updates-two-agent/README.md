# Simultaneous and sequential updates, two-agent obstructions and a look-ahead family in Kowalski and Sadri's KELPS

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-25 · Preprint · 21 pages

[Version DOI: 10.5281/zenodo.25618320](https://doi.org/10.5281/zenodo.25618320) · [All versions: 10.5281/zenodo.24989610](https://doi.org/10.5281/zenodo.24989610) · [Zenodo record](https://zenodo.org/records/25618320) · [한국어](README_KO.md)

**Keywords:** KELPS, LPS, reactive rules, concurrency, multi-agent systems, answer set programming, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Kowalski and Sadri’s KELPS (Theory and Practice of Logic Programming 16(3), 2016) defines the successor of a state under a set of concurrent events and ends by asking how concurrency behaves when one agent’s external events include another agent’s actions. For two event sets E_(A), E_(B) with additive, state-independent postconditions over any set of fluents, we give the set-algebra argument (Remark) that applying them together agrees with applying E_(A) and then E_(B), from every state, exactly when (Init(E_(A)) ∩ Term(E_(B))) Init(E_(B)) is empty; that the gap between the two successors is that set for every state, so agreement at one state already implies agreement at all; and that all three orders agree exactly when this set and its mirror are empty. The argument is set algebra and does not use the size of the fluent set; the program confirms the two-fluent case on all 256 postcondition profiles. One pair of events gives three different successors of the empty state under the three orders. We state a general projection criterion () showing that when two agents share auxiliary definitions, postconditions and initial state, support their actions solely by their own rules, and have a joint precondition decomposing into the conjunction of their local preconditions, global reactive models correspond bijectively to composable pairs of local ones at every horizon; on a coded two-agent instance satisfying these hypotheses by construction, at a fixed external schedule and horizon two, the global and conjoined local predicates agree on all 16 action-subset schedules (5 of which are models). Two instances show two distinct failures of an explicitly defined independent greedy protocol. For a family H_(D) under the look-ahead architecture HKA of Broda, Sadri and Butler, the argument of Remark gives that, under the conventions of, a window of length k succeeds exactly when k ≥ D, for every D ≥ 2, and the program confirms it on 30 pairs with D = 2, …, 6. For an arbitrary finite collection of m event bundles with additive, state-independent postconditions and no order-dependent preconditions, we prove () that a sequential ordering agrees with the simultaneous update from every state (equivalently, from some state) if and only if backward greedy peeling succeeds—repeatedly placing last a remaining bundle whose pure terminations avoid the set U of simultaneously initiated fluents not yet initiated in the chosen suffix—with an exchange argument showing that every eligible choice is safe; exhaustive checks confirm all 4,096 three-bundle profiles on two fluents (3,952 solvable, 15,000 valid greedy branches) and all 6,561 disjoint-effect four-bundle profiles (6,259 solvable). The general projection for arbitrary frameworks remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_simultaneous-and-sequential-updates-two-agent.pdf](Jung_2026_simultaneous-and-sequential-updates-two-agent.pdf) | 167,553 | `7e20ebc1c99286f76fff82d4e93997d1a0638feeaaa89484889f86969e066e46` | [Zenodo](https://zenodo.org/records/25618320/files/Jung_2026_simultaneous-and-sequential-updates-two-agent.pdf?download=1) |
| simultaneous-and-sequential-updates-two-agent-reproduction-1.0.5.zip | 204,945 | `4be3c22916e6dabe5660619eb9f5dcde229f9f76bcb330f7411b13ffb625505c` | [Zenodo](https://zenodo.org/records/25618320/files/simultaneous-and-sequential-updates-two-agent-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `KelpsMultiAgentHkaFormal.lean`: `'KelpsFormal.hka_subthreshold_fails_D2_to_D6' does not depend on any axioms`
- `verify_kelps_hka_independent.py` (-ISB, -ISBO): `OVERALL PASS              : True`
- `verify_multi_bundle_order.py` (-ISB, -ISBO): `MULTI_BUNDLE_ORDER_PASS 3bundle_2f=3952/4096 branches_3b=15000 2bundle_2f=248/256 4bundle_disjoint_2f=6259/6561 witnesse`
- `verify_v13_kelps_multiagent_hka.py` (-ISB, -ISBO): `OVERALL PASS                  : True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-25 | [10.5281/zenodo.25618320](https://doi.org/10.5281/zenodo.25618320) |
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25614264](https://doi.org/10.5281/zenodo.25614264) |
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25548588](https://doi.org/10.5281/zenodo.25548588) |
| 1.0.2 | 2026-12-16 | [10.5281/zenodo.25267558](https://doi.org/10.5281/zenodo.25267558) |
| 1.0.1 | 2026-12-16 | [10.5281/zenodo.25261282](https://doi.org/10.5281/zenodo.25261282) |

## Cite

```bibtex
@misc{jung24989610,
  author = {Jung, Henry Chan},
  title = {Simultaneous and sequential updates, two-agent obstructions and a look-ahead family in Kowalski and Sadri's KELPS},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25618320}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
