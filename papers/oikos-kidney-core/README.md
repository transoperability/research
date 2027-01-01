# Donor thresholds for pairwise kidney exchange on triangles and five-vertex cliques

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-19 · Preprint · 10 pages

[Version DOI: 10.5281/zenodo.25396363](https://doi.org/10.5281/zenodo.25396363) · [All versions: 10.5281/zenodo.24705628](https://doi.org/10.5281/zenodo.24705628) · [Zenodo record](https://zenodo.org/records/25396363) · [한국어](README_KO.md)

**Keywords:** kidney exchange, weak core, altruistic donors, matchings, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In Gergely Csáji and Thanh Nguyen’s pairwise kidney exchange model, four unions of triangles and five-vertex cliques on 21, 42, 63, 84 vertices require exactly 1, 3, 5, 7 altruistic donors, respectively, for a nonempty supplemented weak core. Exhaustive enumeration combines the transplant counts attainable in separate cliques and compares the resulting outcomes with the exchanges available to coalitions. Edge-level mixed-integer feasibility tests cover the two smallest graphs, and the Lean 4 kernel checks an arithmetic lemma for strictly reducing two unmatched counts. Csáji and Nguyen give the one-donor threshold on the 21-vertex instance and exhibit arbitrarily large three-organization instances with empty supplemented weak core at donor budget |V|/18 − 3, where |V| counts the original vertices. A subsequent companion paper adopts the identical model, coalition-blocking, and donor-budget definitions and proves d^(*)(H_(a)) = 2a − 1 for all a ≥ 1 as well as the sharp ⌊2|V|/21⌋ ceiling for S₃-symmetric disjoint unions of odd cliques; the a = 1, …, 4 exhaustive computations here serve as an independent finite verification of that general formula, while the asymptotic threshold for unrestricted three-organization graphs remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_oikos-kidney-core.pdf](Jung_2026_oikos-kidney-core.pdf) | 132,022 | `cf3e3b7beff2a810a0013415f2bdc31cc641f903f224af57e6db27921071dc4b` | [Zenodo](https://zenodo.org/records/25396363/files/Jung_2026_oikos-kidney-core.pdf?download=1) |
| oikos-kidney-core-reproduction-1.0.2.zip | 155,435 | `e831d7b5ac1027e84fcae3e3d4d1151de9a946b61a08881a15ed7ea6ef9b0eaf` | [Zenodo](https://zenodo.org/records/25396363/files/oikos-kidney-core-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `raw`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `Kidney2_21.lean`: `'kidney_2_21_empty' depends on axioms: [propext, Quot.sound]`
- `verify_2_21_milp.py` (-ISB, -ISBO): `Unrestricted LP ceiling (all K_3..K_11 incl zeros) = 2/15 (0.13333333; 2/21=0.09523810)`
- `verify_core_exhaustive.py` (-ISB, -ISBO): `  d=7: NONEMPTY u=[5, 4, 4] m=[23, 24, 24]`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-19 | [10.5281/zenodo.25396363](https://doi.org/10.5281/zenodo.25396363) |

## Cite

```bibtex
@misc{jung24705628,
  author = {Jung, Henry Chan},
  title = {Donor thresholds for pairwise kidney exchange on triangles and five-vertex cliques},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25396363}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
