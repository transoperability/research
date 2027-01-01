# Triangular Block-5 Decay 14 → 13 → 11 → 8 at Order 1076, Exact Tail Slope 643/315, and 39-for-39 Sign-Biconditional Feedback

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25619499](https://doi.org/10.5281/zenodo.25619499) · [All versions: 10.5281/zenodo.25547283](https://doi.org/10.5281/zenodo.25547283) · [Zenodo record](https://zenodo.org/records/25619499)

**Keywords:** alternating finite differences, complete monotonicity, exact rational arithmetic, binary splitting, transition windows, triangular decay, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We extend exact rational probe certification of the blow-up defect ratio staircase (series-internal terminology for the ratio pair (g_(c), f_(c − k, c)) defined below) to m₄₈ = 1076 (crossing L_(pre) = 75 and c = 2400) using pure-integer iterative-binomial binary-splitting arithmetic with zero floating-point operations. Writing W(d, a) = C(d + a − 1, a) − d, the largest index found k^(*)(m) carrying a probed bracket for (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) ≤ 0 satisfies k^(*)(m) = 2m − 10 + o(m) with o(m) ∈ {0, …, 48} at the 48 probed jump orders from m₁ = 10 to m₄₈ = 1076: window endpoints, midpoint, and outer neighbours carry the claimed signs and the next gap k + 1 clears at three probes. Window interiors beyond the probes, k ≥ k^(*) + 2, and non-jump orders are not certified here. Three newly probed transitions beyond m = 1004—at o = 46 (m = 1028, D₄₅ = 24, L_(res) = 13), o = 47 (m = 1052, D₄₆ = 24, L_(res) = 11), and o = 48 (m = 1076, D₄₇ = 24, L_(res) = 8)—track an exact triangular decay 14 → 13 → 11 → 8 (consecutive differences −1, −2, −3) from the largest reset width seen up to o = 48, L_(res)(45) = 14. Continuing that progression by −4 at o = 49 (m₄₉ = 1100) drives L_(res)(49) directly onto the trough level 4, framing a conditional test of quintuple period-121 lock-in (121⁵) versus expansion to period 145. Across the 39-plateau saturated tail 9 ≤ o ≤ 47 (945 orders 131 ≤ m ≤ 1075), there are exactly thirty 24s and nine 25s, giving exact mean duration 315/13 ≈ 24.230769, jump density 13/315 ≈ 0.041270, and effective tail slope 643/315 ≈ 2.041270. The sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 39/39 without exception, and L_(pre)(1..48) climbs monotonically from 11 to 75.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_triangular-block-5-decay-14-13.pdf |  | `28f93e29b00fc8a6e5ca0f3c6876dd8219633b1475b9600687094ef9fbbf1baa` | [Zenodo](https://zenodo.org/records/25619499/files/Jung_2026_triangular-block-5-decay-14-13.pdf?download=1) |
| triangular-block-5-decay-14-13-reproduction-1.0.3.zip |  | `a88ce2299a0c847299b439820b6eb423fb91a6e212131abdd414bc2efbbf1fb2` | [Zenodo](https://zenodo.org/records/25619499/files/triangular-block-5-decay-14-13-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h148.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h148.py` (-ISB, -ISBO): `SUMMARY: 5/5 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25619499](https://doi.org/10.5281/zenodo.25619499) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25615575](https://doi.org/10.5281/zenodo.25615575) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25547284](https://doi.org/10.5281/zenodo.25547284) |

## Cite

```bibtex
@misc{jung25547283,
  author = {Jung, Henry Chan},
  title = {Triangular Block-5 Decay 14 → 13 → 11 → 8 at Order 1076, Exact Tail Slope 643/315, and 39-for-39 Sign-Biconditional Feedback},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25619499}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
