# Two-Cycle Barbell Graphs Always Admit Nonempty Strict Cores under Average Equal Treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-17 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25313925](https://doi.org/10.5281/zenodo.25313925) · [All versions: 10.5281/zenodo.25313924](https://doi.org/10.5281/zenodo.25313924) · [Zenodo record](https://zenodo.org/records/25313925)

**Keywords:** altruistic hedonic games, strict core, average equal treatment, barbell graphs, friendship graphs, barbell graph, strict core non-emptiness, bridge edge, friendship graph, altruistic hedonic game, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under the average equal-treatment altruistic hedonic game (avg-EQ) on friendship graphs, pure cycles C_(m) have an empty strict core if and only if m ∈ {9, 10} and an empty ordinary core if and only if m = 10, while single-pendant cycles C_(m) + e_(pend) always admit nonempty strict cores. We prove that joining any two cycles C_(p) and C_(q) (3 ≤ p ≤ q) by a single bridge edge u₀v₀ yields a barbell graph G_(p, q) = C_(p) − C_(q) (N = p + q vertices) that admits a nonempty strict core in avg-EQ for every pair p, q ≥ 3, including C₉ − C₉, C₉ − C₁₀, and C₁₀ − C₁₀. For p = 3, q ∈ {3, 4}, {V(C₃), V(C_(q))} is in the strict core; for p = 3, q ≥ 5, the 4-vertex paw B_(paw) = V(C₃) ∪ {v₀} seals the bridge; for p = 4, q ≥ 4, V(C₄) paired with a rotated cycle-block decomposition Γ_(q)^(rot) of C_(q) is stable; and for all p, q ≥ 5, the 4-vertex claw B₀ = {u₀, u₁, u_(p − 1), v₀} ≅ K_(1, 3) seals both cycles against every intersecting coalition, reducing stability to disjoint path decompositions of P_(p − 3) and P_(q − 1). Exhaustive checks over all 2^(N) − 1 coalitions for all 25 barbell graphs with p + q ≤ 14 and structural verification for all 105 pairs with 3 ≤ p ≤ q ≤ 16 confirm the theorem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-cycle-barbell-graphs-always-admit-reproduction-1.0.0.zip | 111,080 | `82abea467e5259a0cc9398c577569f1fbd51b448a51495b44d4b7c5fbebb64c1` | [Zenodo](https://zenodo.org/records/25313925/files/two-cycle-barbell-graphs-always-admit-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_two-cycle-barbell-graphs-always-admit.pdf](Jung_2026_two-cycle-barbell-graphs-always-admit.pdf) | 101,124 | `eab256810e55446a7520d52b31e0a1b15d25e71615565433ac0cb44113edd59e` | [Zenodo](https://zenodo.org/records/25313925/files/Jung_2026_two-cycle-barbell-graphs-always-admit.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_barbell_cycles_avg_eq.py` (-ISB, -ISBO): `BARBELL_CYCLES_AVG_EQ_PASS exhaustive=25 canonical_3_to_16=105 alg_checks=220 negative_controls=2/2`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313925](https://doi.org/10.5281/zenodo.25313925) |

## Cite

```bibtex
@misc{jung25313924,
  author = {Jung, Henry Chan},
  title = {Two-Cycle Barbell Graphs Always Admit Nonempty Strict Cores under Average Equal Treatment},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25313925}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
