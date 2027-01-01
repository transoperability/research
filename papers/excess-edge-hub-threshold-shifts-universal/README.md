# Excess-Edge Hub-Threshold Shifts and Universal Bilateral Local-Star Immunity in Arbitrary Join Clusters Hk + Br under avg-EQ

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.1 · 2026-12-21 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25490472](https://doi.org/10.5281/zenodo.25490472) · [All versions: 10.5281/zenodo.25466106](https://doi.org/10.5281/zenodo.25466106) · [Zenodo record](https://zenodo.org/records/25490472)

**Keywords:** avg-EQ, arbitrary join cluster, excess-edge shift, bilateral local-star immunity, B2AGI, Transoperability, Theory of Transoperability, ToT, \textttavg-EQ

## Abstract

Two 38-vertex all-P₁ join clusters at k = 15, r = 4 illustrate how a single rim chord alters naked-core stability while leaving heavy-hub local-star immunity intact under the average-neighborhood egalitarian (avg-EQ) hedonic game: (K_(1, 11) ⊔ 3K₁) + C₄ (δ = 11) triggers a lower r = 4 hub veto (+58 > 0), whereas adding one rim chord e in (K_(1, 11) ⊔ 3K₁) + (C₄ + e) subtracts 2(N + 1) = 78 from the scaled apex gap and flips it negative (−20 < 0), erasing the veto and shifting the minimum hub degree upward from δ_(min)(15, 4, 0) = 11 to δ_(min)(15, 4, 1) = 12. Theorem 1 establishes the exact naked-core apex and rim payoff-gap identities for any join H_(k) + B_(r) (k ≥ 3, r ≥ 4) in terms of excess rim edges q = |E(B_(r))|−r. It proves that each excess rim edge shifts every apex (N + 1)-numerator by −2q, lifting the fixed-r hub-degree threshold δ_min(k,r,q) = √(2rk) + O(1) (from √(6k) at r = 3 to √(8k) at r = 4), while P_(k) + (C_(r) + e) (q = 1, k ≥ 4) still locks all three apex tiers onto r^(*) = 2k + 3. Theorem 2 proves universal bilateral local-star invariance: heavy-rim gaps are 100% H_(k)-invariant for every simple rim B_(r) with slope σ_(rim)^(′)(v₀) ≥ 0, and heavy-apex gaps are 100% B_(r)-invariant for every simple apex H_(k) with σ_(apex)(a₀) ≥ 0 and gap > 0. All identities (9,463 grid checks), 4 exhaustive connected-coalition SC(G) checks, and 2 boundary contrasts are verified in exact rational arithmetic.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_excess-edge-hub-threshold-shifts-universal.pdf](Jung_2026_excess-edge-hub-threshold-shifts-universal.pdf) | 151,057 | `aedd6c62629b3bdb2fece32d6c86e2e4df74a030c3336b14c87512a89725322d` | [Zenodo](https://zenodo.org/records/25490472/files/Jung_2026_excess-edge-hub-threshold-shifts-universal.pdf?download=1) |
| excess-edge-hub-threshold-shifts-universal-reproduction-1.0.1.zip | 156,461 | `b32f56a79dd0c8fe6f0116a3b54e4c0884d0c12dfa2095f2bf588b4b4d0b7d55` | [Zenodo](https://zenodo.org/records/25490472/files/excess-edge-hub-threshold-shifts-universal-reproduction-1.0.1.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_general_rim_avg_eq.py` (-ISB, -ISBO): `GRID_CHECKS=9463 INSTANCE_CHECKS=4 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.1 | 2026-12-21 | [10.5281/zenodo.25490472](https://doi.org/10.5281/zenodo.25490472) |
| 1.0.0 | 2026-12-21 | [10.5281/zenodo.25466107](https://doi.org/10.5281/zenodo.25466107) |

## Cite

```bibtex
@misc{jung25466106,
  author = {Jung, Henry Chan},
  title = {Excess-Edge Hub-Threshold Shifts and Universal Bilateral Local-Star Immunity in Arbitrary Join Clusters Hk + Br under avg-EQ},
  year = {2026},
  version = {1.0.1},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25490472}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
