# Root-Neighbor Cycle Excess and Pure-Module Peeling Collapse in Average-Degree-Equalized Coalition Games

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-19 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25395666](https://doi.org/10.5281/zenodo.25395666) · [All versions: 10.5281/zenodo.25395665](https://doi.org/10.5281/zenodo.25395665) · [Zenodo record](https://zenodo.org/records/25395666)

**Keywords:** coalition formation, average-degree equalization, cyclic pendant modules, strong core, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

In average-degree-equalized coalition games on connected base cores C where each core vertex w ∈ V(C) carries b_(w) ≥ 1 vertex-disjoint connected cyclic pendant modules M_(w, 1), …, M_(w, b_(w)) via single bridges wx_(w, j), every core-star payoff, neighbor veto, and hub-included peeling payoff is identically invariant under arbitrary internal edges preserving module order t_(w, j) and root degree r_(w, j), yet pure-module peeling M_(z, j) (without core hub z) can still collapse the grand coalition V. On K₄ with b = (1, 1, 1, 1) and t = (1, 5, 1, 1) (N = 12), adding a single chord to K_(1, 4) leaves every core-star and hub-included payoff unchanged yet flips u_(x₁)(M₁) − u_(x₁)(V) from −11/30 to +1/2 and breaks V ∈ SC(G) (0 → 1 blocker). On K₄ with b = (2, 1, 1, 1) and t = (2, 6, 1, 1) (N = 14, r₁ = 3), a distant triangle (c₁ = 1) keeps u_(x₁)(M₁) − u_(x₁)(V) = −1 < 0, whereas a root-adjacent triangle (c₁ = 1) flips it to +1/2 > 0. We prove three exact results: (i) cycle-blindness of all core-star and hub-included coalitions; (ii) an exact pure-module peeling identity and dual-threshold criterion governed by the root-neighbor internal degree sum Σ_(z, j)^(in) = ∑_(y ∈ N_(M_(z, j))(x_(z, j)))deg_(M_(z, j))(y) and minimum root-neighbor degree d_(min)^(in)(M_(z, j)); and (iii) exact two-hop cycle-excess localization Σ_(z, j)^(in) = r_(z, j) + 2c_(z, j)^(root) + c_(z, j)^(ext), proving that cyclomatic number c_(z, j) alone cannot predict collapse. All claims are verified in exact rational Python (168 invariance checks, 240 grid checks, 9 exhaustive instances, and 2 negative controls).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| root-neighbor-cycle-excess-pure-module-reproduction-1.0.0.zip | 103,920 | `46f2ee1628376614c787a93cf0aa33a4533cef40cac6d4e36061c4f39f881fef` | [Zenodo](https://zenodo.org/records/25395666/files/root-neighbor-cycle-excess-pure-module-reproduction-1.0.0.zip?download=1) |
| [Jung_2026_root-neighbor-cycle-excess-pure-module.pdf](Jung_2026_root-neighbor-cycle-excess-pure-module.pdf) | 95,741 | `ba1015c42fe96c5e06a52ca4814b6fca9c96df654e9abeeec8d86c9b55519ed0` | [Zenodo](https://zenodo.org/records/25395666/files/Jung_2026_root-neighbor-cycle-excess-pure-module.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_cyclic_module_avg_eq.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_cyclic_module_avg_eq.py` (-ISB, -ISBO): `INVARIANCE_CHECKS=168 GRID_CHECKS=240 INSTANCE_CHECKS=9 NEG_CONTROLS=2 STATUS=PASS_ALL`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25395666](https://doi.org/10.5281/zenodo.25395666) |

## Cite

```bibtex
@misc{jung25395665,
  author = {Jung, Henry Chan},
  title = {Root-Neighbor Cycle Excess and Pure-Module Peeling Collapse in Average-Degree-Equalized Coalition Games},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25395666}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
