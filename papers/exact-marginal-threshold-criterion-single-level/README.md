# Exact Marginal-Threshold Criterion and Single-Level Collapse for Simultaneous Zero-Drop Tightness

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.5 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25799185](https://doi.org/10.5281/zenodo.25799185) · [All versions: 10.5281/zenodo.25624428](https://doi.org/10.5281/zenodo.25624428) · [Zenodo record](https://zenodo.org/records/25799185)

**Keywords:** laminar fault detours, jump-peel water-filling, zero-drop tightness, marginal threshold, single-level collapse, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When Full-Suffix Jump-Peel jumps across multiple skipped intermediate blocks S_(r + 1) ⊃ ⋯ ⊃ S_(k^(*) − 1) and frees load δ = H_(S_(k^(*)))(h̃^((r))) − W_(k^(*)) > 0, intermediate-cap invariance guarantees Δ_(out)(j) = H_(S_(j))(h̃^((r))) − H_(S_(j))(h^(jp)) ≥ 0 for every skipped level j, and sharpness witnesses show that Δ_(out)(j) = 0 can occur. Here we characterize exactly both when zero drop occurs and how many freed hits exit each skipped block. Defining the s-th canonical inner marginal τ_(in)(j, s) on M_(in)(j) = S_(j) S_(k^(*)) and the s-th outer marginal τ_(out)(j, s) on M_(out)(j) = S_(r) S_(j), we prove Δ_(out)(j) = 0 ⇔ τ_(in)(j, δ)<_(lex)τ_(out)(j, 1), outer-drop monotonicity 0 ≤ Δ_(out)(r + 1) ≤ ⋯ ≤ Δ_(out)(k^(*) − 1) ≤ δ, and the exact count formula Δ_(out)(j) = |{s ∈ {1, …, δ}: τ_(out)(j, s)<_(lex)τ_(in)(j, δ − s + 1)}|. Consequently, simultaneous zero-drop across all skipped levels collapses to a single inequality at the deepest skipped level j = k^(*) − 1, and when the greedy cut on S_(r) is not tied and the two threshold values differ, the outcome is independent of tie-breaking. A uniform-slope L = 5 triple-skip witness confirms boundary fragility: increasing a single linear weight w₂ by +1 flips simultaneous zero-drop from true to false at j = 4 alone. Pure-integer dual-mode verification certifies all 8 benchmarks and 15 skipped-level audits.

Open question. Beyond laminar trees. Extending exactness, invariance, and threshold collapse to overlapping, non-laminar crosstalk hypergraphs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-marginal-threshold-criterion-single-level.pdf |  | `16c2cd0d0042936329b967bed857b53c6c75c1876d990ff82f6aef1b974a40d4` | [Zenodo](https://zenodo.org/records/25799185/files/Jung_2026_exact-marginal-threshold-criterion-single-level.pdf?download=1) |
| exact-marginal-threshold-criterion-single-level-reproduction-1.0.5.zip |  | `2b43881b75eee363d8e3d6beef74484ecb415e338c79e43c807fdc81d5abd9de` | [Zenodo](https://zenodo.org/records/25799185/files/exact-marginal-threshold-criterion-single-level-reproduction-1.0.5.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq21.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0 INSTANCES=8 JUMPS=8 AUDITS=15 COUNT_FORMULA=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.5 | 2026-12-31 | [10.5281/zenodo.25799185](https://doi.org/10.5281/zenodo.25799185) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25776876](https://doi.org/10.5281/zenodo.25776876) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25672881](https://doi.org/10.5281/zenodo.25672881) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25661543](https://doi.org/10.5281/zenodo.25661543) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25643904](https://doi.org/10.5281/zenodo.25643904) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624429](https://doi.org/10.5281/zenodo.25624429) |

## Cite

```bibtex
@misc{jung25624428,
  author = {Jung, Henry Chan},
  title = {Exact Marginal-Threshold Criterion and Single-Level Collapse for Simultaneous Zero-Drop Tightness},
  year = {2026},
  version = {1.0.5},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25799185}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
