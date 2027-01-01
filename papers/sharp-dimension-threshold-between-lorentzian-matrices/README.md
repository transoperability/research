# The Sharp Dimension Threshold Between Lorentzian Matrices and Diagonally Scaled Cut Cones

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-27 · Preprint · 8 pages

[Version DOI: 10.5281/zenodo.25676520](https://doi.org/10.5281/zenodo.25676520) · [All versions: 10.5281/zenodo.25404595](https://doi.org/10.5281/zenodo.25404595) · [Zenodo record](https://zenodo.org/records/25676520)

**Keywords:** Lorentzian matrices, cut cone, metric cone, diagonal congruence, dimension threshold, circulant matrices, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Every cut semimetric C ∈ CUT_(n) lies in the metric cone MET_(n) and is of negative type, so positive diagonal congruence yields the nested chain of cones CUT_n DCUT_n ⊆ DCUT_n ⊆ DMET_n ∩ Lor_n^+ ⊆ Lor_n^+inside the space 𝒮_(n)⁰ of zero-diagonal symmetric n × n matrices. Here we determine the exact dimension threshold at which this chain first separates. For n ∈ 3, 4, the chain collapses completely: every M ∈ Lor_(n)⁺ with no zero row belongs to DCUT_(n) via an explicit fourth-root opposite-edge balancing and three-cut decomposition (so DCUT_(n) = DMET_(n) = Lor_(n)⁺ on all strictly positive matrices), and{DCUT_n} = {DMET_n} = Lor_n^+globally. At n = 5, separation already occurs at the metric level: for the D₅-invariant circulant family M₅(α) with adjacent entries 1 and diagonal entries α > 0, we prove M₅(α) ∈ Lor₅⁺ ⇔ α ∈ [ϕ⁻², ϕ²] whereasM_5(α) ∈ CUT_5 M_5(α) ∈ {DMET_5} α ∈ [{1}{2},2]. A five-line cyclic triangle-inequality sum over the simplex rules out all boundary limits d_(i)^((m)) → 0, showing thatM_5(α) ∈ Lor_5^+ ∖ {DMET_5}for allα ∈ [φ^{-2},{1}{2}) ∪ (2,φ^2]. Lifting the rational witnessM_5({5}{2})via vertex duplication yields an explicit strictly nonsingular rational matrix inint(Lor_n^+) ∖ {DMET_n}for every n ≥ 5, and half the squared-distance matrix of the regular n-gon on the unit circle gives a D_(n)-invariant spherical witness for all n ≥ 5. Representative rational instances of the n = 4 balancing and forbidden-graph checks, the n = 5 cut decompositions and circulant witnesses, and the lifted matricesM_{5 → n}({5}{2}, {1}{10}) (5 ≤ n ≤ 20) are independently verified in pure rational arithmetic.

Open question. Exact threshold for DCUT_n DMET_n ∩ Lor_n^+. Theorem (in the paper) separates DMET_n from Lor_(n)⁺ starting at n = 5, while M_(2, 2, 3)^(rank1) [cited in the paper] separates DCUT_n from MET_(n) ∩ Lor_(n)⁺ at n = 7. Does there exist a 5 × 5 or 6 × 6 Lorentzian metric M ∈ (MET_n ∩ Lor_n^+) ∖ DCUT_n, or does DCUT_n = DMET_n ∩ Lor_n^+ hold for n ∈ {5, 6}?

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| sharp-dimension-threshold-between-lorentzian-matrices-reproduction-1.0.3.zip |  | `56a9d3e99507b2c8d604d836b5422b3fd4e5422e4fb0665b3c6640870cb50bc4` | [Zenodo](https://zenodo.org/records/25676520/files/sharp-dimension-threshold-between-lorentzian-matrices-reproduction-1.0.3.zip?download=1) |
| Jung_2026_sharp-dimension-threshold-between-lorentzian-matrices.pdf |  | `c4421aeab1f3e3e02a2d687f224193dda09a394f2e50dd077696c097c45b55a7` | [Zenodo](https://zenodo.org/records/25676520/files/Jung_2026_sharp-dimension-threshold-between-lorentzian-matrices.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CITATION.cff`, `LICENSE`, `README.md`, `RUN_RECORD.txt`, `SHA256SUMS`, `dimfive-lorentzian-dcut.tex`, `verify_dimfive_dcut.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_dimfive_dcut.py` (-ISB, -ISBO): `VERIFICATION_SHA256=2d44c1f4c6b382e0f542c7d190e75e5c1afb4d0c4c890c736f490034e5e51794`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-27 | [10.5281/zenodo.25676520](https://doi.org/10.5281/zenodo.25676520) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25545086](https://doi.org/10.5281/zenodo.25545086) |
| 1.0.1 | 2026-12-22 | [10.5281/zenodo.25509127](https://doi.org/10.5281/zenodo.25509127) |
| 1.0.0 | 2026-12-19 | [10.5281/zenodo.25404596](https://doi.org/10.5281/zenodo.25404596) |

## Cite

```bibtex
@misc{jung25404595,
  author = {Jung, Henry Chan},
  title = {The Sharp Dimension Threshold Between Lorentzian Matrices and Diagonally Scaled Cut Cones},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25676520}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
