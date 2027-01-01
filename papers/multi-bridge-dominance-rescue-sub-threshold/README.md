# Multi-Bridge Dominance Rescue and Sub-Threshold Stabilization in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25622825](https://doi.org/10.5281/zenodo.25622825) · [All versions: 10.5281/zenodo.25622824](https://doi.org/10.5281/zenodo.25622824) · [Zenodo record](https://zenodo.org/records/25622825)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, multi-bridge dominance rescue, sub-threshold stabilization, average-degree-equalized coalition games

## Abstract

Answer. When each attachment vertex u ∈ M is restricted to at most one external bridge (b^(ext)(u) ∈ {0, 1}), every unattached vertex y ∈ M A satisfies B^(nbr)(y) ≤ d_(M)(y). Consequently, on any d-regular module M of size t in an N-vertex graph with N > (d + 1)t + d, no single-bridge attachment can prevent unattached-vertex peeling. Permitting multi-bridge attachments (b^(ext)(u) ≥ 2) breaks this ceiling: placing b^(ext)(u) = b^(*)(N, t, d):= ⌈(d + 1)(N − t)/(N + 1)⌉ bridges on each vertex of a minimum dominating set D ⊆ M (|D| = γ(M)) guarantees B^(nbr)(y) ≥ b^(*) for every y ∈ M D using k = γ(M) b^(*) total bridges. Moreover, multi-bridge concentration can beat the single-bridge threshold k_(reg) (e.g. k = 3 < 4 = k_(reg) on P₇ + K_(2, 2, 2)), whereas concentrating all bridges on one vertex fails whenever d < t − 1. Method. We combine the unattached-vertex veto criterion with dominating-set weight allocations and exhaustive single-bridge impossibility scans. Verification. Exact rational verification in Python (fractions.Fraction, zero floating-point arithmetic) confirms 21 ceiling-boundary checks, 8 dominating-rescue checks on P₁₉ + C₆ and P₁₉ + K_(3, 3) (N = 25), 4 sub-k_(reg) checks on P₇ + K_(2, 2, 2) (N = 13), and 2 negative controls (including all 62 single-bridge subsets on P₁₉ + C₆) with zero dual-mode (-I -B vs. -I -B -O) discrepancy.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_multi-bridge-dominance-rescue-sub-threshold.pdf](Jung_2026_multi-bridge-dominance-rescue-sub-threshold.pdf) | 82,925 | `5ea026ff09a053a17853c143af11dec3543f365c4dd548220cecd197a3700214` | [Zenodo](https://zenodo.org/records/25622825/files/Jung_2026_multi-bridge-dominance-rescue-sub-threshold.pdf?download=1) |
| multi-bridge-dominance-rescue-sub-threshold-reproduction-1.0.0.zip | 87,110 | `64d3684d03a7c3238332feb636da9bc187e50683e53858305bbe760c31bd87b1` | [Zenodo](https://zenodo.org/records/25622825/files/multi-bridge-dominance-rescue-sub-threshold-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_multibridge_dominance.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_multibridge_dominance.py` (-ISB, -ISBO): `THM1_CHECKS=21 THM2_CHECKS=8 THM3_CHECKS=4 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25622825](https://doi.org/10.5281/zenodo.25622825) |

## Cite

```bibtex
@misc{jung25622824,
  author = {Jung, Henry Chan},
  title = {Multi-Bridge Dominance Rescue and Sub-Threshold Stabilization in Average-Degree-Equalized Coalition Games},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25622825}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
