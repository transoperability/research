# Changelog

## Version 1.0.4 (December 25, 2026)

Revisions applied following post-release review of Version 1.0.3:

- **Explicit assumption status for `D(p,d)` and `eq:type` (Abstract, At a Glance, Section 1, Theorem 1, Corollary 2):** Stated clearly that both the type formula (eq:type) and the shift structure of `D(p,d)` (involving the two Apéry-set columns `s_sat` and `s_prev`) are assumed here without proof; reframed the `d=2` and `r=0` analytic derivations as conditional on those assumptions while noting that the finite grid is certified independently by Gate 9 (`tr(S) = K + (S - K)`), and added `eq:type` to the hypothesis of Corollary 2.
- **Title and density qualification (Title, Abstract, Corollary 2, `pdftitle`):** Added "Conjectural" to the title (`Conjectural Asymptotic Density`), inserted "on the certified range" before "exclusively on even d >= 4" in the Abstract, and renamed Corollary 2(3) to "Residue density under the assumed classification".
- **Verifier CLI hardening and Gate 9 comment (`verification/verify_self_w2_p01_oq63.py`):** Rejected unknown CLI flags with a usage line on `stderr` and exit code `2` (accepting only no flags or `--negative`), and added a concise truncation-sufficiency comment in `definition_trace_bitmask`.
- **Lineage citations and minimal-generating-set proof (Abstract, Section 1, References):** Added Herzog–Hibi–Stamate (`arXiv:2008.01428`) for the canonical trace residue and Herzog–Kumashiro–Stamate (`arXiv:2106.09404`, *J. Algebra* 619 (2023), 626–642) for far-flung Gorenstein rings, clarified the scope of the Moscariello–Strazzanti Proposition 1.1(2) citation, and added the one-line proof that `G = {x-d, x-1, x, x+1}` is a minimal generating set of a numerical semigroup (`2(x-d) > x+1`, `gcd(x-1, x) = 1`).
- **Packaging and metadata (`paper/main.tex`, `README.md`):** Removed non-mathematical tokens from `pdfkeywords` and `Keywords`, labeled the Zenodo version DOIs in `README.md` (1.0.2, 1.0.3, and pending 1.0.4), and updated the header to `December 25, 2026 | Version 1.0.4`.

## Version 1.0.3 (December 24, 2026)

Revisions applied following post-release review of Version 1.0.2:

- **Scope alignment (Abstract, At a Glance, Theorem 1, Corollary 2, Figure 1):** Explicitly separated the finitely certified range (`d in [2,12]`, `p in [4,22]` and three consecutive periods of every residue class) from the conjectural infinite range (all other `p` when `3 <= d <= 12, r >= 1`, and all `d >= 13, r >= 1`), and clarified that the analytic derivations for `d=2` and `r=0` are conditional on the shift-set structure `D(p,d)` stated in Section 1 without proof.
- **Section 1, sign-reversal count:** Corrected the trace-set disagreement count on `[2,12] x [4,22]` from `47` to `77` of `209` pairs (every non-symmetric `D(p,d)`), distinguishing the `47` pairs with changed bitmasks `B(p,d)` from the `30` non-symmetric pairs with identical bitmasks (e.g., `(p,d)=(6,4)`).
- **Terminology & Gate descriptions:** Clarified that "zero-trace" denotes generator-disjoint trace (`G intersect tr(S) = empty`), replaced "maximal distance from the Gorenstein condition" with "contains no minimal generator", and explicitly labeled Gates 5, 6, and 8 as internal formula-consistency checks (explaining why Gate 5 stays passing under `--negative`).
- **Metadata:** Updated header date/version to `December 24, 2026 | Version 1.0.3` and removed the stale duplicate DOI line (`25467758`) from `README.md`.

## Version 1.0.2 (December 2026)

Revisions applied following post-release review of Version 1.0.1:

- **Reference [4] (p. 4) and Section 1 attribution:** Corrected bibliographic metadata for Moscariello and Strazzanti from `Mediterr. J. Math. 20 (2023), Paper No. 184` to `Mediterr. J. Math. 18 (2021), Article 127, doi:10.1007/s00009-021-01761-1`, and cited Proposition 1.1(2) in Section 1 for the pseudo-Frobenius trace sign convention.
- **Open Questions, item 3 (p. 4):** Separated valuation from ideal containment by replacing the inequivalent parenthetical with: "What is the smallest integer in tr(S)? Separately, what is the largest integer k for which tr(S) is contained in the k-th power of the maximal ideal?"
- **Scope:** Confirmed that all finite checks (`d in [2,12], p in [4,22]`, 209 pairs; three full `(d+1)`-periods, 88 residue tracks) remain explicitly separated from the conjectural infinite range (`d >= 13`).

## Version 1.0.1 (December 2026)

Revisions applied following post-release review of Version 1.0.0:

- **Section 1, eq. (1) and verifier criterion:** Corrected the sign in the pseudo-Frobenius canonical trace criterion from `a + (f' - f) in S` to `a + (f - f') in S`, and derived the criterion directly from `tr(S) = K(S) + (S - K(S))`.
- **Theorem 1 and Table 1:** Updated the odd-`d` classification (`r = 1` gives `(1,1,1,0)`, `3 <= r <= d-2` gives `(1,0,0,0)`, so `x - d in tr(S)` for every odd `d >= 3` on the verified grid) and the even-`d` boundary `r = d` (gives `(0,1,1,0)`). Corrected Table 1 rows `(4,3)` to `r=1, t=3, c=3, (1,1,1,0)` and `(7,4)` to `r=4, t=3, c=2, (0,1,1,0)`, removing the false odd zero-trace label (smallest zero-trace witness remains `(5,4)`).
- **Abstract, At a Glance, Corollary 2, Figure 1:** Restricted the zero-trace characterization to even `d >= 4` with `2 <= r <= d-1` (density `(d-2)/(d+1) -> 1`; odd-`d` density is `0`). Updated Corollary 2(2) residue-class counts to `d=3: (0,0,0,3,1)` and `odd d>=5: (0, d-4, 2, 2, 1)`. Updated Figure 1 accordingly.
- **Proof scope and title:** Removed "Exact" overclaim from title and distinguished analytically proved cases (`d=2` and `r=0`) from computationally certified cases (`d in [2,12], p in [4,22]`, three full periods over `d in [2,12]`) and the conjectural range (`d >= 13`).
- **Verification:** Expanded `verification/verify_self_w2_p01_oq63.py` from 8 to 9 gates by extending Gate 2 to three full periods (`d in [2,12]`, 88 residue tracks) and adding Gate 9, an independent definition-level `tr(S) = K + (S - K)` check over all 209 pairs in `[2,12] x [4,22]`.
