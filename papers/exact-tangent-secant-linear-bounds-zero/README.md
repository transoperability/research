# Exact Tangent-Secant Linear Bounds for Zero-Radical Precision Certification on Mean-MAD-Variance Third-Moment Envelopes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25410849](https://doi.org/10.5281/zenodo.25410849) · [All versions: 10.5281/zenodo.25410848](https://doi.org/10.5281/zenodo.25410848) · [Zenodo record](https://zenodo.org/records/25410849)

**Keywords:** mean-MAD-variance, third central moment, tangent-secant bound, integer square root, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For rational moments (μ, d, v) inside the interior–right branch (INT_RIGHT) of sup μ₃(P) on [0, 1] with R = 1 − μ, previous zero-radical certificates for one-shot integer-square-root (isqrt) bracketing replaced D_ir(R,d,v) by a variance-independent upper bound: first 2R², then U(u)R^2=min(1+2u,(4)/(3))R^2 for u=d/R∈(0,(2)/(3)). Here we replace those flat ceilings with the exact tangent line at the two-point boundary v_(2pt)^(R) = R²d/(2R − d), namely S_(lin)(R, d, v):= (D_(ir)(R, d, v) + R⁴)/(2R²) = R² + 2(R²d − (2R − d)v)/R. It satisfies S_(lin)² − D_(ir) = (D_(ir) − R⁴)²/(4R⁴) > 0 throughout the interior, beats U(u)R² uniformly with peak S_lin(R,d,d^2)≤(35)/(27)R^2<(4)/(3)R^2 at u=(1)/(3), and converges to D_ir as v → (v_(2pt)^(R))⁻. For the interior-edge denominator s_edge+D_ir, strict concavity of P_(edge)(R, d, v) between v₀ = d² (P_(edge) = d⁵ > 0) and v₁ = v_(2pt)^(R) (P_(edge) = −R³d²(2R − 3d)(3R − 2d)/(2R − d)² < 0) yields an explicit closed-form rational secant lower bound d² < v_(sec)(R, d) < v_(edge)(R, d), so s_edge+D_ir<S_lin(R,d,v_sec)+S_lin(R,d,v) without radicals. The resulting kink-contact gap g_(kc)^(lin) is asymptotically exact (ratio → 1 as v → (v_(2pt)^(R))⁻), strictly improves both prior bounds on every admissible input, and lowers certified precision k_(cert) from 3 to 2 on both near-boundary witnesses WIR_KC_DROP and WIR_EDGE_DROP. All identities, 14 checks, and a negative control pass in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-tangent-secant-linear-bounds-zero.pdf |  | `64852b2193de4de2f1d31a8d6a57179c9b9a862366acb19b8e9419d8addd8a15` | [Zenodo](https://zenodo.org/records/25410849/files/Jung_2026_exact-tangent-secant-linear-bounds-zero.pdf?download=1) |
| exact-tangent-secant-linear-bounds-zero-reproduction-1.0.0.zip |  | `73b508a390233efc80b5ec0e454fe6beb9254a41c1f754103a503f4d38ff6734` | [Zenodo](https://zenodo.org/records/25410849/files/exact-tangent-secant-linear-bounds-zero-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_tangent_secant.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_tangent_secant.py` (-ISB, -ISBO): `SUMMARY: 14/14 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25410849](https://doi.org/10.5281/zenodo.25410849) |

## Cite

```bibtex
@misc{jung25410848,
  author = {Jung, Henry Chan},
  title = {Exact Tangent-Secant Linear Bounds for Zero-Radical Precision Certification on Mean-MAD-Variance Third-Moment Envelopes},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25410849}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
