# Sharpness of the Freed-Load Partition in Full-Suffix Jump-Peel Laminar Water-Filling

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25643890](https://doi.org/10.5281/zenodo.25643890) · [All versions: 10.5281/zenodo.25624397](https://doi.org/10.5281/zenodo.25624397) · [Zenodo record](https://zenodo.org/records/25643890)

**Keywords:** laminar fault detours, jump-peel water-filling, freed-load partition, sharpness witnesses, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Unconditional intermediate-cap invariance proved that whenever Full-Suffix Jump-Peel jumps from block S_(r) to the shallowest violated suffix S_(k^(*)) and frees load δ = H_(S_(k^(*)))(h̃^((r))) − W_(k^(*)) > 0, every skipped intermediate block S_(j) (r < j < k^(*)) obeys the non-negative partition Δ_(in)(j) + Δ_(out)(j) = δ with H_(S_(j))(h^(jp)) = H_(S_(j))(h̃^((r))) − Δ_(out)(j) ≤ W_(j). Yet every empirical audit in fell in the pure-outward corner (Δ_(in)(j) = 0), leaving open whether the strict interior (Δ_(in) > 0, Δ_(out) > 0) and the pure-inward tight zero-drop boundary (Δ_(in) = δ, Δ_(out) = 0, H_(S_(j))(h^(jp)) = H_(S_(j))(h̃^((r))) = W_(j)) are actually attained. We resolve this affirmatively by exhibiting small exact integer-convex witnesses on L = 3 (n = 5, μ ∈ {8, 10}) and L = 4 (n = 6, μ = 12) realizing all three regimes—including a single L = 4 double-skip jump that realizes both pure-inward tightness (at j = 2) and strict interior splitting (at j = 3) simultaneously. Pure-integer dual-mode verification certifies every partition identity, records exact global minimizer (argmin) counts, and confirms global optimality across all seven instances via exhaustive enumeration over all non-negative integer compositions (495 for μ = 8, n = 5; 1,001 for μ = 10, n = 5; 6,188 for μ = 12, n = 6).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharpness-freed-load-partition-full-suffix-reproduction-1.0.1.zip | 160,365 | `f141bb8395f38f45288d21ffe4e015800cb76a361adcad94e96c5ea081254a08` | [Zenodo](https://zenodo.org/records/25643890/files/sharpness-freed-load-partition-full-suffix-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_sharpness-freed-load-partition-full-suffix.pdf](Jung_2026_sharpness-freed-load-partition-full-suffix.pdf) | 150,695 | `a84825e9f53231250639e765c8dc0d77db32413d99504de116f39eb5bb60461e` | [Zenodo](https://zenodo.org/records/25643890/files/Jung_2026_sharpness-freed-load-partition-full-suffix.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq20.py` (-ISB, -ISBO): `SUMMARY PASSED=7 FAILED=0 INSTANCES=7 AUDITS=8 BF_CHECKED=7 REGIMES_COMPLETE=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25643890](https://doi.org/10.5281/zenodo.25643890) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624398](https://doi.org/10.5281/zenodo.25624398) |

## Cite

```bibtex
@misc{jung25624397,
  author = {Jung, Henry Chan},
  title = {Sharpness of the Freed-Load Partition in Full-Suffix Jump-Peel Laminar Water-Filling},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643890}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
