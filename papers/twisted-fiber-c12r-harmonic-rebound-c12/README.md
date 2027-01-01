# Twisted-Fiber C12r Harmonic Rebound in C12 Large-Grid 3D Morse Perfection up to wz,base=10^8: Certified Lower Bounds

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-02 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25872774](https://doi.org/10.5281/zenodo.25872774) · [All versions: 10.5281/zenodo.25510191](https://doi.org/10.5281/zenodo.25510191) · [Zenodo record](https://zenodo.org/records/25872774)

**Keywords:** 3D mapping torus, C12 fiber, twisted-fiber decomposition, cycle bundle, certified lower bounds, point inversion, asymptotic coupling, cubical lower-star Morse, Davis-Kahan certification, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_12$ fiber, Davis--Kahan certification

## Abstract

Does the w_(z, base) = 10⁷ certified profile [4, 4, 4], [4, 2, 2], [0, 2, 1] capture the (1, 3, 3, 1) Morse-perfect modes on the three perturbed C₁₂ mapping tori (6, 4), (7, 3), (7, 4) (873 nonconstant modes per seam family) at stronger vertical coupling? Decomposing the leading vertical operator into independent cycle bundles L_(fiber)(ϕ) = ⨁L(C_(12r)) identifies the quartet {12, 13, 14, 15} on (6, 4) under half-twist s₃ with the first C₂₄ (r = 2) harmonic 4sin²(π/24) ≈ 0.068148, and the pairs on (7, 3), (7, 4) under s₃ with the first C₈₄ (r = 7) harmonic 4sin²(π/84) ≈ 0.005592. This same C₂₄ band explains a larger certified lower bound under point inversion (σ, whose mapping torus has rational Betti numbers (1, 1, 1, 1), so (1, 3, 3, 1) is 𝔽₂-perfect only, whereas id and s_(⌊m/2⌋) give T³): the certified point-inversion lower bound rises from 3/873 ([0, 2, 1], none certified on (6, 4)) at 10⁷ to 7/873 ([2, 2, 3], 0.80%) at 10⁸, adding certified witnesses (6, 4): {14, 15} and (7, 4): {16, 17} while retaining the near-kernel mode (7, 4): {2} (μ ≈ 20,291). At w_(z, base) = 10⁸, at least 27 witnesses (lower bounds 12, 8, 7 with 861,865,866 unexcluded modes per family; no upper-bound certificate is provided) pass pure-integer scaled LDL^(⊤) inertia brackets (S = 2¹²⁰) with Neumann/Weyl residual criteria, exact Davis–Kahan inequalities (8∥r∥₂² < γ₀²d_(min)(v)² for the residual r = Lv − μv, from sin θ ≤ ∥r∥₂/(γ₀∥v∥₂)—the bracket contains exactly one eigenvalue and μ ∈ [lo + γ₀, hi − γ₀], so every other eigenvalue is at distance at least γ₀—together with |u-v/|v|_2|_2≤√(2)θ and the half-gap d_(min)(v)/(2∥v∥₂); both sides are homogeneous of degree 2 in v, and degree 6 after clearing denominators as in the theorem), and cubical lower-star Morse counts (1, 3, 3, 1) for both v and −v in dual-mode pathlib-only replay (evidence/verify.py, WITNESS_SHA16=847fbace45a1d032).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| twisted-fiber-c12r-harmonic-rebound-c12-reproduction-1.0.4.zip | 265,576 | `10393ceac201df1636d5e9fb6be8542c233fb29310d7088bb758c1c9821278f1` | [Zenodo](https://zenodo.org/records/25872774/files/twisted-fiber-c12r-harmonic-rebound-c12-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_twisted-fiber-c12r-harmonic-rebound-c12.pdf](Jung_2026_twisted-fiber-c12r-harmonic-rebound-c12.pdf) | 135,290 | `9a9e91c983acb1dd8026d9cca46f137b5def1d33f16f10a08468db2f87122b8b` | [Zenodo](https://zenodo.org/records/25872774/files/Jung_2026_twisted-fiber-c12r-harmonic-rebound-c12.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `c12-twisted-fiber-1e8-1.0.4.tex`, `evidence`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify.py` (-ISB, -ISBO): `OVERALL=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-02 | [10.5281/zenodo.25872774](https://doi.org/10.5281/zenodo.25872774) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25774700](https://doi.org/10.5281/zenodo.25774700) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25737659](https://doi.org/10.5281/zenodo.25737659) |
| 1.0.1 | 2026-12-28 | [10.5281/zenodo.25696834](https://doi.org/10.5281/zenodo.25696834) |
| 1.0.0 | 2026-12-22 | [10.5281/zenodo.25510192](https://doi.org/10.5281/zenodo.25510192) |

## Cite

```bibtex
@misc{jung25510191,
  author = {Jung, Henry Chan},
  title = {Twisted-Fiber C12r Harmonic Rebound in C12 Large-Grid 3D Morse Perfection up to wz,base=10^8: Certified Lower Bounds},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25872774}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
