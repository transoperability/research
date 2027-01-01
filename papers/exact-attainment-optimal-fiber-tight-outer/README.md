# Exact Attainment and Optimal Fiber-Tight Outer Spill in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25406238](https://doi.org/10.5281/zenodo.25406238) · [All versions: 10.5281/zenodo.25406237](https://doi.org/10.5281/zenodo.25406237) · [Zenodo record](https://zenodo.org/records/25406238)

**Keywords:** laminar hierarchy, jump-peel, outer spill, attainment criterion, integer convexity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Theorem 1 of established a fiber-wise zero-drop coupling criterion for Full-Suffix Jump-Peel inside every reachable jump-target fiber ℱ_(r)(k):= {σ ∈ S_(|S_(r)|): k^(*)(σ) = k} (k > r + 1), proving it exact whenever the fiber-tight outer spill c_(min)^(ℱ(k))(j):= m_(r) − a_(j)^(max, ℱ(k)) is attained in ℱ_(r)(k), where a_(j)^(max, ℱ(k)):= min (m_(r), t_(S_(j)), min_(r < i ≤ j)U_(i)). Here we resolve Open Question 1 of completely across arbitrary laminar depth L ≥ 3 (under strict integer convexity so each site contributes at most one tie slot at level λ_(r)). We prove two exact closed-form laws: (i) Theorem 1, an exact necessary-and-sufficient criterion characterizing when c_(min)^(ℱ(k))(j) is attained inside ℱ_(r)(k), and (ii) Theorem 2, the exact maximum attainable suffix tie-hit count a_(j)^(*, ℱ(k)) = min (a_(j)^(max, ℱ(k)), min_(j < i < k)(U_(i) + t_(S_(j)) − t_(S_(i)))), c_(min)^(*, ℱ(k))(j) = m_(r) − a_(j)^(*, ℱ(k)). As an immediate consequence (Corollary 1), the index range (j, k) is empty at the deepest skipped level j = k − 1, so attainment at j = k − 1 is unconditional for every nonempty reachable fiber of every depth L ≥ 3. Non-attainment (gap(j):= a_(j)^(max, ℱ(k)) − a_(j)^(*, ℱ(k)) > 0) arises exclusively at shallower skipped levels r < j < k − 1 (L ≥ 4), where downstream feasibility caps U_(i) (j < i < k) pull a_(j)^(*, ℱ(k)) strictly below a_(j)^(max, ℱ(k)) (reaching gap(1) = 3 on l6_nonatt_multi_j). Pure-integer dual-mode verification across 10 curated L ∈ {3, 4, 5, 6} fibers (28 level pairs, 19 attained, 9 non-attained) and a 400-instance deterministic sweep (111 nonempty fibers) yields zero mismatches.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-attainment-optimal-fiber-tight-outer.pdf |  | `101a47cd3b8ff6e84a5bca1f5be7dddd5e81b9d451a80b6696aec4b2d07fe169` | [Zenodo](https://zenodo.org/records/25406238/files/Jung_2026_exact-attainment-optimal-fiber-tight-outer.pdf?download=1) |
| exact-attainment-optimal-fiber-tight-outer-reproduction-1.0.0.zip |  | `f0474331467087efefbb4e5ec71d99d041802a2d1c14d88bc417f5363e9b8189` | [Zenodo](https://zenodo.org/records/25406238/files/exact-attainment-optimal-fiber-tight-outer-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq26.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 TOTAL_VECS=23 ATT_PAIRS=19 NONATT_PAIRS=9 SWEEP_MISMATCH=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25406238](https://doi.org/10.5281/zenodo.25406238) |

## Cite

```bibtex
@misc{jung25406237,
  author = {Jung, Henry Chan},
  title = {Exact Attainment and Optimal Fiber-Tight Outer Spill in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25406238}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
