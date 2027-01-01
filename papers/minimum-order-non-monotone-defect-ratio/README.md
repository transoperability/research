# textbfThe Minimum-Order Non-Monotone Defect Ratio: Sharp Thresholds nmin=3 and nmin(tree)=4, and a Degree-6 Positivity Certificate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.0 · 2026-12-20 · Preprint · 4 pages

[Version DOI: 10.5281/zenodo.25435533](https://doi.org/10.5281/zenodo.25435533) · [All versions: 10.5281/zenodo.25435532](https://doi.org/10.5281/zenodo.25435532) · [Zenodo record](https://zenodo.org/records/25435533)

**Keywords:** B2AGI, Transoperability, Theory of Transoperability, ToT, neighborhood-supported weightings, $C_4$-free graphs, unbalanced graph blow-up, defect ratio, total positivity, unimodality

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless C₄-free graph G with δ(G) ≥ 1 and positive integer weights k ∈ ℤ_(≥ 1)^(V(G)), the upper-bound defect splits exactly into twin-duplication and shared-block components, D(G(k), â) = D_(twin)(â) + D_(block)(â), whose ratio R(â) = D_(twin)(â)/D_(block)(â) was recently shown to be non-monotone in the budget â on a 12-vertex tree. We determine the exact minimum base-graph order for non-monotonicity: n_(min) = 3 among all connected C₄-free graphs (uniquely achieved by the triangle K₃) and n_(min)^(tree) = 4 among all trees (uniquely achieved by the path P₄). First, we prove that every star K_(1, s) (s ≥ 2) produces a strictly monotone (or constant) ratio on ℤ_(≥ 2) via strict total positivity of order 2 (STP₂), ruling out all connected graphs on n ≤ 2 vertices and all trees on n ≤ 3 vertices. Second, we exhibit the 8-vertex blow-up K₃(1, 2, 5) and the 9-vertex blow-up P₄(1, 2, 5, 1), both sharing the identical ratio R(â) = (4W(3, â) + W(6, â))/(W(2, â) + W(5, â)), with R(2) = 27/11 > R(3) = 39/16 < R(4) = 42/17. Third, canceling the universal factor (â − 1) yields a reduced degree-4/3 rational function whose forward finite difference factors as â(â − 1)Δ_(red)(â); shifting to u = â − 3 produces a degree-6 certificate with strictly positive integer coefficients, proving global strict unimodality on all of ℤ_(≥ 2) with unique minimum 39/16 at â = 3.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_minimum-order-non-monotone-defect-ratio.pdf](Jung_2026_minimum-order-non-monotone-defect-ratio.pdf) | 119,162 | `4581768956377a96837f6d9283d35e748eadcc58d0784ab5deed79f0a35f87cc` | [Zenodo](https://zenodo.org/records/25435533/files/Jung_2026_minimum-order-non-monotone-defect-ratio.pdf?download=1) |
| minimum-order-non-monotone-defect-ratio-reproduction-1.0.0.zip | 124,752 | `d1fffc6501699aa8775851172b37ca90b669cce675da9a8a0b279e5892039f96` | [Zenodo](https://zenodo.org/records/25435533/files/minimum-order-non-monotone-defect-ratio-reproduction-1.0.0.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h107.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h107.py` (-ISB, -ISBO): `N_MIN=3 N_MIN_TREE=4 TOTAL_N_MIN_K3=8 R2=27/11 R3=39/16 R4=42/17 DEG_CERT=6 CERT_POS=TRUE MIN_ORDER_CHECKS=483 STATUS=PA`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25435533](https://doi.org/10.5281/zenodo.25435533) |

## Cite

```bibtex
@misc{jung25435532,
  author = {Jung, Henry Chan},
  title = {textbfThe Minimum-Order Non-Monotone Defect Ratio: Sharp Thresholds nmin=3 and nmin(tree)=4, and a Degree-6 Positivity Certificate},
  year = {2026},
  version = {1.0.0},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25435533}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
