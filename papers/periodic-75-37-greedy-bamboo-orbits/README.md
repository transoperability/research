# Periodic 75/37 Greedy Bamboo Orbits and Minimal n=9 Counterexample

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-31 · Preprint · 2 pages

[Version DOI: 10.5281/zenodo.25825587](https://doi.org/10.5281/zenodo.25825587) · [All versions: 10.5281/zenodo.25825586](https://doi.org/10.5281/zenodo.25825586) · [Zenodo record](https://zenodo.org/records/25825587)

**Keywords:** bamboo garden trimming, greedy algorithm, periodic orbit, competitive ratio, scheduling, counterexample, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Building on Jasińska and Kuszmaul (arXiv:2612.39661v1, 2026), who disproved that Greedy keeps bamboo garden trimming backlog at most 2 and left open whether height exceeds 2 infinitely often (§2.1), we prove four exact results. (1) For all sufficiently large integer r₂ and sufficiently small ε ∈ (0, 10⁻³), we construct an infinite family of strictly tie-free periodic Greedy orbits exceeding height 2 infinitely often with exact asymptotic peak 75/37 = 2.027027… > 2, certified explicitly at n = 38, P = 126 (S = 10,000,001, non-zero periodic initial state, peak 20,040,000/10,000,001). (2) Starting from all heights 0, we reduce the smallest known distinct-rate tie-free counterexample from n = 10 (prior Zenodo record 10.5281/zenodo.25622564) to n = 9 (w = (503,177,144,126, 11^(×5)), S = 1005, peak 2012/1005 at step 96), with companion witnesses at n = 9 (S = 1372, peak 2748/1372) and n = 10 (S = 345, peak 692/345). (3) We record a cascading-slingshot witness reaching 4,004,815/1,848,494 = 2.16652853… at n = 2670 (below the prior global record 2.18024 at n = 5903). (4) We include an independent exhaustive integer reproof that every instance with n ≤ 3 maintains backlog at most 2 (max ratio 50/27 across 2925 configurations), narrowing n_(min) ∈ {4, …, 9}.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_periodic-75-37-greedy-bamboo-orbits.pdf |  | `1c118e9a374f260f23ab19735f41654b0701cafe3453e86ab9a7606a9cd66298` | [Zenodo](https://zenodo.org/records/25825587/files/Jung_2026_periodic-75-37-greedy-bamboo-orbits.pdf?download=1) |
| periodic-75-37-greedy-bamboo-orbits-reproduction-1.0.0.zip |  | `1b24121dbf38ae1c956fa150b29bfd376cb0b5272015f547ec3e2091e4ee04c6` | [Zenodo](https://zenodo.org/records/25825587/files/periodic-75-37-greedy-bamboo-orbits-reproduction-1.0.0.zip?download=1) |

## Machine check before release

- `verify_bamboo_greedy.c` (-O0, -O3): `ALL_CHECKS_PASS`
- `verify_bamboo_greedy.lean`: `'AlphaPkg285.thm16_continuum_reservoir_constant' does not depend on any axioms`
- `verify_bamboo_greedy.py` (-ISB, -ISBO): `ALL_CHECKS_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25825587](https://doi.org/10.5281/zenodo.25825587) |

## Cite

```bibtex
@misc{jung25825586,
  author = {Jung, Henry Chan},
  title = {Periodic 75/37 Greedy Bamboo Orbits and Minimal n=9 Counterexample},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25825587}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
