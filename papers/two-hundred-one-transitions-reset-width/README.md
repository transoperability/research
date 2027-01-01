# Two Hundred One Transitions: Reset Width 31, Pre-Jump Width 160, and Triple Period-121 Return through Order 4778

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25671352](https://doi.org/10.5281/zenodo.25671352) · [All versions: 10.5281/zenodo.25513850](https://doi.org/10.5281/zenodo.25513850) · [Zenodo record](https://zenodo.org/records/25671352)

**Keywords:** forward differences, exact rational verification, reset width 31, pre-jump width 160, period-121 macro-block, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 4536 to m = 4778, crossing the o = 200 jump-transition landmark (m₂₀₀ = 4754) and covering 202 plateaus and 201 jump transition pairs across 6 ≤ m ≤ 4778, certified at the jump pairs (outer positive brackets, interior probe points, and sampled next-gap clearance); intermediate non-jump orders remain Conjecture [conj:inter]. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Four milestones emerge in the new segment (o = 192, …, 201). First, at o = 200 (m = 4754, D₁₉₉ = 25), both window widths reach new all-time records simultaneously: the reset window attains L_(res) = 31 for the first time ([10642, 10672], a +20 whiplash from 11), and the pre-jump window reaches L_(pre) = 160 ([10575, 10734]). Second, L_(res) = 30 occurs a third time at o = 195 (m = 4633, [10371, 10400], +20 from 10). Third, Blocks 37 and 38 both close as period-121 macro-blocks (4487 → 4608 and 4608 → 4729), producing a triple period-121 return after the fifth period-145 block and extending the 38-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121⁴ → 145 → 121³ → 145 → 121³. Fourth, the pre-jump window records its nineteenth strict −1 drop at o = 194 (m = 4608: 156 → 155). Across the 192-plateau tail 131 ≤ m ≤ 4777 (4647 orders: 153 × 24 + 39 × 25, gcd (4647,192) = 3), the exact mean plateau duration is the terminating dyadic rational 1549/64 = 24.203125, jump density is 64/1549, slope is 3162/1549 (differing from 247/121 by −1/187429), and the sign-biconditional feedback law holds 192/192 without exception. The --quick replay (ten new transitions, start boundary, structural checks) passes 5/5 in dual-mode pure-rational execution with zero floating-point operations and zero assert statements; the full 201-transition replay was not re-executed in this revision.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-hundred-one-transitions-reset-width-reproduction-1.0.2.zip |  | `0aff68d40de4e0dd66c83ca8acf4fc69c2a144ab00026ecd85ac547260657e60` | [Zenodo](https://zenodo.org/records/25671352/files/two-hundred-one-transitions-reset-width-reproduction-1.0.2.zip?download=1) |
| Jung_2026_two-hundred-one-transitions-reset-width.pdf |  | `4769168dc74b0440584c791842dbce7b2b08725b15f0f4f3ca3aad60117cb57d` | [Zenodo](https://zenodo.org/records/25671352/files/Jung_2026_two-hundred-one-transitions-reset-width.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h167.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h167.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25671352](https://doi.org/10.5281/zenodo.25671352) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25636879](https://doi.org/10.5281/zenodo.25636879) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25513851](https://doi.org/10.5281/zenodo.25513851) |

## Cite

```bibtex
@misc{jung25513850,
  author = {Jung, Henry Chan},
  title = {Two Hundred One Transitions: Reset Width 31, Pre-Jump Width 160, and Triple Period-121 Return through Order 4778},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25671352}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
