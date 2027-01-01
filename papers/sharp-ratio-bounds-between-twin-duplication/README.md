# Sharp Ratio Bounds Between Twin-Duplication and Shared-Block Defects for Unbalanced Blow-Ups of C4-Free Graphs

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.3 · 2026-12-23 · Preprint · 5 pages

[Version DOI: 10.5281/zenodo.25569735](https://doi.org/10.5281/zenodo.25569735) · [All versions: 10.5281/zenodo.25432824](https://doi.org/10.5281/zenodo.25432824) · [Zenodo record](https://zenodo.org/records/25569735)

**Keywords:** neighborhood-supported weightings, C4-free graphs, unbalanced graph blow-up, defect ratio, monotonicity, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

For an unbalanced blow-up G(k) (k ∈ ℤ_(≥ 1)^(V)) of a finite simple loopless C₄-free graph G = (V, E) with δ(G) ≥ 1 and integer budget â ≥ 2, the upper-bound defect decomposes canonically into two nonnegative components: D(G(k), â) = D_(twin) + D_(block), where D_(twin) = ∑_(v ∈ V)(k_(v) − 1)W(d_(v)(k), â), D_(block) = ∑_(u ∈ V)(d_(u) − 1)W(k_(u), â), and W(d,a)=a+d-1d-1-d. Although D_(block) > 0 always forces D_(twin) > 0, the ratio D_(twin)/D_(block) has no positive lower bound. Defining g_(â)(d):= W(d, â)/(d − 1) for d ≥ 2, we prove by a binomial factorization that g_(â)(d) is strictly increasing in d with g_(â)(d) ∼ d^(â − 1)/â!. On star blow-ups K_(1, s)(k, 1, …, 1) (s, k ≥ 2), the ratio equals g_(â)(s)/g_(â)(k) (simplifying to s/k at â = 2), dropping below 1 precisely when k > s and decaying as Θ(k^(1 − â)) → 0. Conversely, whenever k_(u) ≤ d_(u) for every non-leaf vertex u ∈ V, we have D_(twin) ≥ D_(block), with equality iff every inflated vertex with d_(u)(k) ≥ 2 satisfies k_(u) = d_(u) = d_(u)(k). Version 1.0.1 corrected an overstated converse in the final sentence of Section 1 (citing the triangle counterexample K₃(3, 2, 1) at â = 2, where (D_(twin), D_(block)) = (12, 4)) and added resolving all three open questions from v1.0.0: (i) for fixed λ = max_(d_(u) ≥ 2)(k_(u)/d_(u)) > 1, the exact infimum is λ^(1 − â) (attained by single-hub stars at â = 2, unattained for â ≥ 3); (ii) for fixed blow-up order N ≥ 4, the exact minimum is g_(â)(2)/g_(â)(N − 2), uniquely attained by P₃ and K₃ with one degree-2 vertex of multiplicity N − 2 and weight 1 elsewhere; and (iii) for k > s ≥ 2, â ↦ g_(â)(s)/g_(â)(k) is strictly decreasing in integer â ≥ 2. Version 1.0.2 corrected the inline K₃(1, 2, 2) ratio in Section 1 from 4 to (â + 4)/2 (3 at â = 2 and 4 at â = 4). Version 1.0.3 adds the missing defect-split definitions and companion references, completes the local-to-global and equality steps, aligns the verification scope wording and caption with the bundled scripts, and poses four new open questions. All results are verified by dual-mode, pure-rational computation (185 checks plus 215,700 exhaustive graph/budget cases, 1,200 strict budget steps, and the triangle negative control).

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| Jung_2026_sharp-ratio-bounds-between-twin-duplication.pdf |  | `5c721d44b3a8fb34e0115c108b78129a63bcca176a137d39e0ea16df1804c486` | [Zenodo](https://zenodo.org/records/25569735/files/Jung_2026_sharp-ratio-bounds-between-twin-duplication.pdf?download=1) |
| sharp-ratio-bounds-between-twin-duplication-reproduction-1.0.3.zip |  | `0c07aec06a801eac9abe50f4ed9e19c5c1bf695ed7b49ddc6dddd3634f003160` | [Zenodo](https://zenodo.org/records/25569735/files/sharp-ratio-bounds-between-twin-duplication-reproduction-1.0.3.zip?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `main.tex`, `verify_h103.py`, `verify_h103_ratio_answers.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_h103.py` (-ISB, -ISBO): `STATUS=PASS_ALL`
- `verify_h103_ratio_answers.py` (-ISB, -ISBO): `graph_cases=215700 strict_budget_steps=1200`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.3 | 2026-12-23 | [10.5281/zenodo.25569735](https://doi.org/10.5281/zenodo.25569735) |
| 1.0.2 | 2026-12-23 | [10.5281/zenodo.25552334](https://doi.org/10.5281/zenodo.25552334) |
| 1.0.1 | 2026-12-20 | [10.5281/zenodo.25440453](https://doi.org/10.5281/zenodo.25440453) |
| 1.0.0 | 2026-12-20 | [10.5281/zenodo.25432825](https://doi.org/10.5281/zenodo.25432825) |

## Cite

```bibtex
@misc{jung25432824,
  author = {Jung, Henry Chan},
  title = {Sharp Ratio Bounds Between Twin-Duplication and Shared-Block Defects for Unbalanced Blow-Ups of C4-Free Graphs},
  year = {2026},
  version = {1.0.3},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25569735}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
