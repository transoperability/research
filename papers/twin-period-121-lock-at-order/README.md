# Twin Period-121 Lock-In at Order 737, 25-for-25 Sign-Biconditional Feedback, and Trough-Threshold Consistency

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-24 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25584630](https://doi.org/10.5281/zenodo.25584630) · [All versions: 10.5281/zenodo.25538677](https://doi.org/10.5281/zenodo.25538677) · [Zenodo record](https://zenodo.org/records/25584630)

**Keywords:** blow-up defect ratios, alternating finite differences, exact rational arithmetic, complete monotonicity, Hausdorff, period-121 lock-in, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We certify the blow-up defect ratio sign sequence across all 732 consecutive orders 6 ≤ m ≤ 737 (crossing m = 700 and k = 1400) using pure-integer fixed-point arithmetic (2⁻¹⁶⁰⁰ grid, exact error bound < m + 1 units, zero fallbacks) paired with exact integer binary-splitting Fraction verification at m = 6 and all 34 jump pairs, with zero floating-point operations; maximality of k^(*)(m) is checked only in the search band k + 1 with c ∈ [max (k + 4, c_(mid) − 12), c_(mid) + 13] (larger k and c outside this band are not excluded here). Writing W(d, a) = C(d + a − 1, a) − d, the largest admissible index k^(*)(m) found in this band for (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) ≤ 0 satisfies k^(*)(m) = 2m − 10 + o(m) with o(m) ∈ {0, …, 34}, jumping 34 times from m₁ = 10 to m₃₄ = 737. Three newly certified transitions beyond m = 665—at o = 32 (m = 689, D₃₁ = 24, L_(res) = 9), o = 33 (m = 713, D₃₂ = 24, L_(res) = 6), and o = 34 (m = 737, D₃₃ = 24, L_(res) = 2)—confirm exact twin period-121 lock-in: a second consecutive five-plateau block (25, 24, 24, 24, 24) locks m₂₄ = 495, m₂₉ = 616, and m₃₄ = 737 at exact spacing 121 = 25 + 4 ⋅ 24 (exact block slope 247/121 ≈ 2.041322). The saturated tail now forms the clean staircase 73 → 97³ → 121². Crucially, both 121-order blocks require exactly four 24-order decay steps from peak 11 down to a deep trough L_(res) ≤ 4 (11 → 9 → 8 → 6 → 3 and 11 → 10 → 9 → 6 → 2), consistent with the trough-threshold pattern (L_(res) ≤ 4 at every cycle head so far); no mechanism deriving the threshold is proved here. Across all 25 tail plateaus (606 orders 131 ≤ m ≤ 736), the sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 25/25 without exception (exact tail slope 1237/606 ≈ 2.041254).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| twin-period-121-lock-at-order-reproduction-1.0.3.zip |  | `56b7bf62ea8515623beceed0baa33aaeaac3e2d16185312c8c23931c06115fa0` | [Zenodo](https://zenodo.org/records/25584630/files/twin-period-121-lock-at-order-reproduction-1.0.3.zip?download=1) |
| Jung_2026_twin-period-121-lock-at-order.pdf |  | `dd5ac4fb3020af1033d54a9bd0dce13e04c29eb48ef8e9739f4018c6e2b593cc` | [Zenodo](https://zenodo.org/records/25584630/files/Jung_2026_twin-period-121-lock-at-order.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_allorders_h143.py`, `verify_h143.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_allorders_h143.py` (-ISB, -ISBO): `SUMMARY: 3/3 checks PASSED`
- `verify_h143.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-24 | [10.5281/zenodo.25584630](https://doi.org/10.5281/zenodo.25584630) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25567308](https://doi.org/10.5281/zenodo.25567308) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25558208](https://doi.org/10.5281/zenodo.25558208) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25538678](https://doi.org/10.5281/zenodo.25538678) |

## Cite

```bibtex
@misc{jung25538677,
  author = {Jung, Henry Chan},
  title = {Twin Period-121 Lock-In at Order 737, 25-for-25 Sign-Biconditional Feedback, and Trough-Threshold Consistency},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25584630}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
