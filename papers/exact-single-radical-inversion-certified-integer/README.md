# Exact Single-Radical Inversion and Certified Integer-Square-Root Bracketing for Mean-MAD-Variance Third-Moment Envelopes on [0,1]

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25407640](https://doi.org/10.5281/zenodo.25407640) · [All versions: 10.5281/zenodo.25407639](https://doi.org/10.5281/zenodo.25407639) · [Zenodo record](https://zenodo.org/records/25407640)

**Keywords:** mean-MAD-variance, third central moment, single-radical inversion, integer square root, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Under fixed mean μ ∈ (0, 1), mean absolute deviation d = 𝔼|X − μ| ∈ (0, 2μ(1 − μ)], and variance v = Var(X) ∈ [d², d/2] on [0, 1], the upper third-central-moment envelope sup μ₃(P) on d < R:= 1 − μ transitions without radicals between the interior two-atom branch ({−a, b}) and the interior–right three-point branch ({−a, b, R}) across P_(edge)(R, d, v) = 0. Evaluating the sharp bound μ₃ and support coordinates inside either branch, however, still requires solving for the nonlinear atom parameters from (μ, d, v). Here we prove that both regimes admit unique, globally valid single-radical closed-form inverse maps and strictly monotone pure-integer square-root (isqrt) rational brackets. For the interior–right branch, the ratio t = b/a ∈ (1, 2) satisfies Q(t):= R(2R − d)t² − 2R(R + d)t + (4v − Rd) = 0 with reduced discriminant D_(ir)(R, d, v) = R(R³ + 4R²d − 4(2R − d)v) > R⁴ > 0 linear in v, and positivity of the interior mass forces the uniform vertex separation t − t_(vert) > R/(2R − d) > 1/2, isolating the + root globally. Moreover, ∂μ₃/∂t < 0 at fixed (R, d), so any certified integer-square-root bracket s_- ≤ D_ir ≤ s_+ yields exact, sound rational enclosures for t and μ₃ with zero floating-point arithmetic. All algebraic identities, rational and irrational witnesses, vertex-separation checks, scaling at k ∈ {6, 12, 24}, the kink-contact discriminant floor, and a negative control are verified in pure fractions.Fraction arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-single-radical-inversion-certified-integer.pdf |  | `f80188d88a7b2c22cb948fdc8480f3e63924b8614f79f24c85537b1e7b3decb4` | [Zenodo](https://zenodo.org/records/25407640/files/Jung_2026_exact-single-radical-inversion-certified-integer.pdf?download=1) |
| exact-single-radical-inversion-certified-integer-reproduction-1.0.0.zip |  | `70c932f266d39407e8dd5cec8f78ee4818d7dd58f0c2be7a551b30c09160dbd9` | [Zenodo](https://zenodo.org/records/25407640/files/exact-single-radical-inversion-certified-integer-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `make_figure.py`, `paper.tex`, `verify_mmv_exact_inversion.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_mmv_exact_inversion.py` (-ISB, -ISBO): `SUMMARY: 11/11 ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25407640](https://doi.org/10.5281/zenodo.25407640) |

## Cite

```bibtex
@misc{jung25407639,
  author = {Jung, Henry Chan},
  title = {Exact Single-Radical Inversion and Certified Integer-Square-Root Bracketing for Mean-MAD-Variance Third-Moment Envelopes on [0,1]},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25407640}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
