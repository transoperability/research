# Unbounded Multi-Scale Purity-Excess Divergence and Constant-Tail Bounds for Absolutely PPT States

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25821355](https://doi.org/10.5281/zenodo.25821355) · [All versions: 10.5281/zenodo.25821354](https://doi.org/10.5281/zenodo.25821354) · [Zenodo record](https://zenodo.org/records/25821355)

**Keywords:** absolutely PPT states, maximum purity conjecture, Karamata majorization, Gershgorin bound, Hildebrand criterion, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We investigate the asymptotic maximum purity of absolutely PPT (APPT) states in the exceptional interval established by Anh T. Tran (arXiv:2612.45321v1 [quant-ph, math-ph], 28 December 2026) for Conjecture 6.7 of Ahiable, Kothakonda, and Winter. Let g(λ):= mn − 1/∑_(j)λ_(j)² be the normalized purity-excess invariant. First, on ℂ^(m) ⊗ ℂ^(m), we prove that Tran’s 3-eigenvalue family w_(δ)(p) (δ ∈ [0, 1/m]) satisfies g(w_(δ)(p)) < 5 strictly with uniform maximum 5 - 8√(2)/√(m) + O(1/m), and that every constant-tail APPT spectrum with at most K ≥ 2 distinct eigenvalues satisfies g(z) ≤ 4 + (25)/(8)(K-2) (and limsup_(m → ∞)g_(max, K)^(const)(m, m) ≤ 2K). Second, via discrete Karamata majorization against the harmonic staircase b^(*), we prove that every constant-tail square APPT spectrum obeys g_(max)^(const)(m, m) ≤ 3 + H_(m − 1) ≤ ln (m − 1) + 4. Third, we construct an explicit multi-scale (L + 2)-eigenvalue constant-tail hierarchy certified by an explicit-constant Gershgorin bound E_(L)(m) ≤ 8(L + 1)²m^(−δ_(L)/2), achieving g(z^((L))) → 2(L + 2) for fixed L (matching slope 2 exactly) and Ω(ln m/ln ln m) ≤ g_(max)^(const)(m, m) ≤ 3 + H_(m − 1) (hence g_(max)^(APPT)(m, m) = Ω(ln m/ln ln m)) for L(m) = ⌊ (m)/(18 m) ⌋. Fourth, on rectangular systems n = αm² (0 < α < 1/4), we derive the exact excess profile ℰ(α) = max_(t ∈ (0, 1))4(t² − αt/(1 − t)), explaining the cutoff N_(m) ∼ m²/4 and yielding a 2× doubling at n = 4m. Beyond and earlier finite-check/three-eigenvalue notes, no prior derivation of this unbounded multi-scale divergence or harmonic-staircase bound was found in a limited search of Hexagon and Zenodo.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| unbounded-multi-scale-purity-excess-divergence-reproduction-1.0.0.zip |  | `0d8cf5104129146e495841b42ac73a586c6f08ca993524ffa2acb0f030b673d5` | [Zenodo](https://zenodo.org/records/25821355/files/unbounded-multi-scale-purity-excess-divergence-reproduction-1.0.0.zip?download=1) |
| Jung_2026_unbounded-multi-scale-purity-excess-divergence.pdf |  | `d3c32d387adf2a1222e26148d39fc4ba6ee96c16ae025a64813a196a055f3538` | [Zenodo](https://zenodo.org/records/25821355/files/Jung_2026_unbounded-multi-scale-purity-excess-divergence.pdf?download=1) |

## Machine check before release

- `verify_appt_purity_multiscale.py` (-ISB, -ISBO): `APPT_PURITY_MULTISCALE=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25821355](https://doi.org/10.5281/zenodo.25821355) |

## Cite

```bibtex
@misc{jung25821354,
  author = {Jung, Henry Chan},
  title = {Unbounded Multi-Scale Purity-Excess Divergence and Constant-Tail Bounds for Absolutely PPT States},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25821355}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
