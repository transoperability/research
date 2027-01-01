# A sharper rate–weight bound for distance-three stabilizer codes

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-25 · Preprint · 9 pages

[Version DOI: 10.5281/zenodo.25628636](https://doi.org/10.5281/zenodo.25628636) · [All versions: 10.5281/zenodo.25548042](https://doi.org/10.5281/zenodo.25548042) · [Zenodo record](https://zenodo.org/records/25628636)

**Keywords:** quantum stabilizer codes, distance-three codes, rate-weight bound, generator weight, linear programming duality, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

How large can the encoding rate R = k/n of a binary stabilizer code [ [n, k, d; w] ] be when distance is at least d = 3 and every stabilizer generator has Pauli weight at most w? For k ≥ 1, d ≥ 3, and w ≥ 4, Wei, Han, He, Li, and Liu (arXiv:2601.19848v2, Theorem 4) established (4w + 1)(n − k) ≥ 12n + 1, giving asymptotic rate ceilings 5/17 at w = 4, 3/7 at w = 5, and 13/25 at w = 6. We prove the strictly stronger inequality (6w + 1)(n − k) ≥ 18n + 1 for every binary stabilizer code with k ≥ 1, d ≥ 3, and w ≥ 4, which implies R = (k)/(n) ≤ (6w-17)/(6w+1) - (1)/((6w+1)n). The resulting asymptotic ceilings are 7/25 (w = 4), 13/31 (w = 5), and 19/37 (w = 6), improving on the bound of Wei et al. by 6/((4w + 1)(6w + 1)) for every w ≥ 4. It is also pointwise stronger than the concurrent improvement 15n ≤ (5w + 1)(n − k) of Eriksson (2026). In particular, for weight-five generators the asymptotic ceiling 3/7 is not tight: 13/31 closes 10/31 ≈ 32.26% of the gap between 3/7 and the planar Banana-code rate 2/5 of Atia et al. (arXiv:2612.16538v1), while optimality of 2/5 and attainability of 13/31 remain open. Our proof keeps the active-core reduction, degree-2 column graph, incidence identity, and rigidity framework of Wei et al. and replaces their isolated-edge bound (F17) with a refined isolated-edge bound (A) and two parity lemmas (B), (C), combined as 3(A) + (B) + 2(C). Against the n ≤ 12 construction tables of Wei et al. (whose exact LP optima cover n ≤ 9), the bound shows zero contradictions; relative to Wei et al.’s analytic bound, the only newly excluded triple for n ≤ 12 and w ∈ {4, 5, 6} is [ [7, 2, 3; 4] ], and the smallest newly excluded parameter sets for n > 12 are [ [14, 4, 3; 4] ] and [ [19, 8, 3; 5] ].

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharper-rate-weight-bound-distance-three.pdf |  | `6a37f921db31d606154e902c66ab94af84c33586baac5962d33f563ae2598504` | [Zenodo](https://zenodo.org/records/25628636/files/Jung_2026_sharper-rate-weight-bound-distance-three.pdf?download=1) |
| sharper-rate-weight-bound-distance-three-reproduction-1.0.3.zip |  | `579c1490e47611b9f00f1a4da8e2de4bc5e7912c0951a787b9ea2251eb9ae45d` | [Zenodo](https://zenodo.org/records/25628636/files/sharper-rate-weight-bound-distance-three-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `INTAKE-LM-14_1.0.3.tex`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `raw`, `verify_rate_weight_bound.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `RateWeightBoundProof.lean`: `'RateWeightBound.concrete_newly_excluded_params' does not depend on any axioms`
- `verify_rate_weight_bound.c` (-O0, -O3): `STATUS=ALL_PASS`
- `check_against_known_codes.py` (-ISB, -ISBO): `first new exclusions: w=4 [[14,4]]: True False  w=5 [[19,8]]: True False`
- `verify_rate_weight_bound.py` (-ISB, -ISBO): `STATUS=ALL_PASS`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-25 | [10.5281/zenodo.25628636](https://doi.org/10.5281/zenodo.25628636) |
| 1.0.2 | 2026-12-25 | [10.5281/zenodo.25620823](https://doi.org/10.5281/zenodo.25620823) |
| 1.0.1 | 2026-12-25 | [10.5281/zenodo.25619065](https://doi.org/10.5281/zenodo.25619065) |
| 1.0.0 | 2026-12-23 | [10.5281/zenodo.25548043](https://doi.org/10.5281/zenodo.25548043) |

## Cite

```bibtex
@misc{jung25548042,
  author = {Jung, Henry Chan},
  title = {A sharper rate–weight bound for distance-three stabilizer codes},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25628636}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
