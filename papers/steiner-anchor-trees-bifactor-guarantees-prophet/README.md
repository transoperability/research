# Steiner-Anchor Trees and Bifactor Guarantees for Prophet Prize-Collecting TSP

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2027-01-01 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25862728](https://doi.org/10.5281/zenodo.25862728) · [All versions: 10.5281/zenodo.25732932](https://doi.org/10.5281/zenodo.25732932) · [Zenodo record](https://zenodo.org/records/25862728)

**Keywords:** prize-collecting traveling salesman problem, single-sample prophet inequality, Steiner-anchor tree metrics, bifactor approximation, Lagrange multiplier preserving algorithm, Dickman distribution, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We prove five exact structural results extending the single-sample prophet inequality framework of MacRury, Miyake, and Toriello (arXiv:2612.40366v1) for the metric prize-collecting traveling salesman problem (PC-TSP). First, on any finite tree metric, retaining the full physical vertex set (including Steiner junctions) of the unique inclusion-minimal optimal subtree yields an O(|V|+n)-time algorithm with competitive ratio (3+√(3))/2 ≈ 2.366, strictly improving the general-metric 2+√(2) bound via exact lattice modularity and disjoint-subtree charging. Second, on the depth-2 broom tree B_(k), request-only anchors incur an augmentation coefficient 2k/(k + 1) → 2, whereas Steiner anchors halve it to k/(k + 1) < 1. Third, on general metrics, seeding iterative repair with a (γ_(C), γ_(P))-bifactor PC-TSP oracle (γ_(C) ≥ 0, γ_(P) > 0, γ_(P) ≤ γ_(C) + 2) at penalty b ⋅ w yields competitive ratio (γ_C+3+√((γ_C+1)^2+4γ_P))/2+ε for every fixed ε > 0 (via a sufficiently large harmonic grid s); in particular, deterministic Goemans–Williamson pruning produces a combinatorial (5+√(13))/2+ε ≈ 4.303+ε guarantee whose infimum (5+√(13))/2 lies below α_(MMT)(ρ) for every approximation ratio ρ above (7+√(13))/6 (so it beats that pairing once ε<α_MMT()-(5+√(13))/2). Fourth, inside the charging functional with fixed backbone bound C + bP, continuous Pareto scaling and the harmonic s-point grid are the unique global minimizers via exact telescoping sum-of-squares identities. Fifth, the discrete Dickman lower-bound coefficients factor exactly as c_(n, k) = ρ_(k)/n for 1 ≤ k < n, exposing the structural zero ρ₂ = 0 and finite-n non-monotonicity of the lower-bound sequence. All algebraic claims and finite exhaustive witnesses are verified in pure-rational Python and integer ISO C99, with a companion Lean 4.35.0 file containing sixteen algebraic fragments.

Open question. (1) Does a polynomial-time β-LMP (or (γ_(C), 1)-bifactor) approximation for general metric PC-TSP exist with β < 5/3? By Theorem (in the paper), any such algorithm gives a guarantee below 4 (and below the prior 4.0639 benchmark with [cited in the paper]); the pairing of [cited in the paper] with Alimi’s sub-3/2 ratio [cited in the paper] already lies slightly below 4, quantitatively, improving on the Alimi pairing (δ = 10⁻¹⁰⁸/16) needs β<5/3-(80)/(63)δ+O(δ^2), since … Start here. From the top directory of the companion archive, run: python3 verification/verify_prophet_pctsp_steiner_tree_lmp.py to reproduce all five exact suites, then test candidate LMP scaling rules against the integer benchmark _crit = …

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| steiner-anchor-trees-bifactor-guarantees-prophet-reproduction-1.0.4.zip | 196,802 | `35ca0fbcd4a7821495f74eb4c49ee381ba0335440b5dd61438d8dfa45b4d8c42` | [Zenodo](https://zenodo.org/records/25862728/files/steiner-anchor-trees-bifactor-guarantees-prophet-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_steiner-anchor-trees-bifactor-guarantees-prophet.pdf](Jung_2026_steiner-anchor-trees-bifactor-guarantees-prophet.pdf) | 164,241 | `aa5b7b335ebf9d44fb96168efd96ad12ef4dfb13bb4a26e6622136451e374784` | [Zenodo](https://zenodo.org/records/25862728/files/Jung_2026_steiner-anchor-trees-bifactor-guarantees-prophet.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `formal`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `prophet_pctsp_steiner_tree_lmp.lean`: `'MacRuryMiyakeToriello261240366.t16_dickman_backward_dp_step' depends on axioms: [propext, Quot.sound]`
- `verify_prophet_pctsp_steiner_tree_lmp.c` (-O0, -O3): `OVERALL: ALL_5_SUITES_PASS`
- `verify_prophet_pctsp_steiner_tree_lmp.py` (-ISB, -ISBO): `OVERALL: ALL_5_SUITES_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2027-01-01 | [10.5281/zenodo.25862728](https://doi.org/10.5281/zenodo.25862728) |
| 1.0.3 | 2026-12-29 | [10.5281/zenodo.25743781](https://doi.org/10.5281/zenodo.25743781) |
| 1.0.2 | 2026-12-29 | [10.5281/zenodo.25740783](https://doi.org/10.5281/zenodo.25740783) |
| 1.0.0 | 2026-12-29 | [10.5281/zenodo.25732933](https://doi.org/10.5281/zenodo.25732933) |

## Cite

```bibtex
@misc{jung25732932,
  author = {Jung, Henry Chan},
  title = {Steiner-Anchor Trees and Bifactor Guarantees for Prophet Prize-Collecting TSP},
  year = {2027},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25862728}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
