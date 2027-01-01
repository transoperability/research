# Simplex sections in dimensions five and six: supremum 9/8

**Henry Chan Jung** · B2AGI · TRANSOPERABILITY · [ORCID 0009-0007-6512-3326](https://orcid.org/0009-0007-6512-3326)  
Version 1.0.2 · 2027-01-01 · Preprint · 6 pages

[Version DOI: 10.5281/zenodo.25851073](https://doi.org/10.5281/zenodo.25851073) · [All versions: 10.5281/zenodo.25828142](https://doi.org/10.5281/zenodo.25828142) · [Zenodo record](https://zenodo.org/records/25851073)

**Keywords:** simplex sections, B-spline density, extremal geometry, asymptotic supremum, divided differences, B2AGI, Transoperability, Theory of Transoperability, ToT

## Abstract

Jean-Luc Marichal (Slices and sections of simplices: formulas, history, and the state of the art, arXiv:2612.27755v1 [math.MG, math.PR], December 17, 2026) poses two questions in Section 5 about hyperplane sections of an n-simplex S ⊂ ℝ^(n) normalized by its maximal facet (n − 1)-volume F_(max). We separate directly proved algebraic results from statements whose full analytic or symbolic proofs are only referenced via companion archive certificates: (1) for Question (a), we prove the n = 4 divided-difference sign formula, state the exact boundary-interval formula under the necessary hypothesis z^(*) ∈ (c₁, c₂) and A₀ ≠ A₁ (with counterexample (0, 2, 9, 10, 20, 21) when omitted), prove the 5-digit pure-integer bracket z^(*) = (5 ⋅ 66^(1/3) − 11)/(66^(1/3) − 1) ∈ (3.02712, 3.02713) for Marichal’s example (0, 1, 2, 3, 5, 11), and verify exact-knot witnesses; (2) for the quantitative companion μ_(n)^(*) to Question (b), we prove the n = 3 rational identity of Brands–Laman and Eggleston (1963) directly, document the exact dimension-6 Beta(3, 4) limit values 15/16 < 1 < 648/625 < 9/8, and state the even-to-odd collapse μ_(2m)^(*) = μ_(2m − 1)^(*) and asymptotic supremum μ₅^(*) = μ₆^(*) = 9/8 together with the explicit scope of the finite-grid Python/C99 verifier and companion Lean 4 file.

Open question. Full in-manuscript analytic proofs of Theorem (in the paper) and non-attainment of 9/8; exact equality μ₇^(*) = μ₈^(*) = 5/4 and μ₉^(*) = μ₁₀^(*) = 175/128 (and all m ≥ 4); classifying limiting degenerate simplices for μ_(2m)^(*) = μ_(2m − 1)^(*); extending the Δ_(k) criterion to duplicate knots. Start here. Run python3 -I -B verify_marichal_simplex_sections.py and compile verify_marichal_simplex_sections.lean in a Lean 4 environment to audit the general polynomial identities.

## Files of this version

| File | Bytes | SHA-256 | Download |
|---|---:|---|---|
| simplex-sections-satisfy-even-odd-collapse-reproduction-1.0.2.zip | 164,910 | `9c846eb98e14a9f4c0414ead49655c8f29a105c41a16cf4143a79e8de93b6511` | [Zenodo](https://zenodo.org/records/25851073/files/simplex-sections-satisfy-even-odd-collapse-reproduction-1.0.2.zip?download=1) |
| [Jung_2026_simplex-sections-satisfy-even-odd-collapse.pdf](Jung_2026_simplex-sections-satisfy-even-odd-collapse.pdf) | 139,069 | `572d2892ac176a69a6d7d28d3e452afdf30ee35226ee930a97e1d15aeed89e18` | [Zenodo](https://zenodo.org/records/25851073/files/Jung_2026_simplex-sections-satisfy-even-odd-collapse.pdf?download=1) |

## Reproduction

Text files of the reproduction archive, for reading and search: [reproduction/](reproduction/) (`CHANGELOG.md`, `CITATION.cff`, `README.md`, `SHA256SUMS`, `paper.tex`, `verify_marichal_simplex_sections.c`, `verify_marichal_simplex_sections.lean`, `verify_marichal_simplex_sections.py`). To rerun: download the archive from Zenodo, check its SHA-256 above, unzip it and follow its README.

## Machine check before release

- `verify_marichal_simplex_sections.c` (-O0, -O3): `REALIZABILITY_PAIRS_CHECKED=10`
- `verify_marichal_simplex_sections.lean`: `'MarichalSimplexSections.qa_exact_knot_witnesses' does not depend on any axioms`
- `verify_marichal_simplex_sections.py` (-ISB, -ISBO): `BOUNDARY_COUNTEREXAMPLE_DELTA2_NEG=TRUE`

Full output: [machine-check.json](machine-check.json).

## Versions

| Version | Date | DOI |
|---|---|---|
| 1.0.2 | 2027-01-01 | [10.5281/zenodo.25851073](https://doi.org/10.5281/zenodo.25851073) |
| 1.0.1 | 2027-01-01 | [10.5281/zenodo.25842683](https://doi.org/10.5281/zenodo.25842683) |
| 1.0.0 | 2026-12-31 | [10.5281/zenodo.25828143](https://doi.org/10.5281/zenodo.25828143) |

## Cite

```bibtex
@misc{jung25828142,
  author = {Jung, Henry Chan},
  title = {Simplex sections in dimensions five and six: supremum 9/8},
  year = {2027},
  version = {1.0.2},
  publisher = {Zenodo},
  doi = {10.5281/zenodo.25851073}
}
```

Journal peer-review status has not been established. Files and metadata are mirrored from the Zenodo record, which is authoritative.

<!-- foundations -->
## Foundations

Part of the research of **B2AGI · Transoperability**.

- Prime paper — [Theory of Transoperability](https://doi.org/10.5281/zenodo.25131965) · [web](https://www.transoperability.org/prime/)
- Home paper — [The Home of All Intelligences](https://doi.org/10.5281/zenodo.25871046) · [web](https://www.b2agi.org/home/) · [text](../../foundations/README.md) · [home.json](../../foundations/home.json)
