# Minimum Re-Anchoring Budget Staircase and Permutation–Hamming Duality in Edge-Weighted Graph Burning

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25673231](https://doi.org/10.5281/zenodo.25673231) · [All versions: 10.5281/zenodo.25623616](https://doi.org/10.5281/zenodo.25623616) · [Zenodo record](https://zenodo.org/records/25673231)

**Keywords:** edge-weighted graph burning, re-anchoring budget, permutation-Hamming duality, monotone staircase, finite metric spaces, B2AGI, Transoperability, Theory of Transoperability, ToT, permutation--Hamming duality

## Abstract

In multi-re-anchored edge-weighted graph burning, the functional M_(π)^((q))(k) counts the minimum unabsorbed vertices achievable by replacing at most q coordinates of the heuristic prefix 𝒜(k) = (u₁, …, u_(c_(r)), z₁, …, z_(k)) and optimizing over S_(c_(r) + k). Rather than fixing q in advance, we invert the problem by introducing the minimum re-anchoring budget q_(U, π)^(*)(k):= min {q ∈ {0, …, c_(r) + k}: M_(π)^((q))(k) = 0} (with q_(U, π)^(*)(k):= +∞ when b_(w)(G) > c_(r) + k). Framing this as a bookkeeping duality together with a strict staircase witness, we prove: (i) Threshold–Budget and Permutation–Hamming Duality, q_(U, π)^(*)(k) < ∞ ⇔ b_(w)(G) ≤ c_(r) + k, in which case q_(U, π)^(*)(k) equals the minimum multiset-matching Hamming distance from 𝒜(k) to valid (c_(r) + k)-round burning schedules; (ii) Monotonicity, q_(U, π)^(*)(k + 1) ≤ q_(U, π)^(*)(k) for all k ≥ 0; and (iii) the Exact Budget Identity min_(k ≥ 0, 0 ≤ q ≤ c_(r) + k)(k + M_(π)^((q))(k)) = max (0, b_(w)(G) − c_(r)). All three statements extend verbatim to any finite metric space (V, d) with c_(r) ≥ 0. Pure-integer dual-mode verification (Dijkstra vs. Floyd–Warshall, DIFF=0) confirms exact agreement with exhaustive multiset enumeration across all k = 0, …, 4 on a 10-vertex simple graph (b_(w)(G₁) = 3, c_(r) = 2) realizing the strict descending staircase q_(U, π)^(*)(0) = ∞, q_(U, π)^(*)(1) = 3 > q_(U, π)^(*)(2) = 2 > q_(U, π)^(*)(3) = 1 > q_(U, π)^(*)(4) = 0.

Open question. In a finite metric space (V, d), what is the minimum |V| realizing the strict descending staircase ∞, 3, 2, 1, 0, and does it differ from the minimum graph realization?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_minimum-re-anchoring-budget-staircase-permutation.pdf |  | `f46090d02dc186759e0739096f9288e3c022f00860062ef5f19d7de81c01fbc5` | [Zenodo](https://zenodo.org/records/25673231/files/Jung_2026_minimum-re-anchoring-budget-staircase-permutation.pdf?download=1) |
| minimum-re-anchoring-budget-staircase-permutation-reproduction-1.0.1.zip |  | `c46f2145dbbc8e2da79c9ead70710905d830676c230a4101eea6f61bbcfd9969` | [Zenodo](https://zenodo.org/records/25673231/files/minimum-re-anchoring-budget-staircase-permutation-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `}`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25673231](https://doi.org/10.5281/zenodo.25673231) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25623617](https://doi.org/10.5281/zenodo.25623617) |

## Cite

```bibtex
@misc{jung25623616,
  author = {Jung, Henry Chan},
  title = {Minimum Re-Anchoring Budget Staircase and Permutation–Hamming Duality in Edge-Weighted Graph Burning},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673231}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
