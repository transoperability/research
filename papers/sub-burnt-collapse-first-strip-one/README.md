# Sub-Burnt Collapse of First-Strip-One Descending Stacks with a Single Long Strip and the Two-Long-Strip Threshold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25642978](https://doi.org/10.5281/zenodo.25642978) · [All versions: 10.5281/zenodo.25642977](https://doi.org/10.5281/zenodo.25642977) · [Zenodo record](https://zenodo.org/records/25642978)

**Keywords:** pancake sorting, prefix reversals, gap defect, sub-burnt sorting, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In our companion sub-burnt studies, we proved that all descending-strip stacks Σ_(a, m, n) = σ(a, 2, …, 2; n) (a ≥ 1, m ≥ 2) collapse below the burnt-pancake bound 2m, showing that max_(2 ≤ r ≤ m)ℓ_(r) ≥ 3 is necessary for d(σ(ℓ₁, …, ℓ_(m); n)) = 2m. Here we resolve the ℓ₁ = 1 boundary completely when at most one post-first strip has length at least 3: for every m ≥ 2, 2 ≤ r ≤ m, b ≥ 2, and n ≥ b + 2m − 3, the stack Λ_(r, b, m, n) = σ(1, 2, …, 2, b, 2, …, 2; n) (with b at position r) has g_(n)(Λ_(r, b, m, n)) = m and sorts in at most 2m − 1 flips. The proof uses an explicit (2r − 2)-flip inversion sequence T_(b, r) that reduces Λ_(r, b, m, n) to Σ_(b + 2r − 3, m − r + 1, n) (or R_(b + 2m − 3) when r = m), followed by the palindromic collapse of our companion study. Consequently, any first-strip-one descending stack σ(1, ℓ₂, …, ℓ_(m); n) attaining d = 2m must have m ≥ 3 and at least two post-first strips of length at least 3. Exhaustive breadth-first search across all 409,112 permutations in S₂ ∪ … ∪ S₉ confirms zero exceptions and identifies σ(1, 3, 3; 7) (d = 6) as the minimal ℓ₁ = 1 witness attaining d = 2m, while all 63 stacks with ℓ₁ ≥ 2 and max_(2 ≤ r ≤ m)ℓ_(r) ≥ 3 in S₄ ∪ … ∪ S₉ attain d = 2m.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sub-burnt-collapse-first-strip-one-reproduction-1.0.0.zip |  | `e05431925a0978c4e9d23c010fbcfcb2cc8ed9dcdba408cb1bf99242d9a6b888` | [Zenodo](https://zenodo.org/records/25642978/files/sub-burnt-collapse-first-strip-one-reproduction-1.0.0.zip?download=1) |
| Jung_2026_sub-burnt-collapse-first-strip-one.pdf |  | `dc13381a08b7ef623d7751baaf8407bf15150bde0a7ef03d1b57d216295a3272` | [Zenodo](https://zenodo.org/records/25642978/files/Jung_2026_sub-burnt-collapse-first-strip-one.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED=True`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-26 | [10.5281/zenodo.25642978](https://doi.org/10.5281/zenodo.25642978) |

## Cite

```bibtex
@misc{jung25642977,
  author = {Jung, Henry Chan},
  title = {Sub-Burnt Collapse of First-Strip-One Descending Stacks with a Single Long Strip and the Two-Long-Strip Threshold},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25642978}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
