# Exact One-Dimensional Shifted-Balance Reduction for Generalized Amplitude-Damping Channels

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.6 · 2026-12-31 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25819672](https://doi.org/10.5281/zenodo.25819672) · [All versions: 10.5281/zenodo.25288488](https://doi.org/10.5281/zenodo.25288488) · [Zenodo record](https://zenodo.org/records/25819672)

**Keywords:** generalized amplitude damping, two-way assisted capacity, shifted balance line, upward detuning, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

When bounding the two-way assisted capacities (Q₂ = D₂ ≤ P₂ = K₂) of a qubit generalized amplitude-damping (GAD) channel 𝒢_(γ, q) via convex mixtures 𝒢_(γ, q) = w₁𝒜_(γ₁) + w_(P)𝒫 + w_(E)ℰ of an amplitude-damping channel, a Pauli channel, and an entanglement-breaking (EB) channel, can the two-dimensional Pauli parameter optimization over (p, t) be reduced analytically to a one-dimensional curve, and how does optimal detuning behave in the intermediate-damping regime γ ≤ γ_(c)? Extending the Choi-polytope converse of doi:10.5281/zenodo.24736977 (v1.0.1: doi:10.5281/zenodo.24980961), we establish three exact results. First, we prove an exact 1D shifted-balance reduction for all w₁ ≥ 0: below the shifted balance line p − t = Δ₁:= 1 − γ − w₁(1 − γ₁), wherever the Pauli term is nonzero (e_(P) > t) and λ < 1 we have U_cvx/ p = (1)/(2)log_2(4λ(1-λ)) < 0 (with derivative −∞ at the boundary λ = 1, i.e., t = 0 and e_(P) = p), and otherwise the Pauli term vanishes, and we prove the boundary identity p_(max) − t_(max) = Δ₁ across both γ(1 − 2q) ≥ w₁γ₁ and γ(1 − 2q) < w₁γ₁ regimes; consequently, the minimum over (p, t) is attained on the 1D shifted balance line; off-line minimizers exist only in the flat regime e_(P) ≤ t, where the Pauli term vanishes and U_(cvx) = w₁B_(sec)(γ₁). Second, for pure Pauli+EB mixtures (w₁ = 0, 0 < q < 1/2, γ q < √(1-γ) ≤ 1 - γ + γ q), we prove infinite-slope corner exclusion (U_(bal)^(′)(t) → +∞ as t → (γq)⁻) and apply the 1D reduction (N = 256 rational subintervals) to sharpen the certified lower bounds on U_(w₁ = 0, min)(γ, q) at (7/10, 3/20), (18/25, 3/20), and (3/4, 1/5), widening the certified hybrid separation at (3/4, 1/5) by more than 300× (from 6.3 × 10⁻⁵ to 0.019670 bits/use). Third, we prove upward-detuned hybrid dominance in the intermediate-damping regime γ < γ_c = 2(√(2)-1): in contrast to the high-damping regime where downward detuning γ₁ < γ improves on U_(mix), hybrid mixtures with γ₁ > γ on the shifted balance line strictly beat U_(⋆)(γ, q) at eight rational test points and also strictly beat U_(w₁ = 0, min)(γ, q) at the seven of them where w₁ = 0 is feasible; at (1/2, 1/5), w₁ = 0 is infeasible. All table entries and witnesses are certified by a pure-stdlib exact rational interval-arithmetic program with zero floating-point operations; the general theorems are proved analytically.

Open question. Not on the whole region. At q = 1/2 no mixture of the form (in the paper) with γ₁ > γ can beat U_(⋆) at γ = 7/10. Indeed, put (u) = √(1-u) - u/2, ϕ(x) = β((1 + max {x, 0})/2) (convex and nondecreasing on (−∞, 1], with ϕ(0) = 0), and P_(u) = ϕ(κ(u)). For any feasible point, b_(r) = γ/2 − t and c_(r) = γ/2 − w₁γ₁ − t, so c_(*) ≤ (b_(r) + c_(r))/2 and D:= e_(P) − t ≥ κ(γ) − w₁κ(γ₁); also w₁ ≤ 1/2 and w_(P) ≤ 1 − w₁. Since λ ≥ 1/2 + D/(2w_(P)), convexity gives, for w_(P) > 0, w_(P)β(λ) ≥ …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_exact-1d-shifted-balance-reduction-corner.pdf |  | `acff73f6c6bf2b480ed677c13a079e2bcac1b29e1898108a69f4e5f60b54a6b6` | [Zenodo](https://zenodo.org/records/25819672/files/Jung_2026_exact-1d-shifted-balance-reduction-corner.pdf?download=1) |
| exact-1d-shifted-balance-reduction-corner-reproduction-1.0.6.zip |  | `6c7b26a7afc31e8f3a267ef94db9a63019be0861cab39eefd630bb70c0b04f2f` | [Zenodo](https://zenodo.org/records/25819672/files/exact-1d-shifted-balance-reduction-corner-reproduction-1.0.6.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `evidence`, `paper`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `VERIFY_REPORT_SHA256=4002de5d209a457528ac10002dae99e5feb809b739e55037818db61d2233594c`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.6 | 2026-12-31 | [10.5281/zenodo.25819672](https://doi.org/10.5281/zenodo.25819672) |
| 1.0.4 | 2026-12-29 | [10.5281/zenodo.25730630](https://doi.org/10.5281/zenodo.25730630) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25679506](https://doi.org/10.5281/zenodo.25679506) |
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25672841](https://doi.org/10.5281/zenodo.25672841) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25654096](https://doi.org/10.5281/zenodo.25654096) |

## Cite

```bibtex
@misc{jung25288488,
  author = {Jung, Henry Chan},
  title = {Exact One-Dimensional Shifted-Balance Reduction for Generalized Amplitude-Damping Channels},
  year = {2026},
  version = {1.0.6},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25819672}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
