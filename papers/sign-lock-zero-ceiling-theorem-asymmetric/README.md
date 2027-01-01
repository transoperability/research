# A Sign-Lock Zero-Ceiling Theorem and Asymmetric Dual-Floor Envelope for Bounded Third Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25680136](https://doi.org/10.5281/zenodo.25680136) · [All versions: 10.5281/zenodo.25512996](https://doi.org/10.5281/zenodo.25512996) · [Zenodo record](https://zenodo.org/records/25680136)

**Keywords:** moment problem, skewness, mean absolute deviation, third central moment, Jensen inequality, duality, sign lock, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For a centered random variable Y = X − μ supported on [−L, R] (L, R > 0, L + R = 1) with mean absolute deviation d = 𝔼|Y| ∈ (0, 2LR] and variance v = 𝔼[Y²] ∈ [v_(min)(L, d), d/2], the symmetric dual-floor bound U_fl(L,d,v) = (R+2d)(v-d^2) + 2d^2√(v-d^2) produces the mean-free width envelope W_fl(d,v) = (1+4d)(v-d^2) + 4d^2√(v-d^2). We prove the Sign-Lock Zero-Ceiling Theorem: whenever d ≥ R, every centered distribution on [−L, R] satisfies 𝔼[Y³] ≤ 0 (strictly negative for d > R), with equality if and only if d = R and Y ∼ (1)/(2)δ_-R + (1)/(2)δ_R. The same two-line mass-balance and Jensen argument extends to every odd central moment 𝔼[Y^(2k + 1)] ≤ 0 (k ≥ 1) with the uniformly sharp threshold R. Combining this exact zero ceiling with U_(fl) defines the sign-locked asymmetric envelope W_(fl)^(sl)(L, d, v) = U_(fl)^(sl)(L, d, v) + U_(fl)^(sl)(R, d, v), which eliminates an entire half-bound whenever d ≥ min (L, R) without new parameters or irrational constants. On the benchmark grid (1,150 distinct points; two collapsed slices produce 80 duplicate entries in the raw 1,230-entry sweep), W_(fl)^(sl) is strictly tighter than W_(fl) on 287/1,150 points (maximum relative reduction at least 49.6797% (exact rational lower bound) at (2/5, 2/5,321/2000)), strictly beats W_(kc) on 640/1,150 (55.7%) and W_(cs) on 832/1,150 (72.3%), and flips the three-way plurality from W_(kc) (521 vs. 457) to W_(fl)^(sl) (507: 484 strict wins plus 23 ties at zero, vs. W_(kc): 473 and W_(cs): 170) with zero interval ambiguity under pure exact rational arithmetic. This benchmark grid is truncated below the feasible ceiling d/2; on the extended full-trapezoid grid (1,230 distinct points) the plurality reverts to W_(kc) (898 vs. 256 + 23 = 279 and 53), so the reversal is specific to the truncated grid.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sign-lock-zero-ceiling-theorem-asymmetric-reproduction-1.0.6.zip |  | `70bd70ecb67ce54b60d6b85ddc1d76db2a22e953b5c585d3e14bd06a0fe7e65d` | [Zenodo](https://zenodo.org/records/25680136/files/sign-lock-zero-ceiling-theorem-asymmetric-reproduction-1.0.6.zip?download=1) |
| Jung_2026_sign-lock-zero-ceiling-theorem-asymmetric.pdf |  | `904164e0cefdbe3a063432e7ca85f9c5c29ffd5a45a2a2e09f0e9a746352e8c8` | [Zenodo](https://zenodo.org/records/25680136/files/Jung_2026_sign-lock-zero-ceiling-theorem-asymmetric.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `raw`, `verify_asym_floor_dual.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_asym_floor_dual.py` (-ISB, -ISBO): `SUMMARY PASSED=19 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-27 | [10.5281/zenodo.25680136](https://doi.org/10.5281/zenodo.25680136) |
| 1.0.5 | 2026-12-27 | [10.5281/zenodo.25663824](https://doi.org/10.5281/zenodo.25663824) |
| 1.0.4 | 2026-12-26 | [10.5281/zenodo.25645120](https://doi.org/10.5281/zenodo.25645120) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25643088](https://doi.org/10.5281/zenodo.25643088) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25641404](https://doi.org/10.5281/zenodo.25641404) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25638253](https://doi.org/10.5281/zenodo.25638253) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25512997](https://doi.org/10.5281/zenodo.25512997) |

## Cite

```bibtex
@misc{jung25512996,
  author = {Jung, Henry Chan},
  title = {A Sign-Lock Zero-Ceiling Theorem and Asymmetric Dual-Floor Envelope for Bounded Third Central Moments},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25680136}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
