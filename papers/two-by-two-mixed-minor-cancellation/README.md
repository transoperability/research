# Two-by-Two Mixed-Minor Cancellation Across Signed Cycles and Full Signed Rows in Stone's Conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-16 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25290408](https://doi.org/10.5281/zenodo.25290408) · [All versions: 10.5281/zenodo.25290407](https://doi.org/10.5281/zenodo.25290407) · [Zenodo record](https://zenodo.org/records/25290408)

**Keywords:** Stone's conjecture, linear complementarity, principal pivot transform, signed cycle, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the companion study of R. E. Stone’s conjecture, Sen Cao’s all-positive four-cycle canonical form (m = k₊ = 4) and negative-row support N_(k) = {i ∈ α: r_(k, i) < 0} were analyzed via 2 × 2 mixed principal minors and Cao’s Jacobi support restriction, leaving the cycle with two opposite positive edges (k₊ = 2_(opp)) and all positive row entries P_(k) = {i ∈ α: r_(k, i) > 0} unexcluded. Here we replace both restrictions—moving from k₊ = 4 to arbitrary signed m-cycles (m ≥ 4) and from negative-only N_(k) to the full signed row (N_(k), P_(k))—while retaining only 2 × 2 mixed minors. First, for every signed m-cycle B with edge signs σ_(i) ∈ {±1}, we prove that 2 × 2 mixed-minor nonnegativity in M and M^(α) forces c_(i, k) = 0 whenever σ_(i)σ_(i + 1)r_(k, i)r_(k, i + 2) > 0 (); for every full-support row (r_(k, i) ≠ 0 on ℤ_(m)), the number of unforced column positions is always even, so every odd m ≥ 5 forces at least one cycle-row entry to zero without Jacobi support. Second, across all four det (B) = −1 four-cycles and all 80 nonzero signed rows (N_(k), P_(k)), we establish the exact surviving counts under 2 × 2 minors and Jacobi support: 62/80 for k₊ = 4 and k₊ = 0, 69/80 for k₊ = 2_(adj), and 75/80 for k₊ = 2_(opp) (). In particular, although k₊ = 2_(opp) excludes only 1/15 negative-only rows, positive row entries cancel all four adjacent-split full-support patterns (N_(k) = {i, i + 1}, P_(k) = {i + 2, i + 3}).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_two-by-two-mixed-minor-cancellation.pdf](Jung_2026_two-by-two-mixed-minor-cancellation.pdf) | 114,937 | `6acc126326a8b2bc1fe29ad14668e98c5fa1e4562f74a51a6423ac17b58c6c2c` | [Zenodo](https://zenodo.org/records/25290408/files/Jung_2026_two-by-two-mixed-minor-cancellation.pdf?download=1) |
| two-by-two-mixed-minor-cancellation-reproduction-1.0.0.zip | 121,665 | `38d80368a91c15079a91863d0340ed789815081d32268bd7ac2fc9aeecd82382` | [Zenodo](https://zenodo.org/records/25290408/files/two-by-two-mixed-minor-cancellation-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `SIGNED_CYCLE_2X2_PASS checks=6484 fails=0 ast_zero=(0, 0, 0, 0, 0, 0, 0)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-16 | [10.5281/zenodo.25290408](https://doi.org/10.5281/zenodo.25290408) |

## Cite

```bibtex
@misc{jung25290407,
  author = {Jung, Henry Chan},
  title = {Two-by-Two Mixed-Minor Cancellation Across Signed Cycles and Full Signed Rows in Stone's Conjecture},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25290408}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
