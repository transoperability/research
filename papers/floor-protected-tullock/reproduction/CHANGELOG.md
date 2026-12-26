# Changelog

## 1.0.5 (2026-12-25)

Revision addressing post-release review items on v1.0.4 (`doi:10.5281/zenodo.25617142`; Concept DOI `10.5281/zenodo.25584582`):

- **Author block and PDF metadata:** Verified and aligned `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1 of `paper/main.tex` and restricted `pdfkeywords` to topical procurement and contest terms.
- **PoA threshold scoping:** Added the universal threshold hypothesis `B_max >= n(1 + (n-1)/k) B_0` of Theorem `thm:fpt` to Introduction contribution 4 and Table `tab:comparison` footnote `dagger`; updated the `M_FPT` budget-cap column cells to display `B_max >= ...`.
- **Abstract and proof wording:** Added "at the threshold" before the `c = 0` payment statement in the Abstract and expanded the symmetric `Z` derivation in the Part 2 necessity proof of Theorem `thm:fpt`.
- **Lean header scope:** Rewrote two header summary bullets in `lean/roughgarden_2603_27779_sybil_expost_safe_proof.lean` to reflect cleared-denominator integer algebra scope strictly.
- **Release metadata consistency:** Removed unassigned-DOI placeholder text across `paper/main.tex`, `README.md`, and `CHANGELOG.md`; bumped `CITATION.cff` (omitting unassigned `doi` field), `README.md`, `paper/main.tex`, and archive directory to `1.0.5` (`December 25, 2026`). All three verification scripts are unchanged from v1.0.4.

## 1.0.4 (2026-12-25)

Revision addressing post-release review items on v1.0.3 (`doi:10.5281/zenodo.25606219`; Concept DOI `10.5281/zenodo.25584582`):

- **Abstract threshold wording:** Scoped the budget threshold `B_max >= n(1 + (n-1)/k) B_0` from "if and only if" to a sharp universal bound across all `c in [0, B_0]^n` (necessary at `c = 0`, while noting that for fixed `c != 0` an equilibrium can exist below the threshold).
- **Theorem `thm:eff` hypothesis:** Explicitly added the universal threshold assumption `B_max >= n(1 + (n-1)/k) B_0` of Theorem `thm:fpt` to the PoA bound and the `c_min = 0` additive social-cost bound.
- **Author block & PDF metadata:** Added `https://www.transoperability.org/` to the page-1 author block in `paper/main.tex` and replaced non-topical `pdfkeywords` with topical procurement/contest keywords.
- **Independent checker CLI validation:** Updated `verification/check_independent_sybil_procurement.py` to accept only no arguments or `--mutation 1|2|3`, printing a usage line to `stderr` and exiting with code `2` on unknown flags or invalid mutation IDs.
- **Proof & table polish:** Clarified `x_tilde_i = 0, c_i = B_0` boundary profiles in the proof of Theorem `thm:tb`; removed the duplicate floor-region exclusion sentence in Theorem `thm:fpt` and noted inactive agents and `beta_i > 0` (at least two positive bidders) in uniqueness; aligned the Lean file header comment with the paper's stated algebra-and-witnesses scope; updated Table `tab:comparison` `M_FPT(1)` equilibrium payment to `[n B_0, (n^2 + n - 1)/n B_0]` and `M_TB` PoA column to `---`.
- **Metadata:** Bumped `paper/main.tex`, `README.md`, `CITATION.cff` (unassigned DOI field omitted), and package folder name to `1.0.4` (`December 25, 2026`). Main Python and C99 verifiers are unchanged from v1.0.3.

## 1.0.3 (2026-12-24)

Revision addressing post-release review items on v1.0.2 (Concept DOI `10.5281/zenodo.25584582`, previous public release v1.0.1 `doi:10.5281/zenodo.25584753`):

- Tightened the hypothesis of Theorem `thm:eff` from `v_1 > 0` to `v_2 > 0` (at least two positive valuations are required for a k-Tullock equilibrium with `Z > 0`).
- Corrected the floor-region exclusion argument at the end of the proof of Theorem `thm:fpt` (2) so that it handles profiles where active bidders have `c_i = B_0` by picking an agent `j` with `c_j < B_0` and `x_j < 1` (`beta_j > 0`) who strictly gains by raising `b_j` at the floor price `B_0`.
- Reconciled the Abstract, Introduction contribution 2, Theorem `thm:tb` (statement and proof), and Table `tab:comparison` (`M_TB` row): equality in Theorem `thm:lb` and uniqueness of the PNE at `S = S_0` hold together when `sum_i (B_0 - c_i)/(B_max - c_i) = 1`, whereas a continuum of equilibria occurs when the sum is strictly less than `1` (with Theorem `thm:lb` strict whenever some `c_i < B_0`).
- Synchronized version `1.0.3`, `CITATION.cff`, `README.md`, and package folder name.

Verification scripts and Lean file are unchanged from v1.0.2.

## 1.0.2 (2026-12-24)

Revision addressing post-release review items on v1.0.1 (`doi:10.5281/zenodo.25584753`):

- Closed the upper endpoint of the equilibrium payment interval in Theorem `thm:fpt` (3) from `[n B_0, n B_0 + (n-1)/(n+k-1) B_0)` to `[n B_0, n B_0 + (n-1)/(n+k-1) B_0]`, noting that the upper endpoint is attained at `c = (B_0, ..., B_0)` and the lower endpoint at `c = 0`.
- Clarified the best-response statement in Theorem `thm:fpt` (1) (unique maximizer against the equilibrium opponent bid sum `beta_tilde_i`, not an arbitrary `beta`) and added the explicit proof covering ex-post safety witness bid, Part 1 iff, necessity of the budget threshold at `c = 0`, and uniqueness (Tullock-region matching and floor-region exclusion).
- Narrowed the continuum description in Theorem `thm:tb` to the relative interior where `x_tilde_i > 0` for `c_i < B_0`, and added the zero-bid necessity line to its proof.
- Clarified the `c_min > 0` convention for `rho = B_max / c_min` (with additive social-cost bound at `c_min = 0`) and added the `z -> (sqrt(k)+1)^{-1}` asymptotic tightness argument in Theorem `thm:eff`.
- Clarified that `GNR2026` definition, lemma, and page numbers follow `arXiv:2603.27779v1` and updated the `M_TB` budget-cap column in Table `tab:comparison` to `B_max (>= n B_0)`.
- Synchronized version `1.0.2`, Concept DOI `10.5281/zenodo.25584582`, previous release `10.5281/zenodo.25584753`, `CITATION.cff`, `README.md`, and package folder name.

Verification scripts and Lean file are unchanged from v1.0.1.

## 1.0.1 (2026-12-24)

Metadata update (`doi:10.5281/zenodo.25584753`), acknowledgments, and `LWC2026` title update.

## 1.0.0 (2026-12-24)

Initial release (`doi:10.5281/zenodo.25584583`).
