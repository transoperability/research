# Exact Marginal-Threshold Criterion and Single-Level Collapse for Simultaneous Zero-Drop Tightness

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25643904](https://doi.org/10.5281/zenodo.25643904) · [All versions: 10.5281/zenodo.25624428](https://doi.org/10.5281/zenodo.25624428) · [Zenodo record](https://zenodo.org/records/25643904)

**Keywords:** laminar fault detours, jump-peel water-filling, zero-drop tightness, marginal threshold, single-level collapse, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When Full-Suffix Jump-Peel jumps across multiple skipped intermediate blocks S_(r + 1) ⊃ ⋯ ⊃ S_(k^(*) − 1) and frees load δ = H_(S_(k^(*)))(h̃^((r))) − W_(k^(*)) > 0, intermediate-cap invariance guarantees Δ_(out)(j) = H_(S_(j))(h̃^((r))) − H_(S_(j))(h^(jp)) ≥ 0 for every skipped level j, and sharpness witnesses show that Δ_(out)(j) = 0 can occur. Here we characterize exactly when zero drop occurs. Defining the δ-th canonical inner marginal τ_(in)(j, δ) on M_(in)(j) = S_(j) S_(k^(*)) and the first outer marginal τ_(out)(j, 1) on M_(out)(j) = S_(r) S_(j), we prove the exact equivalence Δ_(out)(j) = 0 ⇔ τ_(in)(j, δ)<_(lex)τ_(out)(j, 1) together with outer-drop monotonicity 0 ≤ Δ_(out)(r + 1) ≤ ⋯ ≤ Δ_(out)(k^(*) − 1) ≤ δ. Consequently, simultaneous zero-drop across all skipped levels collapses to a single inequality at the deepest skipped level j = k^(*) − 1, and strict comparison of the marginal values alone determines zero drop independently of tie-breaking. A uniform-slope L = 5 triple-skip witness confirms tie-breaking fragility: increasing a single linear weight w₂ by +1 flips simultaneous zero-drop from true to false at j = 4 alone. Pure-integer dual-mode verification certifies all 8 benchmarks and 15 skipped-level audits.

Open question. Beyond laminar trees. Extending exactness, invariance, and threshold collapse to overlapping, non-laminar crosstalk hypergraphs.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_exact-marginal-threshold-criterion-single-level.pdf](Jung_2026_exact-marginal-threshold-criterion-single-level.pdf) | 150,521 | `b1147eed91d6ced5868c24caa0e55429624f2d64e2d97e6ed3ba93ca645e3162` | [Zenodo](https://zenodo.org/records/25643904/files/Jung_2026_exact-marginal-threshold-criterion-single-level.pdf?download=1) |
| exact-marginal-threshold-criterion-single-level-reproduction-1.0.1.zip | 159,182 | `ed78857764db6057650ebe0bba98d7fe4d6989cde3adb6866034316afd80a74c` | [Zenodo](https://zenodo.org/records/25643904/files/exact-marginal-threshold-criterion-single-level-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq21.py` (-ISB, -ISBO): `SUMMARY PASSED=8 FAILED=0 INSTANCES=8 JUMPS=8 AUDITS=15`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25643904](https://doi.org/10.5281/zenodo.25643904) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624429](https://doi.org/10.5281/zenodo.25624429) |

## Cite

```bibtex
@misc{jung25624428,
  author = {Jung, Henry Chan},
  title = {Exact Marginal-Threshold Criterion and Single-Level Collapse for Simultaneous Zero-Drop Tightness},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25643904}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
