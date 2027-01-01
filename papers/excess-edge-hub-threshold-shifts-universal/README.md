# Excess-Edge Hub Thresholds and Local-Star Immunity in Join Clusters under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-30 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25778312](https://doi.org/10.5281/zenodo.25778312) · [All versions: 10.5281/zenodo.25466106](https://doi.org/10.5281/zenodo.25466106) · [Zenodo record](https://zenodo.org/records/25778312)

**Keywords:** avg-EQ, arbitrary join cluster, excess-edge shift, bilateral local-star immunity, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

Two 38-vertex all-P₁ join clusters at k = 15, r = 4 illustrate how a single rim chord changes the sign of the star centre’s naked-core payoff gap while leaving heavy-hub local-star immunity intact under the average-based equal-treatment (avg-EQ) altruistic hedonic game of Kerkmann et al.: (K_(1, 11) ⊔ 3K₁) + C₄ (δ = 11) has a hub veto at the star centre (+58 > 0), whereas adding one rim chord e in (K_(1, 11) ⊔ 3K₁) + (C₄ + e) subtracts 2(N + 1) = 78 from the scaled apex gap and flips it negative (−20 < 0), erasing that hub veto and shifting the minimum hub degree upward from δ_(min)(15, 4, 0) = 11 to δ_(min)(15, 4, 1) = 12. In both clusters all four rim vertices still strictly prefer the grand coalition (scaled rim gaps: 1653 for C₄; 1672 and 1575 for the rim vertices of degree 3 and 2 in C₄ + e), so the naked core blocks in neither. Theorem 1 establishes the exact naked-core apex and rim payoff-gap identities for any join H_(k) + B_(r) (k ≥ 3, r ≥ 4) in terms of excess rim edges q = |E(B_(r))|−r. Each excess rim edge shifts every apex (N + 1)-numerator by −2 (total shift −2q), lifting the hub-degree threshold δ_min(k,r,q) = √(2rk) + O(1) (fixed r, q, as k → ∞; the same quadratic extends formally to r = 3, giving √(6k) versus √(8k) at r = 4), while, at N = 2m, P_(k) + (C_(r) + e) (q = 1, k ≥ 4) still locks all three apex tiers (k ≥ 5; two tiers at k = 4) onto r^(*) = 2k + 3. Theorem 2 proves universal bilateral local-star invariance: heavy-rim gaps are H_(k)-invariant for every simple rim B_(r) (with nonnegative linear slope σ_(rim)^(′)(v₀) ≥ 0), and heavy-apex gaps are B_(r)-invariant for every simple apex H_(k) (with σ_(apex)(a₀) ≥ 0 and strictly positive gap for all p ≥ 1). Finite checks (9,463 grid checks on H_(k) = P_(k) and B_(r) ∈ {C_(r), C_(r) + e, K_(r)}, 4 exhaustive connected-coalition SC(G) checks, and 2 boundary contrasts) corroborate the theorems in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| excess-edge-hub-threshold-shifts-universal-reproduction-1.0.4.zip |  | `7aaf088e5e5ad768e84096526a7662a95b450fa83eeaea107aac3f1b63a5b742` | [Zenodo](https://zenodo.org/records/25778312/files/excess-edge-hub-threshold-shifts-universal-reproduction-1.0.4.zip?download=1) |
| Jung_2026_excess-edge-hub-threshold-shifts-universal.pdf |  | `a3d253ac9bc5008de6d5e4a63d4c13b1e890b8015a691aed2301ef9d6b8057f4` | [Zenodo](https://zenodo.org/records/25778312/files/Jung_2026_excess-edge-hub-threshold-shifts-universal.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_general_rim_avg_eq.py` (-ISB, -ISBO): `GRID_CHECKS=9463 INSTANCE_CHECKS=4 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-30 | [10.5281/zenodo.25778312](https://doi.org/10.5281/zenodo.25778312) |
| 1.0.3 | 2026-12-30 | [10.5281/zenodo.25775288](https://doi.org/10.5281/zenodo.25775288) |
| 1.0.2 | 2026-12-30 | [10.5281/zenodo.25770892](https://doi.org/10.5281/zenodo.25770892) |
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25490472](https://doi.org/10.5281/zenodo.25490472) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466107](https://doi.org/10.5281/zenodo.25466107) |

## Cite

```bibtex
@misc{jung25466106,
  author = {Jung, Henry Chan},
  title = {Excess-Edge Hub Thresholds and Local-Star Immunity in Join Clusters under avg-EQ},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25778312}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
