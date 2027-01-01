# Joint Pre-Peel and Post-Peel Tie-Break Invariance in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25644382](https://doi.org/10.5281/zenodo.25644382) · [All versions: 10.5281/zenodo.25624489](https://doi.org/10.5281/zenodo.25624489) · [Zenodo record](https://zenodo.org/records/25644382)

**Keywords:** laminar fault detours, jump-peel water-filling, joint tie-break invariance, forced core, universal collapse, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Prior tie-break-invariant analysis of Full-Suffix Jump-Peel held the initial pre-peel baseline h̃^((r)) on S_(r) fixed and varied only the post-peel tie-breaking permutation π ∈ 𝔖_(|A|) on the annulus A = S_(r) S_(k^(*)). Here we remove the fixed-baseline assumption and let both the pre-peel permutation σ ∈ 𝔖_(|S_(r)|) and the post-peel permutation π ∈ 𝔖_(|A|) vary freely, under the standing assumption that the first violated suffix level k^(*) is invariant across all σ ∈ 𝔖_(|S_(r)|) (the shifting-target regime is left open). Using the common water level λ_(r) of all optimal baselines on S_(r), its forced core h_p = | ≥ 0: Δ_p(t) < λ_r|, the tie-hit count m_r = W_r - H_S_r(h), and the minimum outer tie spill c_(min)(j) = max (0, m_(r) − t_(S_(j))), we prove that simultaneous zero-drop survives every pair (σ, π) ∈ 𝔖_(|S_(r)|) × 𝔖_(|A|) if and only if _in^h(j, δ_0 + m_r - c_min(j)) < _out^h(j, c_min(j) + 1), collapsing universally to the deepest skipped level j = k^(*) − 1. Symmetrically, using the maximum outer tie spill c_(max)(j) = min (m_(r), t_(M_(out)(j))), zero pairs survive if and only if _in^h(j, δ_0 + m_r - c_max(j)) > _out^h(j, c_max(j) + 1), closing the complete three-regime trichotomy (JOINT_ROBUST, JOINT_FRAGILE, JOINT_FAILS). Moreover, fixed-baseline robustness is strictly weaker than joint robustness: even with invariant jump target k^(*) = 2 (0-based chain indexing, r = 0), a single instance can be robustly zero-drop under one pre-peel order σ and strictly failing under another. Exhaustive dual-mode pure-integer verification over all 1,824 pairs (σ, π) across 10 instances (L ∈ {3, 4}) confirms every prediction exactly.

Open question. Jump-target-shifting regimes. Extending the forced-core criterion to cases where different pre-peel orders σ ∈ 𝔖_(|S_(r)|) change the first violated suffix level k^(*)(σ) itself (or eliminate the jump entirely).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| joint-pre-peel-post-peel-tie-reproduction-1.0.1.zip | 181,011 | `5ca01571c44712d0758918fb95f73297c48dfe3cf0828192be3ccfe00497d684` | [Zenodo](https://zenodo.org/records/25644382/files/joint-pre-peel-post-peel-tie-reproduction-1.0.1.zip?download=1) |
| [Jung_2026_joint-pre-peel-post-peel-tie.pdf](Jung_2026_joint-pre-peel-post-peel-tie.pdf) | 171,637 | `12c3bd5896d3646e9e6e6999e83099184208e38a4569407792e851ff4872ac0e` | [Zenodo](https://zenodo.org/records/25644382/files/Jung_2026_joint-pre-peel-post-peel-tie.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq23.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 INSTANCES=10 TOTAL_PAIRS=1824 SEP_INSTANCES=3 FAILS_CHECKED=10 TRICHOTOMY_COMPLETE=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25644382](https://doi.org/10.5281/zenodo.25644382) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624490](https://doi.org/10.5281/zenodo.25624490) |

## Cite

```bibtex
@misc{jung25624489,
  author = {Jung, Henry Chan},
  title = {Joint Pre-Peel and Post-Peel Tie-Break Invariance in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25644382}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
