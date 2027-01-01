# Global Upper Variance Ceiling, Mirror-Symmetry Duality, and Complete Two-Sided Skewness Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-20 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25441377](https://doi.org/10.5281/zenodo.25441377) · [All versions: 10.5281/zenodo.25423356](https://doi.org/10.5281/zenodo.25423356) · [Zenodo record](https://zenodo.org/records/25441377)

**Keywords:** mean-MAD-variance, mirror symmetry, skewness bounds, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We establish the global upper variance ceiling v_(feas)^(max)(L, d) = d/2 for centered random variables Y = X − μ ∈ [−L, R] (L ∈ (0, 1), R = 1 − L) with full mean absolute deviation d = 𝔼|Y| ∈ (0, 2LR] and variance v = 𝔼[Y²]. The ceiling is attained uniquely on {−L, 0, +R} with masses (p_(L), p₀, p_(R)) = (d/(2L), 1 − d/(2L) − d/(2R), d/(2R)), collapsing μ₃ to d(R − L)/2 (30/30 pairs, witness ((1)/(5),(4)/(15),(2)/(15))(2)/(25)); at d = 2LR the band collapses to the Bernoulli point LR (5/5 means). In Version 1.0.1, we fold in two post-release strengthening results. First, solving Open Question 1, for h = d/2 and v ∈ [v_(R), h] (v_(R) = hR²/(R − h)), the exact upper envelope is μ₃^(max)(L, d, v) = h(R² − a²) with a = (v − hR)/h, uniquely attained on {−a, 0, R} with masses (h/a, 1 − h/a − h/R, h/R); mirror reflection yields μ₃^(min)(L, d, v) = (v − hL)²/h − hL², closing all 626 previously open mirrored lower endpoints (60/60 boundary contacts verified). Second, we prove that the variance boundary {v_(feas)^(min)(L, d), d/2} is the complete zero-width locus, document that the legacy 1,230-index sweep contains 80 duplicate indices (1,150 distinct nodes, 30 at zero width; all 626 open-side nodes distinct), and add a full-band replacement benchmark on [v_(feas)^(min), d/2] with 1,230 distinct nodes (60 zero-width; 516 both-above nodes with exact width 2v(1 − 2v/d)). All checks use strictly fractions.Fraction, math.isqrt, and sys.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| global-upper-variance-ceiling-mirror-symmetry-reproduction-1.0.1.zip |  | `3701cc0f8f92adb6cef09af7922716300e20eec362db0690026f6915755711fb` | [Zenodo](https://zenodo.org/records/25441377/files/global-upper-variance-ceiling-mirror-symmetry-reproduction-1.0.1.zip?download=1) |
| Jung_2026_global-upper-variance-ceiling-mirror-symmetry.pdf |  | `c272e827a3115c494fb3f14b2c45f3062d0ac7afbc6c52482cebaaddba0db59f` | [Zenodo](https://zenodo.org/records/25441377/files/Jung_2026_global-upper-variance-ceiling-mirror-symmetry.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `paper.tex`, `verify_mmv_twosided.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_twosided.py` (-ISB, -ISBO): `SUMMARY PASSED=14 FAILED=0`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25441377](https://doi.org/10.5281/zenodo.25441377) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25423357](https://doi.org/10.5281/zenodo.25423357) |

## Cite

```bibtex
@misc{jung25423356,
  author = {Jung, Henry Chan},
  title = {Global Upper Variance Ceiling, Mirror-Symmetry Duality, and Complete Two-Sided Skewness Envelopes},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25441377}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
