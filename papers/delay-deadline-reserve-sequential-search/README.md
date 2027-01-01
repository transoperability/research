# Never-Returning Thresholds in Sequential Distribution Search

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-31 · Preprint · 7 pages

[Version DOI: 10.5281/zenodo.25830844](https://doi.org/10.5281/zenodo.25830844) · [All versions: 10.5281/zenodo.25825151](https://doi.org/10.5281/zenodo.25825151) · [Zenodo record](https://zenodo.org/records/25830844)

**Keywords:** sequential search, better distribution, freshness decay, finite deadline, multi-candidate reserve, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We study three modeling extensions designated in Sections 4.2, 6, and 7 of Katehakis, Ross, and Zhao (arXiv:2612.41060v1, 24 December 2026) for Problem 2 of sequential search over infinitely many populations of two known densities (f, g) with prior α ∈ (0, 1): per-step freshness decay, finite deadlines, and parallel multi-candidate reserves. First, introducing a freshness survival factor ρ ∈ (0, 1] and sampling cost c ≥ 0, we extend Theorem 3 and Corollary 3 of to all (ρ, c) ∈ (0, 1] × [0, ∞) and establish a stakes-independent staleness wall ρ_(crit)(α, f, g) = [1 + (1 − α)d_(TV)(f, g)]⁻¹ ∈ (1/2, 1) below which waiting never improves expected net reward for any R > 0 even at c = 0. Second, under a finite deadline T < ∞, we prove an exact T = 1 integral identity for the set-aside advantage SA₁(p₁) − NR₁(p₁), prove universal binary protection at T ≤ 2, and exhibit explicit rational witnesses breaking never-returning from the fresh start at T = 2 (3-outcome detector, surplus 1/4) and T = 3 (asymmetric binary detector, surplus 11/100 at R = 100). Third, for symmetric Bernoulli detectors p ∈ (1/2, 1) at α = 1/2, we derive the closed-form reserve onset R_(res)(p, ρ, c) = c/(p[ρp(3 − 2p) − 1]) (generalizing the single-point threshold 250/21 in Section 5.5 of), the single-candidate sampling onset R_(single)(p) = (1 + 4p(1 − p))/(p(1 − p)(2p − 1)), and the staleness hierarchy ρ_(res)(p) > ρ_(crit)(p). Fourth, in the single-step reserve regime we derive the exact closed-form m-candidate value W_(m, ρ)(1, …, 1), showing geometric convergence at rate 2ρp(1 − p) < 1/2 and an Ω(m) additive gap for Φ_(ρ). No prior derivation of these four results was found in a limited search of arXiv, OpenAlex, and GitHub. All rational thresholds, surpluses, and dynamic-programming witnesses are certified by a standalone pure-integer Python verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_delay-deadline-reserve-sequential-search.pdf |  | `a484f45dc8d26bf996f5ee327577faa0b04924a28bbd9bf72c0bde7ccbe7772e` | [Zenodo](https://zenodo.org/records/25830844/files/Jung_2026_delay-deadline-reserve-sequential-search.pdf?download=1) |
| delay-deadline-reserve-sequential-search-reproduction-1.0.1.zip |  | `c6c08017a50c00001007942c189a3476ad62ae7bba86fd775da26dbbd198c21a` | [Zenodo](https://zenodo.org/records/25830844/files/delay-deadline-reserve-sequential-search-reproduction-1.0.1.zip?download=1) |

## Machine check before release

- `verify_delay_deadline_reserve.py` (-ISB, -ISBO): `ALL_POSITIVE_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-31 | [10.5281/zenodo.25830844](https://doi.org/10.5281/zenodo.25830844) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825152](https://doi.org/10.5281/zenodo.25825152) |

## Cite

```bibtex
@misc{jung25825151,
  author = {Jung, Henry Chan},
  title = {Never-Returning Thresholds in Sequential Distribution Search},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25830844}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
