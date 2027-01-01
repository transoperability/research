# Direct Minimal-Transfer Routing and Bounce Elimination in Multi-Level Laminar Fault Detours

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-30 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25769966](https://doi.org/10.5281/zenodo.25769966) · [All versions: 10.5281/zenodo.25624316](https://doi.org/10.5281/zenodo.25624316) · [Zenodo record](https://zenodo.org/records/25769966)

**Keywords:** lockstep fault detours, minimal transfer, bounce elimination, laminar hierarchy, discrete convexity, greedy prefix invariant, L1 transport lower bound, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Bottom-up dominant-chain migration computes the exact optimal fault-detour allocation h^(*) for any multi-level laminar repeat budget R = (R₁, …, R_(L)) under separable integer-convex cost, yet it can perform redundant bounce transfers by temporarily moving hits into intermediate rings D_(r) = S_(r) S_(r + 1) and subsequently evicting them. We eliminate all bounce transfers via direct minimal-transfer routing. Decomposing 𝒫 into the disjoint chain rings D₀, D₁, …, D_(m), we prove by a greedy-prefix invariant that—under exact-reverse deterministic tie-breaking, placing by (Δ_(p)(h_(p)), p) and removing by (Δ_(p)(h_(p) − 1), p) in descending order—every ring moves weakly monotonically between the unconstrained optimum h⁽⁰⁾ and the bottom-up optimum h^(*) (zero intra-ring churning). Pairing excess donor units directly with deficit receiver units achieves the exact ℓ₁ transport lower bound M_direct = (1)/(2)|h^* - h^(0)|_1 = (1)/(2)∑_r=0^m |H_D_r(h^*) - H_D_r(h^(0))| while preserving exact cost optimality. We further prove the exact gross-flow bounce decomposition B = ∑_r=0^m min(in_r, out_r), showing that B = 0 if and only if every ring is purely donating or purely receiving. Pure-integer dual-mode verification with exhaustive optimality checking across seven L ∈ {2, 3} instances (including a tie-breaking counterexample where smallest-index donor removal breaks monotonicity) eliminates 9 of 28 bottom-up moves (32.1% overall, and 4 of 8 moves—50%—on l3_bounce_8_5_R000) with zero optimality loss.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| direct-minimal-transfer-routing-bounce-elimination-reproduction-1.0.2.zip |  | `f419fcc8b8477bb0fffa42c9a1ce9732e5cc91ea982c49dfb4b4bf3bcce929a4` | [Zenodo](https://zenodo.org/records/25769966/files/direct-minimal-transfer-routing-bounce-elimination-reproduction-1.0.2.zip?download=1) |
| Jung_2026_direct-minimal-transfer-routing-bounce-elimination.pdf |  | `321725201c3c70a149899f71cacdfbd2753c8c0b359375be1f72aad5a3ebf17b` | [Zenodo](https://zenodo.org/records/25769966/files/Jung_2026_direct-minimal-transfer-routing-bounce-elimination.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq16.py` (-ISB, -ISBO): `SUMMARY PASSED=7 FAILED=0 TOTAL_BU=28 TOTAL_DIRECT=19 TOTAL_BOUNCE=9`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25769966](https://doi.org/10.5281/zenodo.25769966) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25642122](https://doi.org/10.5281/zenodo.25642122) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624317](https://doi.org/10.5281/zenodo.25624317) |

## Cite

```bibtex
@misc{jung25624316,
  author = {Jung, Henry Chan},
  title = {Direct Minimal-Transfer Routing and Bounce Elimination in Multi-Level Laminar Fault Detours},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25769966}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
