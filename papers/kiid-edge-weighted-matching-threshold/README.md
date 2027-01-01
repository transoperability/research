# Cubic Threshold and a Certified Poisson-Arrival Rate Improvement for Edge-Weighted Online Matching under KIID

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.7 · 2026-12-30 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25787307](https://doi.org/10.5281/zenodo.25787307) · [All versions: 10.5281/zenodo.25732967](https://doi.org/10.5281/zenodo.25732967) · [Zenodo record](https://zenodo.org/records/25787307)

**Keywords:** edge-weighted online matching, KIID edge arrivals, penultimate-edge protection, exact integer verification, competitive ratio, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Within the KIID edge-arrival model of edge-weighted online matching introduced in the Two-Suggested Matching framework of Feng, Li, and Wu (arXiv:2612.40856v1, competitive ratio 0.6928 in Section 6 for every finite horizon m), we analyze a time-aware penultimate-edge protection policy Π_(P3) layered strictly on top of Section 6 preprocessing and virtual-trigger cyclic availability (Section 6 retains the preprocessing table of Section 5, including the 1/5 rule on initial P₃). Declining the middle edge of a three-edge segment left available in a cyclic availability pattern while the remaining time exceeds t₃^(*) = −ln u^(*) ≈ 0.59136023, that is, for arrival times s < 1 − t₃^(*) ≈ 0.40864 (for m uniform draws: while V₃ > 1), where u^(*) ≈ 0.5535737 is the unique real root of 2u³ + 3u − 2 = 0, yields an exact integer (−6, −9) two-mode subsolution that cancels s² and L/m identically for all m ≥ 9 and L ∈ {8, …, m}. Under independent rate-one Poisson arrivals this gives selection probability at least 0.3592909 for every exclusive edge of an initial P₁, P₂ or P₃, of every even cycle C_(L) (L ≥ 4 even), and of the boundary-rule (P_(ℓ), ℓ ≥ 4 even) and virtual-trigger (P_(ℓ), 5 ≤ ℓ < m odd, rate-one trigger) cyclic patterns of Section 6.4 of; at which the Section 6 ratio formula of exceeds 0.693515 (mixing q = 349/10,000); for m uniform draws the bound has only been checked numerically, for m ≤ 200 and m ∈ {250,400}. We derive the closed form of A(1) and the optimal mixing rule q^(*)(r) that unifies all ratio rows. Numerical integration suggests that a two-threshold extension Π_(2T) (t₅^(*) = 0.797) reaches ratio-formula values above 0.69369 and 0.69434, and that the Bellman optimum on long cycles gives 0.69437364 < 0.69438. We also record the arithmetic check 3e⁻¹ > 1 relevant to P₄ rejection, stationary C₆ impossibility at α = 1/2, tightness of Lemma 6.5 in on matching type graphs, the offline prophet ratio p/(1 + p) ≈ 0.387300, and we record that (3p − 1)(5 − 3p)/3 > 0.9273, without proving a barrier for three-matching schemes. Exact-integer programs check the algebraic identities, the lower bound on A(1), all 9 ≤ m ≤ 160 values of A_(m), and the final ratio arithmetic; the two-threshold and Bellman rates are numerical evaluations, and the accompanying Lean 4 file has not been compiled.

Open question. Finite horizons and the odd path P_(m). Prove the bound of Theorem (in the paper) for every finite horizon m with uniform draws, and treat the odd path P_(m), for which no virtual trigger is available.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| kiid-edge-weighted-matching-threshold-reproduction-1.0.7.zip |  | `6b2ddfcc48730215391a200e5ec5da446781b61ce9c780f23f99198b87f4e3a2` | [Zenodo](https://zenodo.org/records/25787307/files/kiid-edge-weighted-matching-threshold-reproduction-1.0.7.zip?download=1) |
| Jung_2026_kiid-edge-weighted-matching-threshold.pdf |  | `5751d90b708a7c995b5de373af728385fb3a1493cf97598d6a98762510410b33` | [Zenodo](https://zenodo.org/records/25787307/files/Jung_2026_kiid-edge-weighted-matching-threshold.pdf?download=1) |

## Machine check before release

- `KiidMatchingPenultimateBarrier.lean`: `'KiidMatchingPenultimateBarrier.t16_prophet_and_3matching_expr' does not depend on any axioms`
- `verify_kiid_matching.c` (-O0, -O3): `ALL_CHECKS=PASS`
- `verify_kiid_matching.py` (-ISB, -ISBO): `ALL_CHECKS=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.7 | 2026-12-30 | [10.5281/zenodo.25787307](https://doi.org/10.5281/zenodo.25787307) |
| 1.0.6 | 2026-12-30 | [10.5281/zenodo.25779976](https://doi.org/10.5281/zenodo.25779976) |
| 1.0.5 | 2026-12-30 | [10.5281/zenodo.25775648](https://doi.org/10.5281/zenodo.25775648) |
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25772056](https://doi.org/10.5281/zenodo.25772056) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25745401](https://doi.org/10.5281/zenodo.25745401) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25740020](https://doi.org/10.5281/zenodo.25740020) |
| 1.0.1 | 2026-12-29 | [10.5281/zenodo.25735941](https://doi.org/10.5281/zenodo.25735941) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25732968](https://doi.org/10.5281/zenodo.25732968) |

## Cite

```bibtex
@misc{jung25732967,
  author = {Jung, Henry Chan},
  title = {Cubic Threshold and a Certified Poisson-Arrival Rate Improvement for Edge-Weighted Online Matching under KIID},
  year = {2026},
  version = {1.0.7},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25787307}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
