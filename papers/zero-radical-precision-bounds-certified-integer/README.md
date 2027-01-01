# Zero-Radical Precision Bounds for Certified Integer-Square-Root Bracketing of Mean-MAD-Variance Third-Moment Envelopes on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25409589](https://doi.org/10.5281/zenodo.25409589) · [All versions: 10.5281/zenodo.25409588](https://doi.org/10.5281/zenodo.25409588) · [Zenodo record](https://zenodo.org/records/25409589)

**Keywords:** mean-MAD-variance, third central moment, precision bound, integer square root, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For rational moments (μ, d, v) inside the interior–right branch (INT_RIGHT) of the upper third-central-moment envelope sup μ₃(P) on [0, 1], the unique ratio parameter t = b/a ∈ (1, 2) admits a single-radical closed-form inverse t = (R(R+d) + D_ir(R,d,v))/(R(2R-d)) with R = 1 − μ. While pure-integer square-root (isqrt) bracketing returns a certified interval [t₋, t₊] of width 10^(−k)/(R(2R − d)), certifying strict positivity of all three masses (p₋, p₊, p_(R)) and monotonicity ∂μ₃/∂t < 0 at both bracket endpoints previously required trial-and-error refinement of k. Here we eliminate the search completely by proving two closed-form, zero-radical rational lower bounds on the distance from D_ir to the kink-contact and interior-edge boundaries: g_kc(R,d,v):= (4(R^2 d - (2R-d)v))/(3R), g_edge(R,d,v):= (2R-d)(-P_edge(R,d,v))R(8Rv - d(d^2 + 4Rd - R^2)),where P_(edge)(R, d, v) = −4Rv² + d(d² + 4Rd − R²)v + R²d³ < 0 is the zero-radical regime-transition polynomial. Any integer k ≥ 1 with 10^(k) > 1/min g_(kc), g_(edge) provably certifies t_(kc) < t₋ ≤ t ≤ t₊ < t_(edge), strict positivity of all three masses at both endpoints, and sound reversed-endpoint moment enclosures μ₃ ∈ [μ₃^(ir)(R, d, t₊), μ₃^(ir)(R, d, t₋)]. All identities, near-boundary witnesses, two negative controls demonstrating mass-sign failure at k = 1, and the triple-contact collapse atd = {2}{3}R are verified in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| zero-radical-precision-bounds-certified-integer-reproduction-1.0.0.zip |  | `d8b6c800d374e4e359e4ab4e390a482b66bb23e4a2476cd99e9a6548363c736f` | [Zenodo](https://zenodo.org/records/25409589/files/zero-radical-precision-bounds-certified-integer-reproduction-1.0.0.zip?download=1) |
| Jung_2026_zero-radical-precision-bounds-certified-integer.pdf |  | `0a97cc70b43623728d0c0830ade171394a3c9b6a38f84d4907317c4a46374063` | [Zenodo](https://zenodo.org/records/25409589/files/Jung_2026_zero-radical-precision-bounds-certified-integer.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_precision_bound.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_precision_bound.py` (-ISB, -ISBO): `SUMMARY: 11/11 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25409589](https://doi.org/10.5281/zenodo.25409589) |

## Cite

```bibtex
@misc{jung25409588,
  author = {Jung, Henry Chan},
  title = {Zero-Radical Precision Bounds for Certified Integer-Square-Root Bracketing of Mean-MAD-Variance Third-Moment Envelopes on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25409589}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
