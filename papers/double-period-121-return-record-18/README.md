# Double Period-121 Return, Record +18 Whiplash, Triple Reset Width Lres=23, and Fifth Pre-Jump Drop Through Order 2842

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25662540](https://doi.org/10.5281/zenodo.25662540) · [All versions: 10.5281/zenodo.25510459](https://doi.org/10.5281/zenodo.25510459) · [Zenodo record](https://zenodo.org/records/25662540)

**Keywords:** forward differences, exact rational verification, period-121 recurrence, period-145 macro-block, reset-width whiplash, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 2600 to m = 2842, adding ten jump transition pairs (o = 112, …, 121) whose outer brackets, interior probe points, and sampled next-gap clearance are certified, extending the recorded staircase to 122 recorded regimes (the initial regime plus 121 jumps; 120 complete plateau durations) across 6 ≤ m ≤ 2842 conditional on the window-contiguity and intermediate-order behaviour stated in Conjecture [conj:inter]. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. The new segment resolves the immediate rebound question after the second period-145 macro-block. First, the staircase returns directly to a double period-121 regime: Block 18 (m₁₁₆ − m₁₁₁ = 2721 − 2600 = 121, durations 25, 24⁴, L_(res)(112..116) = (23, 19, 16, 12, 6)) and Block 19 (m₁₂₁ − m₁₁₆ = 2842 − 2721 = 121, durations 25, 24⁴, L_(res)(117..121) = (23, 21, 17, 14, 8)), ending at the square index o = 121 = 11² and extending the macro-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121². Second, o = 112 (m = 2625) achieves a record single-jump whiplash of +18 in this recorded series (o ≤ 121) (L_(res): 5 → 23), followed by the second-largest whiplash +17 at o = 117 (m = 2746: 6 → 23), producing a triple maximum reset width L_(res) = 23 at o ∈ {106,112,117}. Third, the pre-jump window width drops strictly a fifth time at o = 114 (m = 2673: 120 → 119, ΔL_(pre) = −1) before climbing to flat plateaus 119³ and 122⁴. Across the 112-plateau tail 131 ≤ m ≤ 2841 (2711 orders: 89 × 24 + 23 × 25, gcd (2711,112) = 1), the exact reduced mean plateau duration is 2711/112 ≈ 24.205357, the jump density is 112/2711, the slope is 5534/2711, and the observed sign-biconditional pattern (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 112/112 on the recorded table. The verifier verify_h159.py uses pure-integer/rational arithmetic with zero floating-point operations, zero assert statements, a CLI guard (exit 2 on unknown arguments), and --negative boundary trap checks; a full single-core isolated run exceeds 240 s and was not re-executed to completion in v1.0.1.

Open question. New maximum L_(res)(122) = 24 at m = 2867? Preliminary probing (not certified by verify_h159.py) suggests D₁₂₁ = 25 (m = 2867, k = 5846) with a candidate window [6414, 6437] of width 24; whether this is a new maximum reset width awaits transition-pair certification of o = 122. Full transition-pair certification of o = 122 and Block 20 will test whether this heightened ceiling triggers a third period-145 macro-block.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_double-period-121-return-record-18.pdf |  | `b61ed6fc8cb3c10fe587768f620b879e290290a21b08c24d5a0c4afc8c90d31b` | [Zenodo](https://zenodo.org/records/25662540/files/Jung_2026_double-period-121-return-record-18.pdf?download=1) |
| double-period-121-return-record-18-reproduction-1.0.1.zip |  | `9a7f2e43ba9de57466938a30b619a460e13cc931cf2a2ca6503e4850f1d66ab7` | [Zenodo](https://zenodo.org/records/25662540/files/double-period-121-return-record-18-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h159.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h159.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25662540](https://doi.org/10.5281/zenodo.25662540) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510460](https://doi.org/10.5281/zenodo.25510460) |

## Cite

```bibtex
@misc{jung25510459,
  author = {Jung, Henry Chan},
  title = {Double Period-121 Return, Record +18 Whiplash, Triple Reset Width Lres=23, and Fifth Pre-Jump Drop Through Order 2842},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25662540}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
