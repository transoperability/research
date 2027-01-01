# Zero-Negative-Column Block-Triangular Determinants, the Odd-Parity Jump, and the Exact Global Diagonal Constant c*(r) for All r >= 2 on the Lorentz Cut-Cone Boundary

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-21 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25466814](https://doi.org/10.5281/zenodo.25466814) · [All versions: 10.5281/zenodo.25466813](https://doi.org/10.5281/zenodo.25466813) · [Zenodo record](https://zenodo.org/records/25466814)

**Keywords:** cut cone, Lorentz metric, weight height, global diagonal constant, block-triangular determinant, odd-parity jump, multi-positive partitions, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Resolving Open Question 1 of, we determine in exact closed form the global symmetric weight-height constant c^(*)(r):= sup_(d ≥ 2, s ≥ 2, q)H^(*)(d^(r); q)/max (rd, Q) on the Lorentz cut-cone boundary for every integer multiplicity r ≥ 2. Together with the sporadic small-r values c^(*)(2) = 3/5, c^(*)(3) = 3/7, and c^(*)(4) = 3/8, we prove that for all r ≥ 5, c^*(r) = (1)/(4) + (α(r 4))/(12 r), (α(0), α(1), α(2), α(3)) = (0, 5, 2, 3).A surprising arithmetic phenomenon drives the r ≡ 1 (mod 4) branch: whenever r and d are both odd, total balanced ∑_{i=1}^r u_i = 2(v_1 + v_2)at q = (2, 2) forces∑_{i=1}^r u_i ≥ r + 1, creating an odd-parity jump at d = 3 that lifts c^(*)(r) from the naive d = 2 level 1/4 + 3/(12r) to 1/4 + 5/(12r) (e.g., c^(*)(5) = 1/3 > 3/10 and c^(*)(9) = 8/27 > 5/18) and produces non-monotonic oscillations c^(*)(5) > c^(*)(9) > c^(*)(7) > c^(*)(6) > c^(*)(8). The entire upper-bound proof rests on two elementary closed-form determinant principles: (i) a zero-negative-column block-triangular lemma whose r × r positive block uses only orbits with b_(j) ∈ 0, q_(j) and yields the exact height H^(*)(d^(r); 2, 2) = ⌈dS(r, d)/4⌉ for all r ≥ 5, d ≥ 2 () as well as H^(*)(d⁶; 2, 3)/(6d) ≤ 1/4 < 5/18 for all d ≥ 2 (), and (ii) a single-unit concave-difference determinant with u₁ = 1 and magnitude2min(c_2 c_3, (d - c_2)(d - c_3))(d - 1)^{r - 1}_{j=1}^s (q_j - 1) > 0 that closes Q ≥ r at r ∈ {5, 6} (). All four theorems and the exact parity-jump witnesses are independently certified in exact rational arithmetic (5,800 checks, zero floats, zero failures).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-negative-column-block-triangular-determinants-reproduction-1.0.0.zip |  | `0c96c81cd2c47ba83a4614ed52f1ca878891a4c9a3438d5321fc2300d8fe6b4c` | [Zenodo](https://zenodo.org/records/25466814/files/zero-negative-column-block-triangular-determinants-reproduction-1.0.0.zip?download=1) |
| Jung_2026_zero-negative-column-block-triangular-determinants.pdf |  | `2e92110533eb8adff0231f89aebd19ea326cbad24d3a62e7b69dc3844fe30ca8` | [Zenodo](https://zenodo.org/records/25466814/files/Jung_2026_zero-negative-column-block-triangular-determinants.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `main.tex`, `verify_allrglobalconst.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_allrglobalconst.py` (-ISB, -ISBO): `ALL_AUDITS_PASS: checked=5800, failures=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466814](https://doi.org/10.5281/zenodo.25466814) |

## Cite

```bibtex
@misc{jung25466813,
  author = {Jung, Henry Chan},
  title = {Zero-Negative-Column Block-Triangular Determinants, the Odd-Parity Jump, and the Exact Global Diagonal Constant c*(r) for All r >= 2 on the Lorentz Cut-Cone Boundary},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25466814}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
