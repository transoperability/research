# A Zero-Branch Mean-Free Dual-Floor Envelope for Bounded Third Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-27 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25680068](https://doi.org/10.5281/zenodo.25680068) · [All versions: 10.5281/zenodo.25512946](https://doi.org/10.5281/zenodo.25512946) · [Zenodo record](https://zenodo.org/records/25680068)

**Keywords:** moment problem, skewness, MAD, duality, floor collapse, B2AGI, Transoperability, Theory of Transoperability, ToT, mean absolute deviation, third central moment, piecewise-quadratic duality

## Abstract

For a centered random variable Y = X − μ supported on [−L, R] (L + R = 1, L, R > 0) with mean absolute deviation d = 𝔼|Y| ∈ (0, 2LR] and variance v = 𝔼[Y²] ∈ [v_(min)(L, d), d/2] (where v_(min)(L, d) = d² iff d ≤ min (L, R)), the existing one-parameter dual width envelope W_(kc)(L, d, v) vanishes at the upper ceiling v = d/2 but in general remains strictly positive at the lower floor v = d². Introducing the centered squared-deviation dual family ψ_(δ)(y) = d²y + λ(δ)(|y|−d)² + δ with λ(δ) = R + 2d + d⁴/δ (δ > 0) yields an unconditional, single-expression upper bound U_fl(L,d,v) = (R+2d)(v-d^2) + 2d^2√(v-d^2) on the entire feasible trapezoid 𝒯_(L). Summing with its mirror U_(fl)(R, d, v) cancels L and R identically with zero branch thresholds: W_fl(d,v) = (1+4d)(v-d^2) + 4d^2√(v-d^2). This bound vanishes exactly at v = d² (all 23/23 eligible benchmark pairs, i.e., those with d ≤ min (L, R)) and is asymptotically sharp as v → d²⁺ when d < min (L, R). Across the 1,150 distinct points of the 1,230-entry benchmark grid of (80 duplicates arise from two collapsed slices), W_(fl) strictly beats W_(kc) on 591/1,150 distinct points (51.4%; 671/1,230 raw) and strictly beats the Cauchy–Schwarz cap W_cs = 2(M+d)√(v(v-d^2)) (M = max (L, R)) on 661/1,150 (57.5%; 701/1,230 raw). In the combined three-way envelope W_(tri) = min (W_(kc), W_(cs), W_(fl)), W_(fl) is the strict winner on 434/1,150 distinct points (37.7%) plus 23 ties at v = d² (474 strict plus 63 ties on the raw 1,230-entry grid), alongside W_(kc) (521) and W_(cs) (172). All inequalities and grid comparisons are certified by exact rational interval arithmetic with zero ambiguity.

Open question. Open Question. Since the leading √(v-d^2) coefficient 4d² is already asymptotically optimal by Remark (in the paper)(i), can the quadratic coefficient (1 + 4d) be reduced by adding a free linear term α(|y|−d) (which has zero expectation since 𝔼|Y| = d) to obtain a closed-form algebraic envelope that dominates W_(fl) and W_(cs) across the lower half of 𝒯_(L)?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-branch-mean-free-dual-floor-reproduction-1.0.7.zip |  | `fc343c28169a6d46eec03af782f48ad34fa0db2001411d5e71fb60344aa8e12b` | [Zenodo](https://zenodo.org/records/25680068/files/zero-branch-mean-free-dual-floor-reproduction-1.0.7.zip?download=1) |
| Jung_2026_zero-branch-mean-free-dual-floor.pdf |  | `e3d6d63dd1dc1c308c13e8f3da89d4dc0d0b7302fc725b168842272cfc0010b2` | [Zenodo](https://zenodo.org/records/25680068/files/Jung_2026_zero-branch-mean-free-dual-floor.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_floor_dual_envelope.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_floor_dual_envelope.py` (-ISB, -ISBO): `SUMMARY PASSED=13 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-27 | [10.5281/zenodo.25680068](https://doi.org/10.5281/zenodo.25680068) |
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25661655](https://doi.org/10.5281/zenodo.25661655) |
| 1.0.5 | 2026-12-26 | [10.5281/zenodo.25645093](https://doi.org/10.5281/zenodo.25645093) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25642785](https://doi.org/10.5281/zenodo.25642785) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25641437](https://doi.org/10.5281/zenodo.25641437) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25639510](https://doi.org/10.5281/zenodo.25639510) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25636675](https://doi.org/10.5281/zenodo.25636675) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25512947](https://doi.org/10.5281/zenodo.25512947) |

## Cite

```bibtex
@misc{jung25512946,
  author = {Jung, Henry Chan},
  title = {A Zero-Branch Mean-Free Dual-Floor Envelope for Bounded Third Central Moments},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25680068}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
