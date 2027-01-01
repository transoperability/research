# One-bit convexity indicators for the Erdős–Szekeres SAT encoding

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-27 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25682220](https://doi.org/10.5281/zenodo.25682220) · [All versions: 10.5281/zenodo.24706794](https://doi.org/10.5281/zenodo.24706794) · [Zenodo record](https://zenodo.org/records/25682220) · [한국어](README_KO.md)

**Keywords:** Erdős--Szekeres problem, convex polygons, SAT encodings, signotopes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We replace the fourteen selectors per four-point subset in Dumitru’s Erdős–Szekeres encoding by one nonconvexity indicator. Parity of the four cyclic orientation signs distinguishes the realizable convex and nonconvex patterns. After sorting by the horizontal coordinate, a second encoding uses twelve ternary clauses per four-point subset (reducible to eight ternary clauses using the standard four-clause ordered signotope block). A bundled Python replay regenerates the nine-point CNF and verifies a proof of unsatisfiability, recovering the classical value nine for convex pentagons. An exact finite-domain verifier separates the local sixteen-row signotope truth-table equivalence and single-quadruple clause irredundancy from the small-instance DPLL ablation at E(4) = 5. One convexity variable per four-set and the standard ordered signotope axioms appear earlier in the work of Subercaseaux, Mackey, Qian and Heule (following Scheucher), the two-case convex-quadrilateral split in Koshelev and Koshka, and the one-sided four-clause guard with four- and eight-clause local reification minima in the preprint of Zeng, Liu, Ratnavelu and Ong (accessible on ResearchGate; its cross-referenced SSRN record is marked withdrawn). It also checks a 32-point integer example with no convex heptagon. Whether 33 points always force a convex heptagon remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_mathematica-es7.pdf |  | `8631865e847d65432fc9ebb543e0f5e5a82bdef9aa833bc3fa775a8b2fb67a2a` | [Zenodo](https://zenodo.org/records/25682220/files/Jung_2026_mathematica-es7.pdf?download=1) |
| mathematica-es7-reproduction-1.0.4.zip |  | `b1af88f6073ecb69b7e640bae3b1ead625e78f299f643708ce3b24a045ac1f05` | [Zenodo](https://zenodo.org/records/25682220/files/mathematica-es7-reproduction-1.0.4.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `PREDICTIONS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_es7_20261201.py` (-ISB, -ISBO): `ALL STANDALONE VERIFICATIONS PASSED in 0.11s`
- `verify_es7_minimality_20261213.py` (-ISB, -ISBO): `MINIMALITY AND EQUIVALENCE VERIFIED: 8 signotope tuples, 4 irredundant indicator clauses, ES(4)=5`
- `verify_es7_p32.py` (-ISB, -ISBO): `P32 WITNESS VERIFIED: 3365856 seven-point subsets.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-27 | [10.5281/zenodo.25682220](https://doi.org/10.5281/zenodo.25682220) |
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25667401](https://doi.org/10.5281/zenodo.25667401) |
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25637940](https://doi.org/10.5281/zenodo.25637940) |

## Cite

```bibtex
@misc{jung24706794,
  author = {Jung, Henry Chan},
  title = {One-bit convexity indicators for the Erdős–Szekeres SAT encoding},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25682220}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
