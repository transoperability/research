# Average-TV and alignment-vanishing menu guarantees for delegated pricing

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2027-01-01 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25842147](https://doi.org/10.5281/zenodo.25842147) · [All versions: 10.5281/zenodo.25842146](https://doi.org/10.5281/zenodo.25842146) · [Zenodo record](https://zenodo.org/records/25842147)

**Keywords:** delegated pricing, information design, price menus, robustness, B2AGI, Transoperability, Theory of Transoperability, ToT, alignment robustness

## Abstract

We sharpen the finite-menu robustness guarantees of Xu (arXiv:2612.45325v1) for delegated single-item pricing on finite support 0 < v₁ < … < v_(n) with floor r ∈ {v₁, …, v_(n)} and agent alignment β ∈ (0, 1). First, using discounted demand-preserving menus 𝒟_(ϵ) = {v_(k) − ϵ(v_(n) − v_(k)): v_(k) ≥ r} (0 < ϵ < ϵ_(max)), we replace worst-case d_(∞)(X, Y) with average total variation d₁(X, Y) = 𝔼[TV(P_(X), P_(Y))] and active span v_(n) − r, giving a strict improvement over Xu’s Theorem 2 whenever d₁ > 0 and 0 < r < v_(n) (with zero loss in the degenerate case r = v_(n)). Second, an exact cancellation of the tail-mass gap T_(i) − T_(j) yields a β-vanishing O(√(β d_1)) guarantee for 0 < ϵ < ϵ̄:= min {ϵ_(max), r/(v_(n) − r)}. Third, we prove joint robustness under simultaneous alignment drift β → β^(′), separating β^(′) ≤ β monotonicity from β^(′) > β capped drift bounds. Fourth, we establish all-β ∈ (0, 1) matching lower bounds with exact slope √((3-2β)βδ/(6(1-β)))(1-o(1)) and characterize menu-size sharpness.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| average-tv-alignment-vanishing-menu-guarantees-reproduction-1.0.0.zip |  | `eb3918eecd3b8a806cf370cd42d06398f0ca471b1ae4b548cd5d428c77a00784` | [Zenodo](https://zenodo.org/records/25842147/files/average-tv-alignment-vanishing-menu-guarantees-reproduction-1.0.0.zip?download=1) |
| Jung_2026_average-tv-alignment-vanishing-menu-guarantees.pdf |  | `3f3bd0d86e65c390ebc856126dad32707d3d19d9a4916edf2d2ee9f1f2cbda79` | [Zenodo](https://zenodo.org/records/25842147/files/Jung_2026_average-tv-alignment-vanishing-menu-guarantees.pdf?download=1) |

## Machine check before release

- `verify_delegated_pricing_menus.py` (-ISB, -ISBO): `ALL_PASS_DELEGATED_PRICING_MENUS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2027-01-01 | [10.5281/zenodo.25842147](https://doi.org/10.5281/zenodo.25842147) |

## Cite

```bibtex
@misc{jung25842146,
  author = {Jung, Henry Chan},
  title = {Average-TV and alignment-vanishing menu guarantees for delegated pricing},
  year = {2027},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25842147}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
