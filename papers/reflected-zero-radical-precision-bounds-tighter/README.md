# Reflected Zero-Radical Precision Bounds and Tighter Discriminant Envelopes for Unified Upper-Lower Third-Moment Solvers on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25411188](https://doi.org/10.5281/zenodo.25411188) · [All versions: 10.5281/zenodo.25411187](https://doi.org/10.5281/zenodo.25411187) · [Zenodo record](https://zenodo.org/records/25411188)

**Keywords:** mean-MAD-variance, third central moment, precision bound, integer square root, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For rational moments (μ, d, v) inside the interior–right branch (INT_RIGHT) of sup μ₃(P) on [0, 1] with R = 1 − μ, previous one-shot integer-square-root (isqrt) precision certificates bounded the discriminant D_ir uniformly by 2R². Using the exact identity P_(edge)(R, d, d²) = d⁵ > 0 and the algebraic factorization (43)/(27)-q(u)=(4)/(27)(3u-1)^2(4-3u)≥ 0 for q(u) = 1 + 4u − 8u² + 4u³ on u=d/R∈(0,(2)/(3)), we sharpen this bound to the zero-radical envelope D_ir<U(u)R^2 with U(u):=min(1+2u,(4)/(3))≤(4)/(3). This improves the kink-contact gap g_(kc)^(*) by at least (9)/(7)× (+28.6%, rising to +50% as u → 0) and the interior-edge gap g_(edge)^(*) by at least (3)/(2)× (+50%, rising to +100%), immediately lowering the certified precision k_(cert) on interior instances (e.g., from 3 to 2 on WIR_3). Combining this sharpened bound with reflection symmetry Y ↦ 1 − Y (mapping INT_LEFT to INT_RIGHT with L = μ ↔ R) and the zero-radical linear recovery x₊ = (d/2 − v)/(R − d/(2L)) of the left-boundary clipped branch (CL_LEFT, k = 0), we obtain a unified one-shot precision certificate k_(cert)^(both) = max (k_(cert)⁺(R, d, v), k_(cert)⁻(L, d, v)) certifying both upper and lower third-moment enclosures simultaneously. All identities, 13 witnesses, and a negative control are verified in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| reflected-zero-radical-precision-bounds-tighter-reproduction-1.0.0.zip |  | `08237e68f4b70d4c5ae2ea83a90c9b2c65446846a6905ff8aad72d569abf88be` | [Zenodo](https://zenodo.org/records/25411188/files/reflected-zero-radical-precision-bounds-tighter-reproduction-1.0.0.zip?download=1) |
| Jung_2026_reflected-zero-radical-precision-bounds-tighter.pdf |  | `58a0869d73389e19c5baa0fca5fc76baccbe307ad43f537378b04f68754a489b` | [Zenodo](https://zenodo.org/records/25411188/files/Jung_2026_reflected-zero-radical-precision-bounds-tighter.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_unified_precision.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_unified_precision.py` (-ISB, -ISBO): `SUMMARY: 13/13 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25411188](https://doi.org/10.5281/zenodo.25411188) |

## Cite

```bibtex
@misc{jung25411187,
  author = {Jung, Henry Chan},
  title = {Reflected Zero-Radical Precision Bounds and Tighter Discriminant Envelopes for Unified Upper-Lower Third-Moment Solvers on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25411188}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
