# Tabulated Triple Period-121 Lock-In (73 -> 97^3 -> 121^3) at Order 883, Reset Width 13 (Largest Through o=40), and 31-for-31 Sign-Biconditional Feedback

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25606174](https://doi.org/10.5281/zenodo.25606174) · [All versions: 10.5281/zenodo.25537552](https://doi.org/10.5281/zenodo.25537552) · [Zenodo record](https://zenodo.org/records/25606174)

**Keywords:** forward differences, exact rational verification, complete monotonicity, Hausdorff moment sequence, period-121 lock-in, plateau staircase, sign-biconditional feedback, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Using pure-integer binary-splitting rational arithmetic with zero floating-point operations, verify_h145.py checks the m = 6 boundary window (full interior [8, 16]) and the 40 tabulated pre-jump and reset windows (81 orders in total out of 878 orders in 6 ≤ m ≤ 883, spanning m₁ = 10 to m₄₀ = 883, crossing o = 40 and c = 2000): outer positivity, endpoints and midpoint nonpositive (233 of 1960 interior c values), and next-gap clearance 𝒜(m, k + 1, c) > 0 at sampled c. Intermediate orders between jumps (797 orders), untested window interiors (1727 interior c values), completeness of the tabulated jump list J₄₀ = (m₁, …, m₄₀), and maximality of k^(*)(m) are not certified by this script. On J₄₀, three newly added transitions beyond m = 810—at o = 38 (m = 834, D₃₇ = 24, L_(res) = 7), o = 39 (m = 858, D₃₈ = 24, L_(res) = 3), and o = 40 (m = 883, D₃₉ = 25, L_(res) = 13)—complete triple period-121 lock-in, forming the tabulated staircase 73 → 97³ → 121³ with cycle heads m₂₄ = 495, m₂₉ = 616, m₃₄ = 737, and m₃₉ = 858. All six saturated-tail cycle heads after m₁₂ land at or below L_(res) ≤ 4 ((1, 2, 4, 3, 2, 3)). At o = 40 (m = 883), the recorded reset window attains the largest width through o = 40 at L_(res)(40) = 13 while tying the +10 jump (3 → 13); later records in this series report larger widths at higher orders (e.g., L_(res) = 19 through m = 1657). Across the 31-plateau saturated tail 9 ≤ o ≤ 39 (752 orders 131 ≤ m ≤ 882), there are twenty-three 24s and eight 25s (mean duration 752/31 ≈ 24.258065, effective slope 1535/752 ≈ 2.041223), and the sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 31/31 without exception.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| triple-period-121-lock-73-97-reproduction-1.0.3.zip |  | `cb4459a320a2951eb5710d89d4c6bb141abd35e8095589d049565e4f600e93d0` | [Zenodo](https://zenodo.org/records/25606174/files/triple-period-121-lock-73-97-reproduction-1.0.3.zip?download=1) |
| Jung_2026_triple-period-121-lock-73-97.pdf |  | `3b2c8a8ccd1a083e8587400a87facb57af425ae25bbe39cd4da1017853600c29` | [Zenodo](https://zenodo.org/records/25606174/files/Jung_2026_triple-period-121-lock-73-97.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h145.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h145.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25606174](https://doi.org/10.5281/zenodo.25606174) |
| 1.0.2 | 2026-12-24 | [10.5281/zenodo.25573407](https://doi.org/10.5281/zenodo.25573407) |
| 1.0.1 | 2026-12-23 | [10.5281/zenodo.25551474](https://doi.org/10.5281/zenodo.25551474) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25537553](https://doi.org/10.5281/zenodo.25537553) |

## Cite

```bibtex
@misc{jung25537552,
  author = {Jung, Henry Chan},
  title = {Tabulated Triple Period-121 Lock-In (73 -> 97^3 -> 121^3) at Order 883, Reset Width 13 (Largest Through o=40), and 31-for-31 Sign-Biconditional Feedback},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25606174}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
