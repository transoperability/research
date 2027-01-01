# Global Linear Upper Bound on the Odd-Cycle Luce-Mixture Trisecant Curve

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25404923](https://doi.org/10.5281/zenodo.25404923) · [All versions: 10.5281/zenodo.25404922](https://doi.org/10.5281/zenodo.25404922) · [Zenodo record](https://zenodo.org/records/25404923)

**Keywords:** Luce model, mixture of Luce models, odd cycles, trisecant curve, global bound, exact rational arithmetic, interval arithmetic, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the two-component Luce-mixture identifiability problem on odd cycles C_(2m + 1) analyzed by Suleymanov (2026), the trisecant balance equation Φ(W, v) = 1 defines a unique branch W_(*)(v) for all v > 1 with asymptotic Laurent expansion W_(*)(v) = c₀v + c₁ + c₂v⁻¹ + ⋯, where c_0 = 10 + 4√(6), c_1 = -2 - (7)/(6)√(6), and c_2 = -(1)/(2) + (23)/(288)√(6) ≈ -0.304381 < 0. Earlier work established the strict inequality W_(*)(v) < c₀v + c₁ only for sufficiently large v and left open whether this linear upper bound holds globally on (1, ∞). Here we prove unconditionally that W_*(v) < (10 + 4√(6))v - (2 + (7)/(6)√(6)) all v > 1.Setting t = 1/v ∈ (0, 1] and y_(b)(t) = c₀ + c₁t, we first cancel the singular factor (1 − t) from the balance equation to obtain a nonsingular algebraic inequalityH({y},t) = 0valid on the entire closed interval t ∈ [0, 1], including the endpoint t = 1 whereH({W_0},1) = 0recovers W₀ ≈ 14.522739. We then partition (0, 1] into three exact regimes: (i) on (0, 1/128], a one-line tail negativity lemma shows that every artanh -series coefficient f_(n)(t) (n ≥ 1) is strictly negative on [0, 1/2], reducing the sign of the transcendental residual g(y_(b)(t), t) to its exactQ({6})curvatureα_2 = {163}{240} - {1067}{3840}{6} ≈ -1.459780 × 10^{-3} < 0plus an explicit cubic remainder Mt³ with M ≤ 0.11241387; (ii) on [1/128, 1/8], monotonicity of f_(n)(t) allows dropping tail terms n ≥ 5 and certifying the truncated sum S₄(t) < 0 over 20,332 exact dyadic rational intervals; and (iii) on [1/8, 1], exact dyadic interval arithmetic certifiesH({y_b(t)},t) < 0 over 10,539 intervals. All steps are verified with zero floating-point operations by a read-only standard-library Python script (20/20 exact checks, 30,871 intervals, SHA-256 fb17628b…35944).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_global-linear-upper-bound-odd-cycle.pdf |  | `761cf53286a0069945fba8a2f37995d28aee188c7bc130c00ece4f024b3e20b0` | [Zenodo](https://zenodo.org/records/25404923/files/Jung_2026_global-linear-upper-bound-odd-cycle.pdf?download=1) |
| global-linear-upper-bound-odd-cycle-reproduction-1.0.0.zip |  | `fd8c7b95ff0f49d7ff82b04a66e5c5bf0354475630ebb17dd6949b5a013d7596` | [Zenodo](https://zenodo.org/records/25404923/files/global-linear-upper-bound-odd-cycle-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_global_negativity.py` (-ISB, -ISBO): `UB_AT_T1=-1.07522169`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404923](https://doi.org/10.5281/zenodo.25404923) |

## Cite

```bibtex
@misc{jung25404922,
  author = {Jung, Henry Chan},
  title = {Global Linear Upper Bound on the Odd-Cycle Luce-Mixture Trisecant Curve},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25404923}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
