# Sharpness of the Freed-Load Partition in Full-Suffix Jump-Peel Laminar Water-Filling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25787211](https://doi.org/10.5281/zenodo.25787211) · [All versions: 10.5281/zenodo.25624397](https://doi.org/10.5281/zenodo.25624397) · [Zenodo record](https://zenodo.org/records/25787211)

**Keywords:** laminar fault detours, jump-peel water-filling, freed-load partition, sharpness witnesses, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Unconditional intermediate-cap invariance proved that whenever Full-Suffix Jump-Peel jumps from block S_(r) to the shallowest violated suffix S_(k^(*)) and frees load δ = H_(S_(k^(*)))(h̃^((r))) − W_(k^(*)) > 0, every skipped intermediate block S_(j) (r < j < k^(*)) obeys the non-negative partition Δ_(in)(j) + Δ_(out)(j) = δ with H_(S_(j))(h^(jp)) = H_(S_(j))(h̃^((r))) − Δ_(out)(j) ≤ W_(j). Yet the audits in the first versions of (v1.0.0–v1.0.1) fell in the pure-outward corner (Δ_(in)(j) = 0); the current version adds a single interior witness, leaving open whether all three regimes — pure-outward, strict interior (Δ_(in) > 0, Δ_(out) > 0), and the pure-inward tight zero-drop boundary (Δ_(in) = δ, Δ_(out) = 0, H_(S_(j))(h^(jp)) = H_(S_(j))(h̃^((r))) = W_(j)) — are attained systematically, including simultaneously in one jump. We resolve this affirmatively by exhibiting small exact integer-convex witnesses on L = 3 (n = 5, μ ∈ {8, 10}) and L = 4 (n = 6, μ = 12) realizing all three regimes—including a single L = 4 double-skip jump that realizes both pure-inward tightness (at j = 2) and strict interior splitting (at j = 3) simultaneously—two δ = 3 interior witnesses (t = 1 and t = 2), and a closed L = 3, n = 5 family realizing every split (t, δ − t), 0 ≤ t ≤ δ, for all δ ≥ 1. Pure-integer dual-mode verification certifies every partition identity, records exact global minimizer (argmin) counts, confirms global optimality across all seven core instances and both δ = 3 witnesses via exhaustive enumeration over all non-negative integer compositions, and checks the closed family () for δ = 1, …, 6 (all 27 splits, including subgradient uniqueness), whose unique global optimality for every δ ≥ 1 is proved explicitly.

Open question. Beyond laminar trees. Extending exactness and sharpness analysis to overlapping, non-laminar crosstalk hypergraphs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharpness-freed-load-partition-full-suffix-reproduction-1.0.4.zip |  | `4171ed0e94ed6c859133a265adcc70a73a4769d53a8a246919488a808cb02891` | [Zenodo](https://zenodo.org/records/25787211/files/sharpness-freed-load-partition-full-suffix-reproduction-1.0.4.zip?download=1) |
| Jung_2026_sharpness-freed-load-partition-full-suffix.pdf |  | `d17f5463d019bc22b399d74cd899fef17e169d410ea2c613d00862eb17dc7e9d` | [Zenodo](https://zenodo.org/records/25787211/files/Jung_2026_sharpness-freed-load-partition-full-suffix.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_sharpness.py` (-ISB, -ISBO): `SUMMARY PASSED=7 FAILED=0 INSTANCES=7 AUDITS=8 BF_CHECKED=7 REGIMES_COMPLETE=True DELTA3_VERIFIED=1 CLOSED_FAMILY_VERIFI`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25787211](https://doi.org/10.5281/zenodo.25787211) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25775370](https://doi.org/10.5281/zenodo.25775370) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25771262](https://doi.org/10.5281/zenodo.25771262) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25643890](https://doi.org/10.5281/zenodo.25643890) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624398](https://doi.org/10.5281/zenodo.25624398) |

## Cite

```bibtex
@misc{jung25624397,
  author = {Jung, Henry Chan},
  title = {Sharpness of the Freed-Load Partition in Full-Suffix Jump-Peel Laminar Water-Filling},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25787211}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
