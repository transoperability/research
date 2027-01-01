# Monotone Prefix-Permutation Cross-Spine Ambient Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-28 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25704412](https://doi.org/10.5281/zenodo.25704412) · [All versions: 10.5281/zenodo.25623474](https://doi.org/10.5281/zenodo.25623474) · [Zenodo record](https://zenodo.org/records/25704412)

**Keywords:** weighted graph burning, prefix permutation, ambient ball absorption, monotone cover hierarchy, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Cross-spine ambient ball-and-path absorption evaluates a fixed post-spine activator sequence π = (z₁, z₂, …), assigning strictly decreasing radii k − s to z_(s). When a bridge or hub vertex appears late in the prefix π_(≤ k), fixed-order evaluation wastes large early radii on peripheral leaves. We introduce prefix-permutation cross-spine ambient absorption, defined as M_(π)^(perm)(k):= min_(σ ∈ S_(k))M_(σ(π_(≤ k)))^(cross)(k) over all permutations σ of the first k activators. Using residual tree costs whose centers may lie anywhere in V(T_(i)) (restoring subset monotonicity that fails when centers are restricted to the unburned subset), we prove that M_(π)^(perm)(k) is monotone non-increasing in k, preserves soundness (: b_(w)(G) ≤ c_(r) + τ_(perm)^(*)), and extends the upper-bound hierarchy to a six-level pointwise dominance chain: M_(π)^(perm)(k) ≤ M_(π)^(cross)(k) ≤ M_(π)^(pipe)(k) ≤ M_(π)^(hyb)(k) ≤ M_(π)^(tree)(k) ≤ H_(π)(k). Pure-integer dual-mode verification (Dijkstra vs. Floyd–Warshall, DIFF=0) establishes strict separation τ_(perm)^(*) = 2 < τ_(cross)^(*) = 3 < τ_(pipe)^(*) = 4 with exact tightness b_(w)(G₁) = 3 = 1 + τ_(perm)^(*), simultaneous six-level strict separation (0 < 1 < 3 < 4 < 5 < 7) at k = 4, and weighted-spine separation τ_(perm)^(*) = 3 < τ_(cross)^(*) = 4 < τ_(pipe)^(*) = 6. We also show that the gap τ_(perm)^(*) − (b_(w)(G) − c_(r)) is unbounded even under distinct schedules (Proposition), whereas it is exactly 0 if and only if (u₁, …, u_(c_(r))) followed by some permutation of the first b_(w)(G) − c_(r) entries of π forms an optimal burning schedule (assuming b_(w)(G) ≥ c_(r)).

Open question. Can M_(π)^(perm)(k) be computed or approximated without enumerating all k! permutations, for instance by formulating radius assignment to {0, …, k − 1} as an assignment or subset dynamic program?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-prefix-permutation-cross-spine-ambient-reproduction-1.0.4.zip |  | `5155b8bf164be0e45928972abfe7b325c56b69e994c28323a6a97d70c5bd256b` | [Zenodo](https://zenodo.org/records/25704412/files/monotone-prefix-permutation-cross-spine-ambient-reproduction-1.0.4.zip?download=1) |
| Jung_2026_monotone-prefix-permutation-cross-spine-ambient.pdf |  | `5a65e467b713c4f6be53c9d7a1e73fe24df280f320ffcb4782cd385355c879a3` | [Zenodo](https://zenodo.org/records/25704412/files/Jung_2026_monotone-prefix-permutation-cross-spine-ambient.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `MODE=exact CHECKS=5 NEG_CTRL=3 AST=(0, 0, 0, 0, 0, 0, 0)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-28 | [10.5281/zenodo.25704412](https://doi.org/10.5281/zenodo.25704412) |
| 1.0.3 | 2026-12-28 | [10.5281/zenodo.25690610](https://doi.org/10.5281/zenodo.25690610) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25683595](https://doi.org/10.5281/zenodo.25683595) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25672787](https://doi.org/10.5281/zenodo.25672787) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623475](https://doi.org/10.5281/zenodo.25623475) |

## Cite

```bibtex
@misc{jung25623474,
  author = {Jung, Henry Chan},
  title = {Monotone Prefix-Permutation Cross-Spine Ambient Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25704412}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
