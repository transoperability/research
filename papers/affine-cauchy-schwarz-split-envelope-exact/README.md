# Affine Cauchy-Schwarz Split Envelope, Exact Boundary Sharpness, and Universal Improvement Over Kink-Contact Bounds for Bounded Third Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25649074](https://doi.org/10.5281/zenodo.25649074) · [All versions: 10.5281/zenodo.25427570](https://doi.org/10.5281/zenodo.25427570) · [Zenodo record](https://zenodo.org/records/25649074)

**Keywords:** third central moment, mean absolute deviation, Cauchy-Schwarz inequality, affine width envelope, sharp boundary, bounded skewness, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Let Y = X − μ ∈ [−L, R] with L ∈ (0, 1), R = 1 − L, 𝔼[Y] = 0, mean absolute deviation d = 𝔼|Y| = 2h ∈ (0, 2LR], and variance v = 𝔼[Y²] ∈ [v_(min)(L, d), h]. Preceding work [15, 16] established the kink-contact dual width envelope W_(kc)(L, d, v) = (2v/d)(d − 2v) on v ≥ max (L, R)d/4. Writing Y = Y₊ − Y₋ with w = 𝔼[Y₋²] gives w ≥ w_(min)(R, d, v):= max {d²R/(2(2R − d)), v − Rd/2} and 𝔼[Y³] ≤ U_(cs)(L, d, v):= Rv − Rw_(min) − 2w_(min)²/d. The second branch w₂ = v − Rd/2 recovers U_(kc)^(high)(L, d, v) = v(2R − 2v/d) identically, while the first branch w₁ = d²R/(2(2R − d)), active for v ≤ v_(2pt, R), yields an affine-in-v envelope that dominates U_(kc)^(high) on that range via U_(kc)^(high) − U_(cs) = (v_(2pt, R) − v) ⋅ 2(w₁ + v)/d ≥ 0 (the two bounds coincide for v ≥ v_(2pt, R) on this side). Applying the symmetric bound to −Y defines W_(cs)(L, d, v) = U_(cs)(L, d, v) + U_(cs)(R, d, v), which satisfies the non-worsening bound W_(cs) ≤ W_(kc) (the meaning of “Universal Improvement” in the title) across the 1,230-point benchmark grid (1,230/1,230), strictly improves 1,109/1,133 (97.9%) high-variance grid points, and achieves a grid-maximum width reduction of 114/3125 (57.0%) at (1/5, 4/15, 2/25). In version 1.0.2 (retained in 1.0.3-rc1 with clarified dominance scope, external literature lineage, and corrected metadata), we state the complete equality range of each half-bound: U_(cs)(L, d, v) is sharp on the entire interval v ∈ [v_(2pt, R), h] (attained uniquely by the three-point law on {−a, 0, R} with a = v/h − R and masses {h/a, 1 − h/a − h/R, h/R}, degenerating to {−y, R} at v_(2pt, R)), so W_(cs) equals the exact feasible width if and only if v ≥ max (v_(2pt, L), v_(2pt, R)), and we record that the wall transition in Theorem 2(c) is not smooth (having a strict downward derivative jump 4v_(2pt, R)/d − R = R(2R + d)/(2R − d) > 0). Version 1.0.1’s counterexample note on min (W_(cs), 2B_(rad)) and exact interior two-point upper-extremizer gate (C = 2a²/(b − a) ≥ R) are retained unchanged.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| affine-cauchy-schwarz-split-envelope-exact-reproduction-1.0.3.zip | 193,969 | `4bf99ec35a8e39432edbceb68f7e806d579720a8cb68ccca95ced4c446cbb1ef` | [Zenodo](https://zenodo.org/records/25649074/files/affine-cauchy-schwarz-split-envelope-exact-reproduction-1.0.3.zip?download=1) |
| [Jung_2026_affine-cauchy-schwarz-split-envelope-exact.pdf](Jung_2026_affine-cauchy-schwarz-split-envelope-exact.pdf) | 154,146 | `ad8aa743123d28ab44a8b145be6ea4f6cbd8a9702cff172e10507e2c2286abec` | [Zenodo](https://zenodo.org/records/25649074/files/Jung_2026_affine-cauchy-schwarz-split-envelope-exact.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_cs_affine.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_cs_affine.py` (-ISB, -ISBO): `PASSED=15 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25649074](https://doi.org/10.5281/zenodo.25649074) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552753](https://doi.org/10.5281/zenodo.25552753) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25442879](https://doi.org/10.5281/zenodo.25442879) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25427571](https://doi.org/10.5281/zenodo.25427571) |

## Cite

```bibtex
@misc{jung25427570,
  author = {Jung, Henry Chan},
  title = {Affine Cauchy-Schwarz Split Envelope, Exact Boundary Sharpness, and Universal Improvement Over Kink-Contact Bounds for Bounded Third Central Moments},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25649074}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
