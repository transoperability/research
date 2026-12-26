# Changelog

## Version 1.0.5 (December 2026)

Post-release revision to version 1.0.4 (`doi:10.5281/zenodo.25615505`, concept DOI `doi:10.5281/zenodo.24705146`):

- **Extension lemma (Lemma 4)**: Added explicit proofs for both the injective existence-level extension to all $m > 8$ ($\tilde v_i(S) = 2^m v_i(S \cap G_0) + \sum_{g \in S} 2^g$) and the allocation-level extensions ($m \ge 1$ unrestricted monotone, $m \ge 2$ strictly increasing via positive additive dummy goods placed with the tied agent).
- **Abstract and conditional scope**: Updated the final sentence of the abstract to state the exact conditional status of the 13 two-class Farkas/Boolean refutations and the open computational refutations for unrestricted 5-good PO and 6/7-good wPO.
- **Verifier hardening (`verification/verify_submod_ef1_po.py`, `verification/verify_ties_and_goods.py`)**: Replaced `os` imports with `pathlib.Path`, added strict CLI parsing rejecting unknown flags (`--bogus` exits `2`) and supporting `--negative` and `--mutate` controls (exiting `1`), asserted the exact 4-witness and 13-system identity sets, `total_exact_duals == 2064`, `surv_under_wPO == 17`, and DIMACS `0` clause terminators, and added explicit $m = 3$ and $m = 9$ (`140/0/0`) extension checks (`19/19` total).
- **Prior attribution and bibliography**: Updated prior comparison against the October 2026 full text of Chandramouleeswaran and Nimbhorkar (`20` EF1 / `8` wPO vs. our `23` / `17`) and credited Teh's Theorem 3.1 for the strictly increasing 8-good counterexample and cardinality perturbation idea; added Caragiannis et al. (2019) and Barman, Krishnamurthy, and Vaish (2018) to References; clarified the `(3,5)` table's received values `(18,22)`, `(20,22)`, `(22,20)`.
- **Proof and appendix completeness**: Expanded Proposition 3(b) EF1 preservation and PO reduction inequalities, expanded the three implicit proof steps in Section 6, added the 17-row non-EF1 deletion-minima table (Table 6) in Appendix A, and removed the unverified CP-SAT cap paragraph.
- **Front matter and archive alignment**: Removed the broken page-1 placeholder DOI line, standardized `SHA256SUMS.txt` everywhere, and aligned `README.md`, `CITATION.cff`, and `RUN_RECORD.md` to Version 1.0.5.

## Version 1.0.4 (December 23, 2026)

- Corrected the proof of Proposition 3(b) on unequal-cardinality cross-bundle ties and updated front matter metadata.

## Version 1.0.3 (December 16, 2026)

- Added Section 5 (Role of goods count and valuation ties), Propositions 2 and 3, Table 4, and standalone integer-only verifier `verification/verify_ties_and_goods.py`.

## Version 1.0.2 (December 8, 2026)

- Rewrote the introduction, acknowledgements, and references.

## Version 1.0.0 (December 1, 2026)

- First public release.
