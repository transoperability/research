# Pairwise veto proportionality admits constant diameter 3 under single swaps

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25828012](https://doi.org/10.5281/zenodo.25828012) · [All versions: 10.5281/zenodo.25828011](https://doi.org/10.5281/zenodo.25828011) · [Zenodo record](https://zenodo.org/records/25828012)

**Keywords:** multiwinner voting, Strong-PSC, PMVC, committee reconfiguration, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Haris Aziz, Yuhang Guo, and Patrick Lederer (Veto Proportionality in Multiwinner Voting with Ranked Preferences, arXiv:2611.19353v1 [cs.GT], November 14, 2026) introduce PMVC and Strong-PSC (the latter independently introduced as “Robust PSC” by Micha and Kizilkaya, 2026) under the Droop quota and ask in Section 4.4 whether Strong-PSC committees are connected under single-candidate swaps. Chris Dong and Jannik Peters (All’s Fair that Ends Fair? Reconfiguring Proportional Committees with Ordinal Preferences, arXiv:2612.13647v1 [cs.GT], December 8, 2026) answer that unweighted Droop-quota question affirmatively via the Ordered Exchange Property, proving connectivity and diameter at most k for unweighted Strong-PSC (and PSC). Complementing their result without duplicating its attribution, we prove three new results. First, via a greedy quota-reduction impossibility lemma and the Lower-of-Two Contraction, the unforbidden-pair graph G(R, w, m − 2) of every weighted strict profile (R, w) over m ≥ 3 candidates satisfies diam (G) ≤ 2 (sharp at m = 4, G = C₄). Consequently, whenever no singleton candidate is vetoed, PMVC(R, w, 2) ≅ L(G(rev (R), w, m − 2)) has constant diameter at most 3 independent of m (sharpening the linear m − 2 bound from Ordered Exchange duality). Second, we give an independent constructive STV proof extending Droop Strong-PSC connectivity to arbitrary non-negative real-weighted profiles (R, w) and explicitly state its profile-reversal dual for weighted PMVC(R, w, k). Third, we prove that pairwise geodesic reconfiguration (paths of length |W₁ W₂|) holds for Droop Strong-PSC(R, k) if and only if k ≤ 2: an explicit m = 5, k = 3, n = 8 witness achieves exact diameter 3 for both Strong-PSC(R, 3) and PMVC(rev (R), 2) (with all four direct swaps blocked), and lifts to an infinite family (m = k + 2, n = 7k + 3) for all k ≥ 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_pairwise-veto-proportionality-admits-constant-diameter.pdf |  | `20b6741b384eacbae49d010c91880e3f721de035989b8477bd6c1e251469019d` | [Zenodo](https://zenodo.org/records/25828012/files/Jung_2026_pairwise-veto-proportionality-admits-constant-diameter.pdf?download=1) |
| pairwise-veto-proportionality-admits-constant-diameter-reproduction-1.0.0.zip |  | `48215466fbd8eae91358c1f8bdb383d0d6055f9c810dfcdeeba4e4a336036085` | [Zenodo](https://zenodo.org/records/25828012/files/pairwise-veto-proportionality-admits-constant-diameter-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_spsc_pmvc_reconfig_diameter.c` (-O0, -O3): `FINGERPRINT FNV1A_64=358ec339fba8fee4`
- `verify_spsc_pmvc_reconfig_diameter.lean`: `'AlphaPkg263.t16_near_miss_dummy_w6' does not depend on any axioms`
- `verify_spsc_pmvc_reconfig_diameter.py` (-ISB, -ISBO): `FINGERPRINT FNV1A_64=358ec339fba8fee4`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828012](https://doi.org/10.5281/zenodo.25828012) |

## Cite

```bibtex
@misc{jung25828011,
  author = {Jung, Henry Chan},
  title = {Pairwise veto proportionality admits constant diameter 3 under single swaps},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25828012}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
