# Changelog

## 1.0.4 (December 23, 2026)

Post-release review correction to version 1.0.3 (`doi:10.5281/zenodo.25531564`, concept DOI `doi:10.5281/zenodo.24705146`):

- **Proof of Proposition 3(b) (p. 7)**: Corrected the phrase `along a zero-marginal-gain plateau` to state accurately that every Pareto domination in Table 1 gives the tied agent two goods instead of three at an unchanged value (in most cases the two bundles are incomparable, i.e., a cross-bundle tie of unequal cardinality), and noted explicitly why all 17 splits remain EF1 under `v_i^(7)`. Proposition 3(b), the counts `17/18/34`, and the necessity of zero-marginal ties are unchanged.
- **Front matter and disclosures**: Standardized page-1 author block to `Henry Chan Jung / B2AGI · TRANSOPERABILITY / transoperability.com · .org / ORCID 0009-0007-6512-3326`, added pending DOI placeholder disclosure and previous/concept DOI links on page 1, aligned the `Use of AI tools.` statement, and updated `CITATION.cff` to version `1.0.4`.

## 1.0.3 — 2026-12-16
- Added Section 5 (Role of goods count and valuation ties) with Propositions 2 and 3 and Table 4 separating zero-marginal-gain ties from cross-bundle ties at both the allocation level ($m=1$ with zero marginal gains, $m=2$ strictly increasing via cross-bundle ties, injective collapse for all $m$) and the existence level ($m \le 5$ unaffected, $m \in \{6,7\}$ driven by zero-marginal-gain ties and restored under exact cardinality perturbation $M v_i(S)+|S|$, and $m \ge 8$ persisting under an exact injective binary-weight perturbation $2^8 v_i(S)+\sum_{g\in S}2^g$).
- Added standalone integer-only (`-O`-immune) verifier `verification/verify_ties_and_goods.py` (17/17 checks).
- Updated PDF and bundle metadata (`pdftitle`, `pdfauthor`, `pdfkeywords`, visible keywords, institutional URLs, `CITATION.cff`). Renamed the eight-good witness key to `m8_35_weak_pareto_example` (preserving all valuation entries identically) and updated `verification/verify_submod_ef1_po.py` so it runs directly from the unpacked archive root. All 26 `.cnf`/`.drat` certificates and Farkas dual records are unchanged from 1.0.2.
- Streamlined `verification/` to ship exclusively portable, standard-library, read-only Python verifiers (`verify_submod_ef1_po.py`, `verify_ties_and_goods.py`); the historical Kissat/OR-Tools/PySAT generator `build_submod_certs.py` remains archived in v1.0.2 (`doi:10.5281/zenodo.24978149`).

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
