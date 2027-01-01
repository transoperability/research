# Facet planarity in folded and flat Miura-ori and Rosette origami

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.4 · 2026-12-20 · Preprint · 18 pages

[Version DOI: 10.5281/zenodo.25421718](https://doi.org/10.5281/zenodo.25421718) · [All versions: 10.5281/zenodo.24704899](https://doi.org/10.5281/zenodo.24704899) · [Zenodo record](https://zenodo.org/records/25421718) · [한국어](README_KO.md)

**Keywords:** rigid origami, Miura-ori, facet planarity, infinitesimal rigidity, self-stress, linear matroid, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In the facet-selection problem of Rongxuan Li and Gary P. T. Choi, an explicit 10 × 10 Miura-ori patch requires 36 facets held planar when folded and 100 when flat to attain the internal velocity dimension imposed by all facets. Each quadrilateral contributes one planarity row, so the minimum is the rank gained by adjoining all planarity rows to the bar matrix. Rational and modular elimination, with matching rank bounds, establish the counts for five pairs of placements. The folded counts recover Li and Choi’s rectangular formula. When facets have distinct positive fixed costs and each contributes at most one independent constraint, cost-ordered independent selection yields a minimum-cost basis by the linear matroid minimum-cost basis theorem, whereas an abstract two-dimensional row-bundle counterexample shows that this guarantee fails when a single facet bundles multiple rows. In the folded chains of one, two and three Double Rosettes, the minimum is three facets per copy, whereas the Most Efficient rule with all remaining facets eligible and ties broken in facet list order uses four per copy. A bar self-stress gives exactly two second-order velocity lines in the flat 2 × 2 patch. The decomposition of the second-order direction set for the flat 3 × 3 patch is not determined in this paper.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| techne-origami-cosheaf-control-reproduction-1.0.4.zip | 192,536 | `791ef8338f09dcffe2a27a9bad02ab3f4f10e0982894ee1dcba201c64bb6aad3` | [Zenodo](https://zenodo.org/records/25421718/files/techne-origami-cosheaf-control-reproduction-1.0.4.zip?download=1) |
| [Jung_2026_techne-origami-cosheaf-control.pdf](Jung_2026_techne-origami-cosheaf-control.pdf) | 144,726 | `bbc9d0cb5c9bd84049e12f572ea00bee757b25329df688e4e876d1e2d295ce91` | [Zenodo](https://zenodo.org/records/25421718/files/Jung_2026_techne-origami-cosheaf-control.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `RUN_RECORD.md`, `SHA256SUMS`, `certificates`, `paper`, `verification`, `witnesses`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_origami_cosheaf_v1.py` (-ISB, -ISBO): `ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 `
- `verify_origami_cosheaf_v2.py` (-ISB, -ISBO): `ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 `
- `verify_origami_cosheaf_v3.py` (-ISB, -ISBO): `ORIGAMI_COSHEAF_PASS miura_10x10_opt=36/100 flat_10x10_opt=100/100 slit4x4_opt=13/16 diamond_circuits=4/4 rosette_OPT=3 `
- `verify_weighted_matroid_counterexample.py` (-ISB, -ISBO): `WEIGHTED_COUNTEREXAMPLE_PASS greedy_cost=6(f1,f2) ratio_greedy_cost=6(f1,f2) opt_cost=5(f3)`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.4 | 2026-12-20 | [10.5281/zenodo.25421718](https://doi.org/10.5281/zenodo.25421718) |
| 1.0.3 | 2026-12-16 | [10.5281/zenodo.25260496](https://doi.org/10.5281/zenodo.25260496) |

## Cite

```bibtex
@misc{jung24704899,
  author = {Jung, Henry Chan},
  title = {Facet planarity in folded and flat Miura-ori and Rosette origami},
  year = {2026},
  version = {1.0.4},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25421718}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
