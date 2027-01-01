# Block-4 Decay to Width 7 at Order 955, Exact Tail Slope 841/412, and 34-for-34 Sign-Biconditional Feedback

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-23 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25551492](https://doi.org/10.5281/zenodo.25551492) · [All versions: 10.5281/zenodo.25537645](https://doi.org/10.5281/zenodo.25537645) · [Zenodo record](https://zenodo.org/records/25551492)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, exact tail slope 841/412, 34 sign-biconditional feedback, block-4 decay

## Abstract

Using pure-integer binary-splitting rational arithmetic with zero floating-point operations, verify_h146.py checks the m = 6 boundary window (full interior [8, 16]) and the 43 pre-jump and reset windows (87 orders in total, spanning m₁ = 10 to m₄₃ = 955, crossing m = 900, L_(pre) = 70, and c = 2100): outer positivity, endpoints and midpoint nonpositive, and next-gap clearance 𝒜(m, k + 1, c) > 0 at sampled c. The orders between jumps, full window interiors, and maximality of k^(*)(m) are not certified by this script. Three transitions beyond m = 883—at o = 41 (m = 907, D₄₀ = 24, L_(res) = 11), o = 42 (m = 931, D₄₁ = 24, L_(res) = 10), and o = 43 (m = 955, D₄₂ = 24, L_(res) = 7)—track the exact decay 13 → 11 → 10 → 7 from the largest reset width through o = 43, L_(res)(40) = 13. The width L_(res)(43) = 7 matches L_(res)(38) = 7 in the preceding period-121 block; a spot-check beyond m = 955 at m₄₄ = 979 and m₄₅ = 1004 is recorded in Remark as an observed continuation rather than a theorem. Across the 34-plateau saturated tail 9 ≤ o ≤ 42 (824 orders 131 ≤ m ≤ 954), there are twenty-six 24s and eight 25s, giving exact mean duration 412/17 ≈ 24.235294, jump density 17/412 ≈ 0.041262, and effective slope 841/412 ≈ 2.041262. On the tabulated transitions, the sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 34/34 without exception, and L_(pre)(1..43) climbs monotonically from 11 to 71.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| block-4-decay-width-7-at-reproduction-1.0.1.zip |  | `7837b3ac058960f93900c61723812abb4bb6bd2ac44c8cd2c2c37e5e9de247ca` | [Zenodo](https://zenodo.org/records/25551492/files/block-4-decay-width-7-at-reproduction-1.0.1.zip?download=1) |
| Jung_2026_block-4-decay-width-7-at.pdf |  | `e239f7d1a11b02e13b2769f00cac4a68957e207eac94f7fa8fa6d7418648374f` | [Zenodo](https://zenodo.org/records/25551492/files/Jung_2026_block-4-decay-width-7-at.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h146.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h146.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25551492](https://doi.org/10.5281/zenodo.25551492) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25537646](https://doi.org/10.5281/zenodo.25537646) |

## Cite

```bibtex
@misc{jung25537645,
  author = {Jung, Henry Chan},
  title = {Block-4 Decay to Width 7 at Order 955, Exact Tail Slope 841/412, and 34-for-34 Sign-Biconditional Feedback},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25551492}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
