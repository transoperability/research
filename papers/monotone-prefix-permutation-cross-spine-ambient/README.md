# Monotone Prefix-Permutation Cross-Spine Ambient Absorption in Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25623475](https://doi.org/10.5281/zenodo.25623475) · [All versions: 10.5281/zenodo.25623474](https://doi.org/10.5281/zenodo.25623474) · [Zenodo record](https://zenodo.org/records/25623475)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, weighted graph burning, prefix permutation, ambient ball absorption, monotone cover hierarchy

## Abstract

Cross-spine ambient ball-and-path absorption evaluates a fixed post-spine activator sequence π = (z₁, z₂, …), assigning strictly decreasing radii k − s to z_(s). When a bridge or hub vertex appears late in the prefix π_(≤ k), fixed-order evaluation wastes large early radii on peripheral leaves. We introduce prefix-permutation cross-spine ambient absorption, defined as M_(π)^(perm)(k):= min_(σ ∈ S_(k))M_(σ(π_(≤ k)))^(cross)(k) over all permutations σ of the first k activators. We prove that M_(π)^(perm)(k) remains monotone non-increasing in k (by appending z_(k + 1) at radius 0 to an optimal k-permutation), preserves soundness (b_(w)(G) ≤ c_(r) + τ_(perm)^(*)), and extends the upper-bound hierarchy to a six-level pointwise dominance chain: M_(π)^(perm)(k) ≤ M_(π)^(cross)(k) ≤ M_(π)^(pipe)(k) ≤ M_(π)^(hyb)(k) ≤ M_(π)^(tree)(k) ≤ H_(π)(k). Exact pure-integer dual-mode verification (Dijkstra vs. Floyd–Warshall, DIFF=0) establishes strict separation τ_(perm)^(*) = 2 < τ_(cross)^(*) = 3 < τ_(pipe)^(*) = 4 with exact tightness b_(w)(G₁) = 3 = 1 + τ_(perm)^(*), simultaneous six-level strict separation (0 < 1 < 3 < 4 < 5 < 8) at k = 4, and weighted-spine separation τ_(perm)^(*) = 3 < τ_(cross)^(*) = 4 < τ_(pipe)^(*) = 6.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| monotone-prefix-permutation-cross-spine-ambient-reproduction-1.0.0.zip | 111,014 | `b8d3beaa8d26bc315f4022ceb3578781a48747bac81476597f3cc211f43800f6` | [Zenodo](https://zenodo.org/records/25623475/files/monotone-prefix-permutation-cross-spine-ambient-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_monotone-prefix-permutation-cross-spine-ambient.pdf](Jung_2026_monotone-prefix-permutation-cross-spine-ambient.pdf) | 103,094 | `daa1d6182d38fed8bc60676112ae9cd6dde9716d13166d44ed633cb85eaff634` | [Zenodo](https://zenodo.org/records/25623475/files/Jung_2026_monotone-prefix-permutation-cross-spine-ambient.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `MODE=exact CHECKS=3 AST=(0, 0, 0, 0, 0, 0, 0)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623475](https://doi.org/10.5281/zenodo.25623475) |

## Cite

```bibtex
@misc{jung25623474,
  author = {Jung, Henry Chan},
  title = {Monotone Prefix-Permutation Cross-Spine Ambient Absorption in Weighted Graph Burning},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25623475}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
