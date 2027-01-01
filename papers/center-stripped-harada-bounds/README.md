# Center-Stripped Commuting-Pair Inequalities and Sharp Harada Lower Bounds for Finite p-Groups

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25661331](https://doi.org/10.5281/zenodo.25661331) · [All versions: 10.5281/zenodo.25632049](https://doi.org/10.5281/zenodo.25632049) · [Zenodo record](https://zenodo.org/records/25661331)

**Keywords:** Harada number, finite p-groups, commuting pairs, conjugacy class sizes, Farkas dual certificate, B2AGI, Transoperability, Theory of Transoperability, ToT, finite $p$-groups, Farkas dual certificate. \textbfMSC 2020: 20D15, 20C15

## Abstract

For a finite group G, its Harada number is h(G) = (∏_(K ∈ Cl (G))|K|)/(∏_(χ ∈ Irr(G))χ(1)). Building on Harouni’s commuting-pair proof of Harada’s conjecture II for finite nilpotent groups (arXiv:2612.10552v1) and sharp lower bound h(G) ≥ 2¹⁴ at order 512 (arXiv:2612.39587v1), we introduce a center-stripped commuting-pair inequality together with a sharp local-centralizer upper bound S_(nc)(G) ≤ U(G) for finite p-groups, attained on all dihedral groups and on explicit 2-, 3-, and 5-groups (). Answering the natural next question of whether h(G) ≥ 2^(2n − 4) persists beyond order 512, we give a computer-assisted proof via exact rational Farkas dual certificates that h(G) ≥ 2^(2n − 4) for every nonabelian 2-group of order 2^(n) with 3 ≤ n ≤ 12 (83,581 certified feasible quadruples, 0 failures), with equality for 5 ≤ n ≤ 12 if and only if |G: G^(′)| = 4 (). At order 512 this directly eliminates Harouni’s two residual distributions without his Lemma 5 (68104 < 74682.3 and 56320 < 67086.1). For all primes p ≥ 2, we prove universal closed-form lower bounds at orders p³, p⁴, p⁵ () and evaluate h(G) = p^(p(p − 1)(n − 2)) for p-groups of maximal class with an abelian maximal subgroup, supplying an explicit existence family ().

Open question. All-order 2-group rigidity (n ≥ 13): Does h(G) ≥ 2^(2n − 4) hold for every nonabelian 2-group of order 2^(n) across all n ≥ 3 (with equality for n ≥ 5 iff |G: G^(′)| = 4)? Our exhaustive certificates stop at n = 12 (|G| = 4096), and the fractional LP relaxation barrier above n = 12 remains open (margins at higher n are not checked here). Start here: Test the critical regime (n_(z), n_(q), k) = (1, 3, 2^(n − 4) + 9) for p = 2, n ≥ 13, and order p⁶ (p = 3, 5) by extending verification/check_harada_independent.py.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_center-stripped-harada-bounds.pdf |  | `c79dfc32756e42cb4cb7320d6ccc8121ed7c149eb1287c7ce64884f364fedc51` | [Zenodo](https://zenodo.org/records/25661331/files/Jung_2026_center-stripped-harada-bounds.pdf?download=1) |
| center-stripped-harada-bounds-reproduction-1.0.3.zip |  | `eb76dc9c0354d01016000ff5d7544991e56b37b2e800ff5cd5aa978d0a3b0c0f` | [Zenodo](https://zenodo.org/records/25661331/files/center-stripped-harada-bounds-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper`, `verification`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `harouni_harada_bounds.lean`: `'HarouniHaradaBounds.T13_order_1024_full_farkas_cshk' depends on axioms: [propext, Classical.choice, Quot.sound]`
- `verify_harouni_harada_bounds.c` (-O0, -O3): `ALL_CHECKS_PASSED`
- `check_harada_independent.py` (-ISB, -ISBO): `INDEPENDENT_CHECK_PASSED`
- `verify_harouni_harada_bounds.py` (-ISB, -ISBO): `ALL_CHECKS_PASSED`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25661331](https://doi.org/10.5281/zenodo.25661331) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25640639](https://doi.org/10.5281/zenodo.25640639) |
| 1.0.1 | 2026-12-26 | [10.5281/zenodo.25635103](https://doi.org/10.5281/zenodo.25635103) |
| 1.0.0 | 2026-12-25 | [10.5281/zenodo.25632050](https://doi.org/10.5281/zenodo.25632050) |

## Cite

```bibtex
@misc{jung25632049,
  author = {Jung, Henry Chan},
  title = {Center-Stripped Commuting-Pair Inequalities and Sharp Harada Lower Bounds for Finite p-Groups},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25661331}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
