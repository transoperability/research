# Closed-Form Quadratic Inversion and Exact Rational Enclosures for Interior-Boundary Three-Point Envelopes on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25405779](https://doi.org/10.5281/zenodo.25405779) · [All versions: 10.5281/zenodo.25405778](https://doi.org/10.5281/zenodo.25405778) · [Zenodo record](https://zenodo.org/records/25405779)

**Keywords:** Markov moment problem, mean-MAD-variance, quadratic inversion, rational enclosure, third central moment, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We invert the forward variance map (t, D) ↦ (d, v) of the interior–right three-point family {μ − a, μ + b, 1} (a = R(t − 1)/2, b = ta, L = μ, R = 1 − μ, D = d/2) in exact closed quadratic form. Using the cancellation (D/a)bR = DtR, the variance reduces to the quadratic identity v(R,D,t) = (R)/(2)[D(t+1)^2 - Rt(t-1)], whose unique admissible root below the kink-contact threshold v_(2pt)^(R)(μ, d) is t^*(R,D,v) = (2D + R + √(Δ))/(2(R-D)), Δ(R,D,v) = R^2 + 8DR - (8v(R-D))/(R). At v = v_(2pt)^(R), the discriminant simplifies to Δ = R² and t^(*) = (R + D)/(R − D). Because ∂Δ/∂v < 0, t^(*) is strictly decreasing in v. For arbitrary rational inputs (μ, d, v) where Δ is non-square, pure-integer binary-search isqrt yields certified rational enclosures t_(lo) < t^(*) < t_(hi) of arbitrary precision with zero floating-point operations. All identities, exact root recoveries, and two non-square enclosures are verified in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| closed-form-quadratic-inversion-exact-rational-reproduction-1.0.0.zip |  | `3da6060a94ad61e23375becc5c4da7b14e74bddf18bf6e189d2660d7ec07d00f` | [Zenodo](https://zenodo.org/records/25405779/files/closed-form-quadratic-inversion-exact-rational-reproduction-1.0.0.zip?download=1) |
| Jung_2026_closed-form-quadratic-inversion-exact-rational.pdf |  | `7f5349bd53f4df33a8f06aa35ab74d7c4b188cd2601e7dc4096daabe90c4c070` | [Zenodo](https://zenodo.org/records/25405779/files/Jung_2026_closed-form-quadratic-inversion-exact-rational.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`SHA256SUMS`, `make_figure.py`, `out_norm.txt`, `out_opt.txt`, `paper.tex`, `verify_mmv_ir_inversion.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_ir_inversion.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25405779](https://doi.org/10.5281/zenodo.25405779) |

## Cite

```bibtex
@misc{jung25405778,
  author = {Jung, Henry Chan},
  title = {Closed-Form Quadratic Inversion and Exact Rational Enclosures for Interior-Boundary Three-Point Envelopes on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25405779}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
