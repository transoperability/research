# Crossing Reset Width 30 Twice, Consecutive Period-121 Blocks, and Fifteen Pre-Jump Drops through Order 4294

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25512789](https://doi.org/10.5281/zenodo.25512789) · [All versions: 10.5281/zenodo.25512788](https://doi.org/10.5281/zenodo.25512788) · [Zenodo record](https://zenodo.org/records/25512789)

**Keywords:** forward differences, exact rational verification, reset width 30, period-121 macro-block, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 4052 to m = 4294, adding ten exact jump transition pairs (o = 172, …, 181) to cover 182 plateaus and 181 jumps across 6 ≤ m ≤ 4294. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Four structural milestones appear in the new segment. First, the reset window width breaks the L_(res) = 30 ceiling for the first time at o = 174 (m = 4125, [9232, 9261], whiplash +20 from 10 → 30) and hits L_(res) = 30 a second consecutive time at o = 179 (m = 4246, [9503, 9532], whiplash +18 from 12 → 30). Second, Blocks 33 and 34 both close as period-121 macro-blocks (m₁₇₃ − m₁₆₈ = 4100 − 3979 = 121, m₁₇₈ − m₁₇₃ = 4221 − 4100 = 121), extending the 34-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121⁴ → 145 → 121³, with Block 35 opening at L_(res) = (30, 27, 24). Third, the pre-jump window width crosses L_(pre) = 150 at o = 179 (148 → 152) and records its fourteenth and fifteenth strict −1 drops at o = 178 (m = 4221: 149 → 148) and o = 181 (m = 4294: 152 → 151). Fourth, across the 172-plateau tail 131 ≤ m ≤ 4293 (4163 orders: 137 × 24 + 35 × 25, gcd (4163,172) = 1), the exact reduced mean plateau duration is 4163/172 ≈ 24.203488, the jump density is 172/4163, the slope is 8498/4163 (differing from 247/121 by −3/503723), and the sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 172/172 without exception. All checks pass 5/5 in dual-mode pure-rational execution with zero floating-point operations and zero assert statements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| crossing-reset-width-30-twice-consecutive-reproduction-1.0.0.zip | 491,761 | `65e5ed551b0036808deb772d39083c4de3ab3bdbc786aa8e00c4c9295d317b77` | [Zenodo](https://zenodo.org/records/25512789/files/crossing-reset-width-30-twice-consecutive-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_crossing-reset-width-30-twice-consecutive.pdf](Jung_2026_crossing-reset-width-30-twice-consecutive.pdf) | 294,068 | `351a9d15217a8fc878e03e96c481d1a4c9d033505b5d0d7c06e815d579dd13ef` | [Zenodo](https://zenodo.org/records/25512789/files/Jung_2026_crossing-reset-width-30-twice-consecutive.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h165.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h165.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25512789](https://doi.org/10.5281/zenodo.25512789) |

## Cite

```bibtex
@misc{jung25512788,
  author = {Jung, Henry Chan},
  title = {Crossing Reset Width 30 Twice, Consecutive Period-121 Blocks, and Fifteen Pre-Jump Drops through Order 4294},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25512789}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
