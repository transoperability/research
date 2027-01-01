# Quadruple Period 121 Return, Centennial Jump o=100, Twin +1 Shifted Blocks, Periodic Pre-Jump Drops, and Reset Width 22 Through Order 2359

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25510150](https://doi.org/10.5281/zenodo.25510150) · [All versions: 10.5281/zenodo.25510149](https://doi.org/10.5281/zenodo.25510149) · [Zenodo record](https://zenodo.org/records/25510150)

**Keywords:** forward differences, exact rational verification, period-121 lock-in, centennial jump, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 2117 to m = 2359, adding ten exact jump transition pairs (o = 92, …, 101) to cover 102 plateaus and 101 jumps across 6 ≤ m ≤ 2359, passing the centennial jump o = 100 at m = 2334. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. The new segment uncovers four structural features. First, the return to period 121 after the transient period-145 block persists through Blocks 14 and 15 (m₉₅ − m₉₀ = 121 and m₁₀₀ − m₉₅ = 121), extending the macro-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁴. Second, the reset widths of Blocks 14 and 15 form an exact twin +1 pointwise shift: L_(res)(91..95) = (21, 18, 16, 12, 7) and L_(res)(96..100) = (22, 19, 17, 13, 8), sharing the identical step sequence (−3, −2, −4, −5). Third, the pre-jump window width drops strictly a third time at o = 93 (m = 2165: 108 → 107, ΔL_(pre) = −1), revealing exact +4 index spacing (o = 85, 89, 93) and +3 height spacing (102,105,108), followed by a triple flat 107³ (o = 93..95) and a quadruple flat 110⁴ (o = 96..99). Fourth, L_(res) attains a new all-time maximum 22 at o = 96 (m = 2238, crossing c = 5000) and ties it at o = 101 (m = 2359, L_(pre)(101) = 113). Across the 92-plateau tail 131 ≤ m ≤ 2358 (2228 orders: 72 × 24 + 20 × 25, gcd (2228, 92) = 4), the exact reduced mean plateau duration is 557/23 ≈ 24.217391, the jump density is 23/557, the slope is 1137/557, and the sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 92/92 without exception. All checks pass 5/5 in dual-mode pure-rational execution with zero floating-point operations and zero assert statements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quadruple-period-121-return-centennial-jump.pdf |  | `37267ef4ff6001ab87509cfe0f7b9e0b4b10ade1561f54f23492744a6026fcd0` | [Zenodo](https://zenodo.org/records/25510150/files/Jung_2026_quadruple-period-121-return-centennial-jump.pdf?download=1) |
| quadruple-period-121-return-centennial-jump-reproduction-1.0.0.zip |  | `c7c75fe970337131d8a0bceaeeeb0dfb1dd2445aa40800b38a86fcaf5aece798` | [Zenodo](https://zenodo.org/records/25510150/files/quadruple-period-121-return-centennial-jump-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h157.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h157.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510150](https://doi.org/10.5281/zenodo.25510150) |

## Cite

```bibtex
@misc{jung25510149,
  author = {Jung, Henry Chan},
  title = {Quadruple Period 121 Return, Centennial Jump o=100, Twin +1 Shifted Blocks, Periodic Pre-Jump Drops, and Reset Width 22 Through Order 2359},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25510150}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
