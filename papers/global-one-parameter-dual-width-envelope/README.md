# Global One-Parameter Dual Width Envelope and Mean-Free Cancellation Law for Bounded Third Central Moments

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25673323](https://doi.org/10.5281/zenodo.25673323) · [All versions: 10.5281/zenodo.25424784](https://doi.org/10.5281/zenodo.25424784) · [Zenodo record](https://zenodo.org/records/25673323)

**Keywords:** moment problem, skewness, mean absolute deviation, third central moment, duality, B2AGI, Transoperability, Theory of Transoperability, ToT, piecewise-quadratic duality, skewness bounds

## Abstract

For a probability distribution X on [0, 1] with prescribed mean μ = L ∈ (0, 1), mean absolute deviation d = 𝔼|X − μ| ∈ (0, 2LR] (R = 1 − L), and variance v = 𝔼[(X − μ)²] ∈ [v_(min)(L, d), d/2], the complete 1,230-point two-sided skewness ledger leaves Open Question 1: can the interior regimes be bounded by a single unified explicit algebraic width expression parameterized directly by (L, d, v) across the entire feasible trapezoid? Optimizing a free parameter a ≥ −R/2 in the global piecewise-quadratic dual certificate ϕ_(a)(y) = c₁(a)y + c₂(a)|y|+c₃(a)y² ≥ y³ yields an unconditional two-branch upper bound U_(kc)(L, d, v) everywhere on the trapezoid. Summing with its mirror counterpart produces the global width envelope W_(kc)(L, d, v) = U_(kc)(L, d, v) + U_(kc)(R, d, v). Whenever v ≥ (d)/(4)max(L,R)—holding on 1,133/1,230 (92.1%, index-weighted; 1,053/1,150 distinct points) of the benchmark grid—both L and R cancel identically to give the mean-free law (on v ≥ (d)/(4)max(L,R)) W_kc(L,d,v) = (2v)/(d)(d-2v) ≤ (d)/(4), which collapses to exact zero width on all 30/30 upper-wall pairs (v = d/2). We also prove the exact two-point radical identity μ₃² = 4v³(v − d²)/d². We compare W_(kc) numerically against twice this two-point radical (values only, not a bound over all feasible laws). Building on versions 1.0.1–1.0.2, we incorporate exact three-point counterexamples refuting the dominance target against 2B_(rad) and prove a valid closed-form Cauchy–Schwarz replacement width cap min(W_kc, 2(M+d)√(v(v-d^2))) (M = max (L, R)) that vanishes on feasible portions of both v = d² and v = d/2.

Open question. Can a two-parameter piecewise-quadratic dual certificate ϕ_(a, b)(y) (independent curvatures c₃⁻ on [−L, 0] and c₃⁺ on [0, R]) produce a closed-form bound W₂ ≤ W_(kc) on all of 𝒯_(L) (maximised over the admissible split v = 𝔼[Y₊²] + 𝔼[Y₋²]) vanishing at both v = d² (d ≤ min (L, R)) and v = d/2, and what is the tightest worst-case ratio of W_(kc) to the exact width? Start here. Begin with the counterexample (L,R,d,v)=((1)/(2),(1)/(2),(2)/(9),(7)/(108)) in verify_mmv_width_envelope.py, where W_kc = (35)/(648) exceeds the feasible witness width (1)/(27) by (35)/(24).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-one-parameter-dual-width-envelope-reproduction-1.0.4.zip |  | `9119f9e15d2a60d23f27a75d3d6aabe6e7531228056136c42ffcc203cb069a81` | [Zenodo](https://zenodo.org/records/25673323/files/global-one-parameter-dual-width-envelope-reproduction-1.0.4.zip?download=1) |
| Jung_2026_global-one-parameter-dual-width-envelope.pdf |  | `e07073d907fe0679d2f2c29f31b1a732460028b5d132b548b8b2c8708fe6ea03` | [Zenodo](https://zenodo.org/records/25673323/files/Jung_2026_global-one-parameter-dual-width-envelope.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_width_envelope.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_width_envelope.py` (-ISB, -ISBO): `SUMMARY PASSED=13 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25673323](https://doi.org/10.5281/zenodo.25673323) |
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25649042](https://doi.org/10.5281/zenodo.25649042) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552722](https://doi.org/10.5281/zenodo.25552722) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25442761](https://doi.org/10.5281/zenodo.25442761) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25424785](https://doi.org/10.5281/zenodo.25424785) |

## Cite

```bibtex
@misc{jung25424784,
  author = {Jung, Henry Chan},
  title = {Global One-Parameter Dual Width Envelope and Mean-Free Cancellation Law for Bounded Third Central Moments},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673323}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
