# Orthogonal sign matrices reduce product-distribution depth-separation radius 28-fold

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25826390](https://doi.org/10.5281/zenodo.25826390) · [All versions: 10.5281/zenodo.25826389](https://doi.org/10.5281/zenodo.25826389) · [Zenodo record](https://zenodo.org/records/25826390)

**Keywords:** depth separation, ReLU networks, product distributions, biharmonic Veronese test, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Zetong Zhu and Jiankang Ren (Depth Separation and Sharp Approximation Bounds under Product Distributions, arXiv:2612.41251v1 [cs.CC], December 24, 2026; 28 pages, 2 figures, 1 table) construct a globally 1-Lipschitz depth-three ReLU parity target on supp μ_(d, 16) ⊂ [−18, 18]^(d) (radius 18√(d)) and prove exponential lower bounds against arbitrary square-integrable ridge sums via a complex 2 × 2 differential block test 𝒦 (rate base 2^(1/4) ≈ 1.1892). We prove four exact sharpness improvements. First, any globally 1-Lipschitz parity target on ([−R₀, −a] ∪ [a, R₀])^(d) requires a ≥ 1/2; using any orthogonal sign matrix D ∈ {−1, +1}^(m × d) (D^(⊤)D = mI_(d)), our depth-three clipped signed-projection ReLU network F_(D, a) attains exact global ℓ₂-Lipschitz constant at most 1/(2a) independent of (d, m), reducing the separation support radius from 18√(d) to (9)/(14)√(d) (an exact 28× reduction) at a^(*) = 1/2 while shrinking Layer-2 width from n(2d + 1) to m(d − 1) (unconditionally > 2× narrower via Walsh–Hadamard). Second, replacing 𝒦 with the purely real k × k Hessian ℋ_(k) gives universal bound √(s) k^-d/(2k)|g|_2 for all k ≥ 2 and every S_(k) ⋉ (ℤ/2)^(k)-symmetric bump, uniquely maximized at k^(*) = 3 (base 3^(1/6) ≈ 1.2009, +5.66% exponent). Third, fourth-order biharmonic Veronese block tests 𝒱_(2, 2) (3 × 3) and 𝒱_(3, 2) (6 × 6) with H⁴-mollifiable bump ψ(t) = t⁵(1 − t)⁵ certify λ_(max)/∥Δ²ϕ∥₂² < 377/1000 (2D, base 1.2766, +40.93%) and < 21/100 (3D, base 1.3068, +54.39%, via 21⁴ ⋅ 2⁹ = 99574272 < 100⁴). Fourth, exact cosine ℓ₂-ball vs. ℓ₁-simplex frequency savings equal d, d² + d, and d(d + 1)²/2 for M₀ = 2, 3, 4.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| orthogonal-sign-matrices-reduce-product-distribution-reproduction-1.0.0.zip |  | `d9691ce3d27f3a01a476cb3934708f998130c14708d673192d49a20b30162e44` | [Zenodo](https://zenodo.org/records/25826390/files/orthogonal-sign-matrices-reduce-product-distribution-reproduction-1.0.0.zip?download=1) |
| Jung_2026_orthogonal-sign-matrices-reduce-product-distribution.pdf |  | `8cb85c11b293b2b757af03aff30c95d623a62993926fa5f5ed107b4a96e41e3d` | [Zenodo](https://zenodo.org/records/25826390/files/Jung_2026_orthogonal-sign-matrices-reduce-product-distribution.pdf?download=1) |

## Machine check before release

- `verify_zhu_ren_2612_41251_depth_sep.c` (-O0, -O3): `T4_ENUM_CHECKS=18`
- `verify_zhu_ren_2612_41251_depth_sep.lean`: `'AlphaPkg259.thm16_rank1_veronese_trace_identity' depends on axioms: [propext, Quot.sound]`
- `verify_zhu_ren_2612_41251_depth_sep.py` (-ISB, -ISBO): `T4_ENUM_CHECKS=18`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25826390](https://doi.org/10.5281/zenodo.25826390) |

## Cite

```bibtex
@misc{jung25826389,
  author = {Jung, Henry Chan},
  title = {Orthogonal sign matrices reduce product-distribution depth-separation radius 28-fold},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25826390}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
