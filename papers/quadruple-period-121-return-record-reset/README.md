# Quadruple Period-121 Return, Record Reset Widths 28 and 29, Cycle-Head Trough 12, and Eleventh Pre-Jump Drop Through Order 3810

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25672657](https://doi.org/10.5281/zenodo.25672657) · [All versions: 10.5281/zenodo.25511740](https://doi.org/10.5281/zenodo.25511740) · [Zenodo record](https://zenodo.org/records/25672657)

**Keywords:** forward differences, exact rational verification, period-121 return, period-145 macro-block, record reset width, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 3568 to m = 3810, adding ten certified transition pairs (o = 152, …, 161; outer brackets, interior probes, sampled next-gap clearance) to cover 162 recorded regimes (the initial regime plus 161 jumps; 160 complete plateau durations D₁, …, D₁₆₀) across 6 ≤ m ≤ 3810. A cycle-head trough is an index o with D_(o) = 25; 30 macro-blocks are closed through the trough at o = 157, and Block 31 (o = 158, …) is in progress. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. Three structural milestones appear in the new segment. First, following the third period-145 macro-block, the staircase completes a quadruple period-121 return: Block 29 (m₁₅₂ − m₁₄₇ = 3592 − 3471 = 121, durations 25, 24⁴, L_(res) = (27, 24, 21, 16, 11)) and Block 30 (m₁₅₇ − m₁₅₂ = 3713 − 3592 = 121, durations 25, 24⁴, L_(res) = (28, 25, 21, 17, 12)), extending the 30-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121⁴ → 145 → 121⁴. Second, the maximum reset width breaks twice more on consecutive cycles—L_(res)(153) = 28 (m = 3617, +17 whiplash from 11) and L_(res)(158) = 29 (m = 3738, +17 whiplash from 12)—completing three consecutive record openings (27 → 28 → 29), while the cycle-head trough reaches a new all-time high L_(res)(157) = 12 (m = 3713), surpassing L_(res)(131) = 11. Third, the pre-jump window width records its eleventh strict −1 drop at o = 161 (m = 3810: 143 → 142). Across the 152-plateau tail 131 ≤ m ≤ 3809 (3679 orders: 121 × 24 + 31 × 25, gcd (3679,152) = 1), the exact reduced mean plateau duration is 3679/152 ≈ 24.203947, the jump density is 152/3679, the slope is 7510/3679 (differing from 247/121 by −3/445159), and the sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 152/152 without exception. Verification script verify_h163.py uses pure-integer/rational arithmetic with zero floating-point operations, zero assert statements, and a CLI argument guard (exit 2 on unknown arguments); note that a full single-core isolated run exceeds 240 s and was not re-executed to completion in v1.0.1.

Open question. Does trough L_(res)(157) = 12 trigger a fourth period-145 macro-block at o = 163? Exactly like L_(res)(131) = 11 preceded Block 26 (period 145), Block 31 opens from an even higher trough L_(res)(157) = 12 and sits at L_(res)(161) = 19 after four steps. Extending to o = 162 and o = 163 will test whether Block 31 yields a fourth period-145 macro-block and crosses m = 4000 shortly thereafter.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quadruple-period-121-return-record-reset.pdf |  | `3d0ee641e786d6070c8627a15510472fe06402868ecfa611f3cefcd9159b500b` | [Zenodo](https://zenodo.org/records/25672657/files/Jung_2026_quadruple-period-121-return-record-reset.pdf?download=1) |
| quadruple-period-121-return-record-reset-reproduction-1.0.2.zip |  | `240d32327f5cf012a6a1684d15d16830ea3f611fbde7149c60fc6cc003dd10d0` | [Zenodo](https://zenodo.org/records/25672657/files/quadruple-period-121-return-record-reset-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h163.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h163.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672657](https://doi.org/10.5281/zenodo.25672657) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25640779](https://doi.org/10.5281/zenodo.25640779) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25511742](https://doi.org/10.5281/zenodo.25511742) |

## Cite

```bibtex
@misc{jung25511740,
  author = {Jung, Henry Chan},
  title = {Quadruple Period-121 Return, Record Reset Widths 28 and 29, Cycle-Head Trough 12, and Eleventh Pre-Jump Drop Through Order 3810},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25672657}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
