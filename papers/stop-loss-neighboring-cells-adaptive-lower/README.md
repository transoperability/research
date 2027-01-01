# Stop-loss curves with matched interval moments and a grid residual calculation

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25673431](https://doi.org/10.5281/zenodo.25673431) · [All versions: 10.5281/zenodo.24961144](https://doi.org/10.5281/zenodo.24961144) · [Zenodo record](https://zenodo.org/records/25673431) · [한국어](README_KO.md)

**Keywords:** stop-loss curves, adaptive sampling, convex regression, extremal density, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In an exact-query variant of the convex sampling problem studied by Simchowitz, Jamieson, Suchow and Griffiths, two stop-loss curves of mean 1/2 agree outside [0, 1/3] and differ by 1/24 at its midpoint. The construction preserves the mass and conditional mean on the interval. On a grid of 2K + 1 sites, subtracting a tent-shaped perturbation from a constant residual d = 1/8 produces a V-shaped residual and decreases the residual sum of squares by d²(4K/3 − 1/(3K)). Exact rational arithmetic checks the interval calculation and the grid identity for K = 1, …, 12. Simchowitz et al. give function-specific sampling guarantees in the supremum norm. For arbitrary deterministic adaptive queries, a neighboring-cell argument yields the asymptotic lower coefficient 14(p)^2 for every continuous positive density p of the known mean m ∈ (0, 1). We further prove via a weighted Cauchy–Schwarz inequality that for every m ∈ (0, 1), this coefficient is uniquely maximized over all continuous positive mean-m densities by the two-parameter rational density p_(t)(x) = (1 + t)/(1 + tx)², attaining the exact maximum 2L(m)=(1+t)/(4)((1+t)/t)^2 of this lower-bound coefficient (in particular, 2L(1/2) = 1/4, which already implies liminf_(q → ∞)q²E_(q)^(2b)(1/2) ≥ 1/4 for every two-batch rule); only the matching upper coefficient remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| stop-loss-neighboring-cells-adaptive-lower-reproduction-1.0.2.zip |  | `6b2388dfcdef692196c5a7b8a2d413fb7cb38e8e0e3e606a717c585348e395b7` | [Zenodo](https://zenodo.org/records/25673431/files/stop-loss-neighboring-cells-adaptive-lower-reproduction-1.0.2.zip?download=1) |
| Jung_2026_stop-loss-neighboring-cells-adaptive-lower.pdf |  | `6dda6ea13919dda34f12ca1f0d9af6e588aa7b0dc7ffe2bf1bd8b523c6116ae3` | [Zenodo](https://zenodo.org/records/25673431/files/Jung_2026_stop-loss-neighboring-cells-adaptive-lower.pdf?download=1) |

## Machine check before release

- `verify_envelope_comparison.py` (-ISB, -ISBO): `VERIFIED_UNIVERSAL_ENVELOPE_ORDER`
- `verify_universal_capability_closure.py` (-ISB, -ISBO): `VERIFIED_UNIVERSAL_CLOSURE ok=True u1=(18, 5, 'L(1/2)=1/8', '107233/625000') u2=(28, 12, 34) u3=U3_SEPARATION_OK checks=`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673431](https://doi.org/10.5281/zenodo.25673431) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25659168](https://doi.org/10.5281/zenodo.25659168) |
| 1.0.0 | 2026-12-08 | [10.5281/zenodo.24961145](https://doi.org/10.5281/zenodo.24961145) |

## Cite

```bibtex
@misc{jung24961144,
  author = {Jung, Henry Chan},
  title = {Stop-loss curves with matched interval moments and a grid residual calculation},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673431}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
