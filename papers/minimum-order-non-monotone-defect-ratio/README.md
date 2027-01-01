# The Minimum-Order Non-Monotone Defect Ratio: Sharp Thresholds n_min=3 and n_min^tree=4, and a Degree-6 Positivity Certificate

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 3 pages

[Version DOI: 10.5281/zenodo.25861006](https://doi.org/10.5281/zenodo.25861006) · [All versions: 10.5281/zenodo.25435532](https://doi.org/10.5281/zenodo.25435532) · [Zenodo record](https://zenodo.org/records/25861006)

**Keywords:** neighborhood-supported weightings, C4-free graphs, unbalanced graph blow-up, defect ratio, total positivity, unimodality, B2AGI, Transoperability, Theory of Transoperability, ToT, $C_4$-free graphs

## Abstract

For an unbalanced blow-up G(k) of a finite simple loopless C₄-free graph G with δ(G) ≥ 1 and positive integer weights k ∈ ℤ_(≥ 1)^(V(G)), the upper-bound defect splits exactly into twin-duplication and shared-block components, D(G(k), â) = D_(twin)(â) + D_(block)(â), whose ratio R(â) = D_(twin)(â)/D_(block)(â) was previously known to be non-monotone (and to cross 1) on a 12-vertex tree. We determine the exact minimum base-graph order for non-monotonicity: n_(min) = 3 among all connected C₄-free graphs (uniquely achieved by the triangle K₃) and n_(min)^(tree) = 4 among all trees (uniquely achieved by the path P₄). First, we prove that every star K_(1, s) (s ≥ 2) with center weight k₀ ≥ 2 (so that D_(block) > 0 and the ratio is defined) produces a strictly monotone (or constant) ratio on ℤ_(≥ 2) via strict total positivity of order 2 (STP₂), proved self-containedly, ruling out all connected graphs on n ≤ 2 vertices and all trees on n ≤ 3 vertices. Second, we exhibit the 8-vertex blow-up K₃(1, 2, 5) and the 9-vertex blow-up P₄(1, 2, 5, 1), both sharing the identical ratio R(â) = (4W(3, â) + W(6, â))/(W(2, â) + W(5, â)), with R(2) = 27/11 > R(3) = 39/16 < R(4) = 42/17 (unlike the 12-vertex witness, this minimum ratio stays strictly above 1). Third, canceling the universal factor (â − 1) yields a reduced degree-4/3 rational function whose forward finite difference factors as â(â − 1)Δ_(red)(â); shifting to u = â − 3 produces a degree-6 certificate with strictly positive integer coefficients, proving global strict unimodality on all of ℤ_(≥ 2) with unique minimum 39/16 at â = 3. Exact Cauchy-root-bound certification further proves globally for all â ≥ 2 that among all K₃ blow-ups of total order N ≤ 9, only (1, 2, 5) (N = 8) and (1, 2, 6) (N = 9) are non-monotone.

Open question. Smallest order for a non-monotone crossing of 1. The minimum of K₃(1, 2, 5) is 39/16 > 1, but crossing already occurs on four vertices: the paw (triangle v₁v₂v₃ with a pendant vertex v₄ at v₃) with weights (1, 2, 9, 1) has D_ twin=W(10, a)+8W(4, a) and D_ block=W(2, a)+2W(9, a), with R(3) = 169/157 > 1 > R(4) = 953/975 and R(6) = 5635/5993 < R(7) = 6179/6429. Is there such a blow-up of the triangle K₃?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| [Jung_2026_minimum-order-non-monotone-defect-ratio.pdf](Jung_2026_minimum-order-non-monotone-defect-ratio.pdf) | 116,404 | `81bda4d70ea19763ac51dd31652ee2348ee6fd425b2d98250d65d3da7b281044` | [Zenodo](https://zenodo.org/records/25861006/files/Jung_2026_minimum-order-non-monotone-defect-ratio.pdf?download=1) |
| minimum-order-non-monotone-defect-ratio-reproduction-1.0.2.zip | 129,798 | `2f7eeb09cc50a70bc57fe2e1377a17e68a89fb1dcf8f99321a53541ef88cb6d9` | [Zenodo](https://zenodo.org/records/25861006/files/minimum-order-non-monotone-defect-ratio-reproduction-1.0.2.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h107.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h107.py` (-ISB, -ISBO): `N_MIN=3 N_MIN_TREE=4 TOTAL_N_MIN_K3=8 K3_GLOBAL_N_LE9=1,2,5|1,2,6 R2=27/11 R3=39/16 R4=42/17 DEG_CERT=6 CERT_POS=TRUE MI`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25861006](https://doi.org/10.5281/zenodo.25861006) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25435533](https://doi.org/10.5281/zenodo.25435533) |

## Cite

```bibtex
@misc{jung25435532,
  author = {Jung, Henry Chan},
  title = {The Minimum-Order Non-Monotone Defect Ratio: Sharp Thresholds n_min=3 and n_min^tree=4, and a Degree-6 Positivity Certificate},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25861006}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
