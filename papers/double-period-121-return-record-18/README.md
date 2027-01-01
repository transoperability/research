# Double Period-121 Return, Record +18 Whiplash, Triple Reset Width Lres=23, and Fifth Pre-Jump Drop Through Order 2842

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-22 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25510460](https://doi.org/10.5281/zenodo.25510460) · [All versions: 10.5281/zenodo.25510459](https://doi.org/10.5281/zenodo.25510459) · [Zenodo record](https://zenodo.org/records/25510460)

**Keywords:** forward differences, exact rational verification, period-121 recurrence, period-145 macro-block, reset-width whiplash, non-monotone pre-jump window, plateau staircase, dyadic enclosure, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend the breakdown-staircase verification for the sign of the alternating forward difference (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) from order m = 2600 to m = 2842, adding ten exact jump transition pairs (o = 112, …, 121) to cover 122 plateaus and 121 jumps across 6 ≤ m ≤ 2842. Every jump pair satisfies the linear offset law k_(pre) = 2(m − 1) − 10 + (o − 1) and k_(res) = 2m − 10 + o with outer positive brackets, interior nonpositive probe points, and sampled next-gap clearance verified in pure integer arithmetic using dyadic floor/ceil enclosures and recursive binary-splitting fallback. The new segment resolves the immediate rebound question after the second period-145 macro-block. First, the staircase returns directly to a double period-121 regime: Block 18 (m₁₁₆ − m₁₁₁ = 2721 − 2600 = 121, durations 25, 24⁴, L_(res)(112..116) = (23, 19, 16, 12, 6)) and Block 19 (m₁₂₁ − m₁₁₆ = 2842 − 2721 = 121, durations 25, 24⁴, L_(res)(117..121) = (23, 21, 17, 14, 8)), ending at the square index o = 121 = 11² and extending the macro-block sequence to 73 → 97³ → 121¹⁰ → 145 → 121⁵ → 145 → 121². Second, o = 112 (m = 2625) achieves an all-time record single-jump whiplash of +18 (L_(res): 5 → 23), followed by the second-largest whiplash +17 at o = 117 (m = 2746: 6 → 23), producing a triple maximum reset width L_(res) = 23 at o ∈ {106,112,117}. Third, the pre-jump window width drops strictly a fifth time at o = 114 (m = 2673: 120 → 119, ΔL_(pre) = −1) before climbing to flat plateaus 119³ and 122⁴. Across the 112-plateau tail 131 ≤ m ≤ 2841 (2711 orders: 89 × 24 + 23 × 25, gcd (2711,112) = 1), the exact reduced mean plateau duration is 2711/112 ≈ 24.205357, the jump density is 112/2711, the slope is 5534/2711, and the sign-biconditional feedback law (D_(o) = 25 ⇔ ΔL_(res)(o) > 0) holds 112/112 without exception. All checks pass 5/5 in dual-mode pure-rational execution with zero floating-point operations and zero assert statements.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_double-period-121-return-record-18.pdf](Jung_2026_double-period-121-return-record-18.pdf) | 342,104 | `892fbed5de0cf94a166c559a814303ddf719b3ade420410acdfdb42789577f09` | [Zenodo](https://zenodo.org/records/25510460/files/Jung_2026_double-period-121-return-record-18.pdf?download=1) |
| double-period-121-return-record-18-reproduction-1.0.0.zip | 578,519 | `a66c94a1669b8a7e92171e82a4671e3d35f9a7f424144f6e2c77cc1ad6edbd35` | [Zenodo](https://zenodo.org/records/25510460/files/double-period-121-return-record-18-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h159.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h159.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510460](https://doi.org/10.5281/zenodo.25510460) |

## Cite

```bibtex
@misc{jung25510459,
  author = {Jung, Henry Chan},
  title = {Double Period-121 Return, Record +18 Whiplash, Triple Reset Width Lres=23, and Fifth Pre-Jump Drop Through Order 2842},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25510460}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
