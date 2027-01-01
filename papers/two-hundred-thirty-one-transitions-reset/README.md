# Two Hundred Thirty-One Transitions: Reset Widths 34 and 35, Pre-Jump Width 173, and Quadruple Period-121 Return

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25647530](https://doi.org/10.5281/zenodo.25647530) · [All versions: 10.5281/zenodo.25536678](https://doi.org/10.5281/zenodo.25536678) · [Zenodo record](https://zenodo.org/records/25647530)

**Keywords:** forward differences, exact rational verification, reset width 34, reset width 35, pre-jump width 173, order 5504, period-121 macro-block, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 5262 to m = 5504, crossing the m = 5500 landmark at o = 231 (m₂₃₁ = 5504) and covering 232 recorded plateaus and 231 transition pairs across 6 ≤ m ≤ 5504, each certified at the outer brackets, three interior probe points, and sampled next-gap clearance; exhaustiveness over intermediate orders remains Conjecture [conj:inter]. Here the “reset widths” 34 and 35 denote recorded bracket-span lengths L_(res)(o) = c_(max) − c_(min) + 1 between positive outer brackets (interior continuity is probe-checked only). Every listed transition pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o, verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Five milestones emerge in the new segment (o = 222, …, 231). First, the reset bracket-span posts two consecutive all-time records: L_(res)(226) = 34 (m = 5383, [12051, 12084], +21 whiplash from 13) and L_(res)(231) = 35 (m = 5504, [12322, 12356], +21 whiplash from 14). Second, Block 44 closes at o = 230 (m = 5479) with the all-time highest cycle-head trough L_(res)(230) = 14 ([12276, 12289]), strictly surpassing the tied troughs L_(res)(204) = L_(res)(225) = 13. Third, the pre-jump span crosses c = 12000 at o = 224 (12039) and L_(pre) = 170 at o = 226 (171), reaching an all-time maximum L_(pre)(231) = 173 ([12250, 12422]), while recording three more strict −1 drops at regular 3-step intervals o = 222,225,228 (27 cumulative drops). Fourth, Blocks 43 and 44 (5237 → 5358 and 5358 → 5479) both close as period-121 macro-blocks, completing a quadruple period-121 return after the sixth period-145 block and extending the 44-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121⁴ → 145 → 121³ → 145 → 121⁴ → 145 → 121⁴. Across the 222-plateau tail 131 ≤ m ≤ 5503 (5373 orders: 177 × 24 + 45 × 25, gcd (5373,222) = 3), the exact mean plateau duration is 1791/74 ≈ 24.202703, jump density is 74/1791 ≈ 0.041318, slope is 3656/1791 ≈ 2.041318 (differing from 247/121 by −1/216711), and the sign-biconditional feedback law holds 222/222 without exception. In v1.0.2, structural Checks 3–5 (including full 44-block reconstruction and unique trough 14), the built-in negative control, and strict CLI rejection pass in pure-rational execution with zero floating-point operations and zero assert statements; the unchanged full 231-pair Checks 1–2 are documented separately in Section 3.

Open question. Does Block 45 close as the seventh period-145 macro-block (extending the inter-145 gap sequence (10, 5, 4, 4, 3, 4, 4)) and reach L_(res) = 36? Separately, does Conjecture (in the paper) hold exhaustively for every intermediate order m_(o) < m < m_(o + 1)? Start here. The smallest open cases are o = 232 (m ≥ 5505, resuming from (5504,231, 11226, 12250, 12422, 11229, 12322, 12356)) and the first intermediate non-jump order m = 7. Reuse verify_h170.py in the companion ZIP (supporting --checks-345 for …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| two-hundred-thirty-one-transitions-reset-reproduction-1.0.2.zip |  | `5b257d0613d5717185e18d8c7e8492e39ace3c942e4d8d3ebd87abdc9f5111e5` | [Zenodo](https://zenodo.org/records/25647530/files/two-hundred-thirty-one-transitions-reset-reproduction-1.0.2.zip?download=1) |
| Jung_2026_two-hundred-thirty-one-transitions-reset.pdf |  | `104fc233088f53d092ce17d8d7a12c66d3b6749d1cf462912d2c105b29403bfd` | [Zenodo](https://zenodo.org/records/25647530/files/Jung_2026_two-hundred-thirty-one-transitions-reset.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h170.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h170.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25647530](https://doi.org/10.5281/zenodo.25647530) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25536679](https://doi.org/10.5281/zenodo.25536679) |

## Cite

```bibtex
@misc{jung25536678,
  author = {Jung, Henry Chan},
  title = {Two Hundred Thirty-One Transitions: Reset Widths 34 and 35, Pre-Jump Width 173, and Quadruple Period-121 Return},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25647530}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
