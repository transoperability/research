# One-bit convexity indicators for the Erdős–Szekeres SAT encoding

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2026-12-26 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25637940](https://doi.org/10.5281/zenodo.25637940) · [All versions: 10.5281/zenodo.24706794](https://doi.org/10.5281/zenodo.24706794) · [Zenodo record](https://zenodo.org/records/25637940) · [한국어](README_KO.md)

**Keywords:** Erdős--Szekeres problem, convex polygons, SAT encodings, signotopes, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

We replace the fourteen selectors per four-point subset in Dumitru’s Erdős–Szekeres encoding by one nonconvexity indicator. Parity of the four cyclic orientation signs distinguishes the realizable convex and nonconvex patterns. After sorting by the horizontal coordinate, a second encoding uses twelve ternary clauses per four-point subset. A bundled Python replay regenerates the nine-point CNF and verifies a proof of unsatisfiability, recovering the classical value nine for convex pentagons. An exact finite-domain verifier separates the local sixteen-row signotope truth-table equivalence and single-quadruple clause irredundancy from the small-instance DPLL ablation at E(4) = 5. The same indicator, its four-clause one-sided form, and the four- and eight-clause local reification minima appear earlier in the preprint of Zeng, Liu, Ratnavelu and Ong (accessible on ResearchGate; its cross-referenced SSRN record is marked withdrawn). It also checks a 32-point integer example with no convex heptagon. The upper bound of 33 for convex heptagons remains open.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_mathematica-es7.pdf](Jung_2026_mathematica-es7.pdf) | 98,802 | `e28eee4464fd4e4d9aaa3c94849675557382581bdee2f7d7ad599c39eefb0445` | [Zenodo](https://zenodo.org/records/25637940/files/Jung_2026_mathematica-es7.pdf?download=1) |
| mathematica-es7-reproduction-1.0.2.zip | 172,974 | `eb40b618ed1bc269b6c0eedc5c6c3008602b1a641ecb0c1de07efb9877478ca5` | [Zenodo](https://zenodo.org/records/25637940/files/mathematica-es7-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `PREDICTIONS.md`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_es7_20261201.py` (-ISB, -ISBO): `ALL STANDALONE VERIFICATIONS PASSED in 0.07s`
- `verify_es7_minimality_20261213.py` (-ISB, -ISBO): `MINIMALITY AND EQUIVALENCE VERIFIED: 8 signotope tuples, 4 irredundant indicator clauses, ES(4)=5`
- `verify_es7_p32.py` (-ISB, -ISBO): `P32 WITNESS VERIFIED: 3365856 seven-point subsets.`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2026-12-26 | [10.5281/zenodo.25637940](https://doi.org/10.5281/zenodo.25637940) |

## Cite

```bibtex
@misc{jung24706794,
  author = {Jung, Henry Chan},
  title = {One-bit convexity indicators for the Erdős–Szekeres SAT encoding},
  year = {2026},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25637940}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
