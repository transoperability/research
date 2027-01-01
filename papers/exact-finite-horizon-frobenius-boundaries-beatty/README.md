# Exact Finite-Horizon Frobenius Boundaries, Beatty-Defect Hole Counts, and Dual-Cap Cut-Cone Realizability

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-26 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25656390](https://doi.org/10.5281/zenodo.25656390) · [All versions: 10.5281/zenodo.25446179](https://doi.org/10.5281/zenodo.25446179) · [Zenodo record](https://zenodo.org/records/25656390)

**Keywords:** Frobenius problem, finite-horizon numerical semigroups, Beatty sequences, Apery sets, cut-cone realizability, modular knapsack, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We answer Open Problem 2 of the Fibonacci phase-chamber study on the Lorentz cut-cone boundary for two negative block multiplicities, determining the exact finite-horizon Frobenius feasibility boundary under a negative cap 1 ≤ v_(j) ≤ V, and give a constructive sufficient cap for every s ≥ 2 with a₁ ≥ 2; the exact threshold for s ≥ 3 remains open. For two coprime negative block multiplicities 1 ≤ a₁ < a₂, we prove that the palindromic Frobenius window I_(V)(a₁, a₂) = [a₁a₂ + 1, (V + 1)(a₁ + a₂) − a₁a₂ − 1] achieves permanent contiguity among nonempty windows (V ≥ V_(min)(a₁, a₂)) at the exact threshold V_(perm)(a₁, a₂) = a₂ − 1 if a₂ = a₁ + 1 and V_(perm)(a₁, a₂) = a₂ if a₂ − a₁ ≥ 2. Throughout the entire non-empty sub-threshold regime V_(min)(a₁, a₂) ≤ V < a₂, we establish the exact closed-form Beatty-defect hole count H_a_1, a_2(V) = (V - a_1)(a_2 - V) - 2 ∑_u=1^a_2 - 1 - V ⌊ (a_1 u)/(a_2) ⌋, showing in particular that at V = a₂ − 1 the missing integers are precisely the a₂ − a₁ − 1 multiples of a₂ in I_(a₂ − 1)(a₁, a₂). As a striking consequence, H_(a₁, a₂)(V) is strictly non-monotone in V: we prove that every odd-gap-2 pair (a₁, a₁ + 2) (a₁ ≥ 3 odd), as well as higher-dome pairs such as (4, 11) (with hole sequence 0, 6, 10, 12, 10, 6, 0 for V = 5, …, 11), exhibits transient contiguity at V_(min) followed by hole reappearance before closing permanently at V = a₂. For general multi-block coprime tuples a = (a₁, …, a_(s)) (s ≥ 2, 2 ≤ a₁ ≤ … ≤ a_(s)), including tuples that are not pairwise coprime such as (6, 10, 15), we prove a constructive Apéry-set lifting bound V_(ap)(a) guaranteeing zero holes in I_(V)(a) for all V ≥ V_(ap)(a) and matching V_(perm)(a) sharply on explicit s = 3 instances. Finally, we couple these finite-horizon bounds with positive-side modular knapsack phase chambers to obtain an explicit dual-cap (U, V) cut-cone realizability theorem: for any finite set 𝒞_(U) ⊆ {1, …, U}^(m) of congruent phase-chamber configurations satisfying Q_(min)(U) ≥ g₊(a) + 1 and V ≥ V_(dual)(U; a), every u_(E) ∈ 𝒞_(U) admits balanced weights v ∈ {1, …, V}^(s), with full rank of the cut-variance orbit matrix certified on 14 explicit Fibonacci-chamber instances, and we verify chamber extinction and revival across the V = a₂ − 1 → a₂ and s = 3 thresholds via a standalone exact integer and rational verifier.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| exact-finite-horizon-frobenius-boundaries-beatty-reproduction-1.0.3.zip |  | `cdeb9382ff7c6188817eb2bb4666b95b6cbd68b6ded1f92bcafc709d37724e39` | [Zenodo](https://zenodo.org/records/25656390/files/exact-finite-horizon-frobenius-boundaries-beatty-reproduction-1.0.3.zip?download=1) |
| Jung_2026_exact-finite-horizon-frobenius-boundaries-beatty.pdf |  | `7f46107945ac949ee2d33784a296f7767142b59dd37e18c1bbda13c53b6f40fb` | [Zenodo](https://zenodo.org/records/25656390/files/Jung_2026_exact-finite-horizon-frobenius-boundaries-beatty.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `main.tex`, `verify_dualcap_frob.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_dualcap_frob.py` (-ISB, -ISBO): `  Suite 5: Sharp extinction->revival verified for s=2 (Q=55, V=10->11, v=[11, 1], det=-98573874756113988) and s=3 (Q=65,`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-26 | [10.5281/zenodo.25656390](https://doi.org/10.5281/zenodo.25656390) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25547648](https://doi.org/10.5281/zenodo.25547648) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25510624](https://doi.org/10.5281/zenodo.25510624) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25446180](https://doi.org/10.5281/zenodo.25446180) |

## Cite

```bibtex
@misc{jung25446179,
  author = {Jung, Henry Chan},
  title = {Exact Finite-Horizon Frobenius Boundaries, Beatty-Defect Hole Counts, and Dual-Cap Cut-Cone Realizability},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25656390}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
