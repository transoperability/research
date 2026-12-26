# Changelog

All notable changes to *Polynomial-Time 1/84-Maximin Share Allocations for Subadditive Valuations* (Concept DOI `10.5281/zenodo.25579389`) are documented here.

## Version 1.0.2 (2026-12-24)

Post-release revision superseding Version 1.0.1 (`doi:10.5281/zenodo.25579943`) and Version 1.0.0 (`doi:10.5281/zenodo.25579390`):

1. **Oracle model corrected to value-and-demand oracles:** Updated the Abstract, Introduction, Theorem 1, Table 1, Section 2, and Section 8 to state the *value-and-demand oracle* model explicitly (matching Neogi, Pashkovich, and Swamy, `arXiv:2612.35816v1`), removing the inaccurate claims of "no additional oracle assumptions" and "completely self-contained proofs" and adding pure demand-oracle elimination of value queries as an open question.
2. **Prior-work attribution corrected:** Added Bo Li and Ankang Sun (`arXiv:2611.05073v1`, $\Omega(1/\log^* n)$) and Uriel Feige and Assaf Fine (`arXiv:2612.31277v1`, first constant-factor guarantee: $1/8$-MMS and $1/9$-APS existence) to the Abstract, Introduction, Table 1 (separated existential benchmark row), Section 6 (Scope Boundaries), Section 8 (Open Questions), and Bibliography, distinguishing Feige–Fine's first constant-factor existence bound from Neogi–Pashkovich–Swamy's $1/9$-MMS existence and first polynomial-time constant $1/271$.
3. **Imported Phase 1/2 accounting formalized with exact citations:** Isolated the Phase 1 mirroring-bid guarantee (Lemma 6, Section 4.1 of `arXiv:2612.35816v1`, weight bound $\sum_{i \in U} 1/\kappa_i \le n^2(1 + \frac{1}{2n})$) and Phase 2 local-search accounting (Lemma 9, Section 4.2 of `arXiv:2612.35816v1`, plus polynomial-time checkability of $\Gamma$) into explicit Lemmas 3 and 4, cited in Corollary 6 (`1/127`) and Theorem 1 (`1/84`, `1/85`, `1/80`).
4. **Numerical-display and factual-description fixes from post-release review:** Corrected printed decimals in Lemma 11 to $B(4) \approx 0.804352$, $B(5) \approx 0.612862$, and (Part 2) $B(3) \approx 0.807005$ (independently verified against exact rational arithmetic); corrected the Section 6 description of the mirroring-bid comparison to disjoint removals $Y_p = \widetilde T \setminus X_p$; removed the inapplicable $2$-multiallocation conversion remark from the Section 8 decisive-step discussion.
5. **Proof polish and manifest consistency:** Added the concrete capped-additive valuation $v(T) = \min(3, |T|/4)$ in Example 1; added the explicit 2-line finite-$n$ derivation $R = 80 + \max(a_1, 10a_2)$ and $V_i(1/n, M) = 0$ / $n' \in \{1, 2\}$ edge-case handling in Theorem 1; added a normalization footnote on Proposition 2; unified Version `1.0.2`, Concept DOI `10.5281/zenodo.25579389`, topic `pdfkeywords`, and manifest filename `SHA256SUMS.txt` across all files.

All mathematical constants (`1/84`, `1/85`, `1/80`, `1/127`) and the exact integer verification script (`verify_subadditive_mms_84.py`) are unchanged.

## Version 1.0.1 (2026-12-24)

- Previous public Zenodo deposit (`doi:10.5281/zenodo.25579943`).

## Version 1.0.0 (2026-12-23)

- Initial public Zenodo deposit (`doi:10.5281/zenodo.25579390`).
