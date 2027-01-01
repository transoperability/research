# Single-Pendant Cycles Always Admit Nonempty Strict Cores under Average Equal Treatment

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-18 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25383519](https://doi.org/10.5281/zenodo.25383519) · [All versions: 10.5281/zenodo.25313561](https://doi.org/10.5281/zenodo.25313561) · [Zenodo record](https://zenodo.org/records/25383519)

**Keywords:** altruistic hedonic games, strict core, average equal treatment, pendant cycles, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under the average equal-treatment altruistic hedonic game (avg-EQ) on friendship graphs, pure cycles C_(m) have an empty strict core if and only if m ∈ {9, 10} and an empty ordinary core if and only if m = 10; moreover, adding an isolated dummy vertex to C₁₀ (C₁₀ ⊔ K₁) preserves strict-core emptiness on all arc-partitions. We prove that attaching a single pendant edge (C_(m) + e_(pend), N = m + 1 vertices) eliminates this obstruction for every m ≥ 3: every single-pendant cycle admits a nonempty strict core in avg-EQ. For m ∈ {3, 4}, {V(C_(m)), {m}} is in the strict core; for all m ≥ 5, the 4-vertex claw B₀ = {0, 1, m − 1, m} ≅ K_(1, 3) centered at the attachment vertex 0 is algebraically sealed against every intersecting coalition, reducing stability to a remaining path P_(m − 3) partitioned into 4-vertex blocks with at most boundary singletons or a terminal P₂/P₃ block. Exhaustive checks over all 2^(N) − 1 coalitions for m = 3, …, 14 and all partitions for m ∈ {3, 4, 9} confirm the theorem.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| single-pendant-cycles-always-admit-nonempty-reproduction-1.0.1.zip | 99,931 | `2e9639fc352d095f8cf4d40bde5d18d73638f883f5a62fed3c6a84e6567c765a` | [Zenodo](https://zenodo.org/records/25383519/files/single-pendant-cycles-always-admit-nonempty-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_single-pendant-cycles-always-admit-nonempty.pdf](Jung_2026_single-pendant-cycles-always-admit-nonempty.pdf) | 91,213 | `2c168f597a98dbcaf2d1dea42c6ce50ff978f83a52577ae5289eb494c05ef4c0` | [Zenodo](https://zenodo.org/records/25383519/files/Jung_2026_single-pendant-cycles-always-admit-nonempty.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_pendant_cycles_avg_eq.py` (-ISB, -ISBO): `PENDANT_CYCLE_AVG_EQ_PASS exhaustive_sc=(2,2,4) canonical_m=3..14 alg_checks=407 counterchecks=3/3`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-18 | [10.5281/zenodo.25383519](https://doi.org/10.5281/zenodo.25383519) |
| 1.0.0 | 2026-12-17 | [10.5281/zenodo.25313562](https://doi.org/10.5281/zenodo.25313562) |

## Cite

```bibtex
@misc{jung25313561,
  author = {Jung, Henry Chan},
  title = {Single-Pendant Cycles Always Admit Nonempty Strict Cores under Average Equal Treatment},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25383519}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
