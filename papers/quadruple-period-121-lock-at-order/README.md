# Quadruple Period-121 Lock-In at Order 979, Record +11 Reset Whiplash at Order 1004, and Exact Tail Slope 198/97

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-25 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25607188](https://doi.org/10.5281/zenodo.25607188) · [All versions: 10.5281/zenodo.25546855](https://doi.org/10.5281/zenodo.25546855) · [Zenodo record](https://zenodo.org/records/25607188)

**Keywords:** finite differences, exact rational arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT, quadruple period-121 lock-in

## Abstract

We certify the exact rational blow-up defect ratio sequence across all 999 integer orders 6 ≤ m ≤ 1004 (crossing m = 1000 and k = 2000) using pure-integer dyadic interval arithmetic with exact binary-splitting fallback and zero floating-point operations. Writing W(d, a) = C(d + a − 1, a) − d, g_(c)(a) = W(c + 1, a)/W(c, a), and f_(d, c)(a) = W(d, a)/W(c, a), the index k^(*)(m) for (−1)^(m)Δ^(m)(kg_(c) + f_(c − k, c))(2) ≤ 0 satisfies k^(*)(m) = 2m − 10 + o(m) with o(m) ∈ {0, …, 45}, jumping 45 times from m₁ = 10 to m₄₅ = 1004, with maximality certified within the scanned (k, c) ranges. Two transitions beyond m = 955 settle the knife-edge at m₄₄ = 979: at o = 44 (m = 979, D₄₃ = 24), L_(res) drops by −4 from 7 to 3 (completing quadruple period-121 lock-in, 73 → 97³ → 121⁴); at o = 45 (m = 1004, D₄₄ = 25), L_(res) rebounds to a maximum width L_(res)(45) = 14 via a +11 whiplash jump (3 → 14). Across the 36-plateau saturated tail 9 ≤ o ≤ 44 (873 orders 131 ≤ m ≤ 1003), there are twenty-seven 24s and nine 25s (9/36 = 1/4), yielding mean duration 97/4 = 24.25, jump density 4/97 ≈ 0.041237, and effective tail slope 198/97 ≈ 2.041237—also attained from m = 131 at m = 616,713,810, and 907. The sign biconditional D_(o) = 25 ⇔ ΔL_(res)(o) > 0 holds 36/36 without exception, and L_(pre)(1..45) climbs monotonically from 11 to 73.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_quadruple-period-121-lock-at-order.pdf |  | `3ae85e5d46886244833e7cf0371bcb900e4b1c1f6a637b91923cd81e142f8efa` | [Zenodo](https://zenodo.org/records/25607188/files/Jung_2026_quadruple-period-121-lock-at-order.pdf?download=1) |
| quadruple-period-121-lock-at-order-reproduction-1.0.2.zip |  | `efdf2bee1598c49633ed90b0f1498f43209a77fe73012b82fd225d1eba4ff2d7` | [Zenodo](https://zenodo.org/records/25607188/files/quadruple-period-121-lock-at-order-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h147.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h147.py` (-ISB, -ISBO): `SUMMARY: 6/6 checks PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25607188](https://doi.org/10.5281/zenodo.25607188) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25585659](https://doi.org/10.5281/zenodo.25585659) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25546856](https://doi.org/10.5281/zenodo.25546856) |

## Cite

```bibtex
@misc{jung25546855,
  author = {Jung, Henry Chan},
  title = {Quadruple Period-121 Lock-In at Order 979, Record +11 Reset Whiplash at Order 1004, and Exact Tail Slope 198/97},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25607188}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
