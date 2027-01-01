# Jump-Target-Shifting Regimes and Exact Reachability in Full-Suffix Jump-Peel

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25673448](https://doi.org/10.5281/zenodo.25673448) · [All versions: 10.5281/zenodo.25624530](https://doi.org/10.5281/zenodo.25624530) · [Zenodo record](https://zenodo.org/records/25673448)

**Keywords:** laminar fault detours, jump-peel water-filling, jump-target shifting, forced core, reachability criterion, integer convex optimization, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Joint pre-peel and post-peel tie-break invariance in Full-Suffix Jump-Peel assumed that the first violated suffix level k^(*)(σ):= min ({k > r: H_(S_(k))(h̃^((r), σ)) > W_(k)} ∪ {∞}) is invariant across all pre-peel tie-breaking permutations σ ∈ 𝔖_(|S_(r)|). Here we remove that invariance assumption completely. Using the common water level λ_(r) (for W_(r) ≥ 1), forced core h, tie-hit count m_(r), and per-level tie-slot bounds a_(k)^(min) = max (0, m_(r) − t_(out)(k)) and a_(k)^(max) = min (m_(r), t_(S_(k))) where t_(out)(k):= ∑_(p ∈ S_(r) S_(k))c_(p), we prove two index-free theorems: (i) unconditionally for all separable integer-convex costs, the extreme reachable targets k_(min) = min 𝒦_(r) and k_(max) = max 𝒦_(r) are attained simultaneously by innermost-first and outermost-first laminar ring orders; and (ii) when every site carries at most one λ_(r)-tie slot, a finite target k lies in 𝒦_(r):= {k^(*)(σ): σ ∈ 𝔖_(|S_(r)|)} if and only if a_(k)^(max) ≥ L_(k) and max (L_(k), a_(j)^(min)) ≤ U_(j) for all r < j < k, where L_(k) = max (0, 1 − δ₀(k)) and U_(k) = −δ₀(k). For multi-slot sites this criterion is necessary but not sufficient; we give a minimal L = 2 counterexample where 𝒦₀ = {1, ∞} despite level 2 passing the inequality. Under single-slot ties, 𝒦_(r) need not be contiguous: we exhibit L = 4 instances with reachable sets {1, 3, ∞} (skipping level 2) and {1, 2, ∞} (skipping level 3), where ∞ denotes no jump. Exhaustive dual-mode pure-integer verification over all 528 pre-peel permutations across 10 strictly convex quadratic instances (L ∈ {3, 4}, c_(p) ≤ 1) plus the multi-slot regression confirms all four regimes (INVARIANT, SHIFT, VANISH, GAPPED) exactly.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| jump-target-shifting-regimes-exact-reachability-reproduction-1.0.2.zip |  | `dd06f820e82a18214795c225639aeeb92540dcc387e3d7f2df6fbe989ee4f627` | [Zenodo](https://zenodo.org/records/25673448/files/jump-target-shifting-regimes-exact-reachability-reproduction-1.0.2.zip?download=1) |
| Jung_2026_jump-target-shifting-regimes-exact-reachability.pdf |  | `9e6d2fc4683c1ffda337a1e48c0747af7a2aa26dcc941c3b1a9f3edf3efeb10b` | [Zenodo](https://zenodo.org/records/25673448/files/Jung_2026_jump-target-shifting-regimes-exact-reachability.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`RUN_RECORD.txt`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_self_w2_p01_oq24.py` (-ISB, -ISBO): `SUMMARY PASSED=10 FAILED=0 INSTANCES=10 TOTAL_PERMS=528 MAX_CP=1 MULTISLOT_REGR=PASS ALL_REGIMES=True REGIME_REGR=PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-27 | [10.5281/zenodo.25673448](https://doi.org/10.5281/zenodo.25673448) |
| 1.0.1 | 2026-12-27 | [10.5281/zenodo.25662770](https://doi.org/10.5281/zenodo.25662770) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25624531](https://doi.org/10.5281/zenodo.25624531) |

## Cite

```bibtex
@misc{jung25624530,
  author = {Jung, Henry Chan},
  title = {Jump-Target-Shifting Regimes and Exact Reachability in Full-Suffix Jump-Peel},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25673448}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
