# Dimension Frontiers for Counterexamples to Oertel's Mixed-Integer Centerpoint Conjecture

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-25 · Preprint · 11 pages

[Version DOI: 10.5281/zenodo.25617210](https://doi.org/10.5281/zenodo.25617210) · [All versions: 10.5281/zenodo.25578004](https://doi.org/10.5281/zenodo.25578004) · [Zenodo record](https://zenodo.org/records/25617210)

**Keywords:** mixed-integer centerpoint, Oertel conjecture, skewed-cut simplex, convex body, dimension frontier, exact rational verification, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Oertel conjectured that every convex body C ⊂ ℝ^(n) × ℝ^(d) of positive mixed-integer volume contains a point p ∈ S:= C ∩ (ℤ^(n) × ℝ^(d)) whose every closed halfspace captures at least 2^(−n)Γ_(d) of μ(S), where Γ_(d) = (d/(d + 1))^(d). Cheng and Kerger recently disproved this conjecture (arXiv:2612.36253v1), exhibiting a counterexample at (n, d) = (13, 5), counterexamples for all n ≥ 13 and d ≥ 5, a repository counterexample at (12, 5), and refutations of the weaker bound 2^(−n)/e for n ≥ 13 and d ≥ 10⁶. Building directly on their skewed-cut simplex-fibre construction, we establish a general convex-body realization lemma for weighted linear maps τ_(w) and obtain four exact results. First, by introducing a weighted linear map τ_(w) on {0, 1}¹² with weights w = (2, 1⁹) and pairing it with seven exact rational certificate rows at n = 12 (plus an eighth tail row at n = 13) verified via convexity in 1/d, we extend the n = 12 counterexample to every d ≥ 6. Second, we construct an explicit rational polytope counterexample at (n, d) = (16, 4) (hence for all n ≥ 16 at d = 4) using skew λ = 3/2, scaling 13: 7: 1, and m = 1770 tail fibres. Third, we prove an exact complete-square algebraic barrier showing that the two-inequality certificate (positive surplus and halfspace cut) for the balanced three-skewed-cut simplex-fibre construction cannot hold for any d ≤ 3 and any real skew λ > 0 (by symmetry x₂ ↔ x₃ we may assume a ≥ b, so the anchor fraction is u = a/(3(2a + b))); whether some member of the family is nevertheless a counterexample by a sharper depth estimate, and whether Oertel’s conjecture itself holds for d ≤ 3, remain open. Fourth, we obtain low-n refutations of the asymptotic bound ℱ(S) ≥ 2^(−n)/e for (12, d) with all d ≥ 107,127 and for (13, d) with all d ≥ 99,060 (thresholds of our sufficient condition). Every finite arithmetic check is verified by byte-identical pure-integer Python and ISO C99 programs (TOTAL_FNV1A_64 = 1e77374980bd1c79) and an independent exact polygon-clipping checker.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| dimension-frontiers-counterexamples-oertel-s-mixed-reproduction-1.0.4.zip |  | `78719e6f5062b85af25248ead0d12732243a9df3c08d7d775d753d9392dadb1a` | [Zenodo](https://zenodo.org/records/25617210/files/dimension-frontiers-counterexamples-oertel-s-mixed-reproduction-1.0.4.zip?download=1) |
| Jung_2026_dimension-frontiers-counterexamples-oertel-s-mixed.pdf |  | `1393ed254626b6286006c39c171bf65194c8e03639f331735c0ff6ee3600f291` | [Zenodo](https://zenodo.org/records/25617210/files/Jung_2026_dimension-frontiers-counterexamples-oertel-s-mixed.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `lean`, `paper`, `scripts`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `oertel_sharp_dimensions_proof.lean`: ` Quot.sound]`
- `verify_oertel_sharp_dimensions_c99.c` (-O0, -O3): `STATUS=PASS_ALL`
- `check_geometry_independent.py` (-ISB, -ISBO): `1/e thresholds: 107127 -> need 2d-1 > 2785280/13 ; n13: 3764224/19`
- `verify_oertel_sharp_dimensions.py` (-ISB, -ISBO): `STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-25 | [10.5281/zenodo.25617210](https://doi.org/10.5281/zenodo.25617210) |
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25608480](https://doi.org/10.5281/zenodo.25608480) |
| 1.0.1 | 2026-12-24 | [10.5281/zenodo.25578005](https://doi.org/10.5281/zenodo.25578005) |

## Cite

```bibtex
@misc{jung25578004,
  author = {Jung, Henry Chan},
  title = {Dimension Frontiers for Counterexamples to Oertel's Mixed-Integer Centerpoint Conjecture},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25617210}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
