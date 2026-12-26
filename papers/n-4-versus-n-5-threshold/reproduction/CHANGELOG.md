# Changelog

## Version 1.0.2 — December 26, 2026

Delta revision of v1.0.1 (`10.5281/zenodo.25629272`, Concept DOI `10.5281/zenodo.25615843`):
- **Must-Fix 1 ($\Phi$ notation contradiction):** Separated the pointwise function $\varphi(z) = 1/2 - 1/(z+1)$ ($z \ge 2$), $0$ ($z \le 1$) from its Poisson expectation $\Phi(q) = \mathbb{E}[\varphi(Z_q)]$ ($Z_q \sim \mathrm{Poisson}(q)$) so that $\Phi(1) = 3/(2e) - 1/2 \approx 0.0518191618$.
- **Must-Fix 2 (Table `tab:summary` attribution):** Updated the $m=2$ prefix row from `$m=2$ prefix~\cite{DLN2026}` to `$m=2$ prefix family (ours)` with bound `$201/403$ (vs.\ DLN $0.499$)`.
- **Must-Fix 3 (Header, metadata, and archive consistency):** Added `www.transoperability.org` to the page-1 author header, added `pdfauthor={Henry Chan Jung}`, stripped brand/org terms from `pdfkeywords`, replaced the own-version DOI line on page 1 with Concept DOI and previous v1.0.1 DOI, deduplicated DOI lines in `README.md`, added `CITATION.cff` (`1.0.2`), and distinguished the deposited v1.0.1 PDF (`728d8d2f...`) from candidate builds in `RUN_RECORD.md`.
- **Must-Fix 4 (Strict CLI parsing):** Updated `scripts/check_independent_ocrs.py` so unrecognized flags (e.g., `--bogus`) and out-of-range `--mutate` arguments print usage text to stderr and exit with code `2`.
- **Must-Fix 5 (Part E explicit expression):** Printed the explicit closed-form `finite(m,r,q)` expression and element count $n=m+r+2$ (`n=42`, `n=82` at $q=2/5$) in Section 3 while noting the computed values come from the family in Part E (derivation in script).
- **Recommended items:** Stated $q=2/5$ for `0.4959243746` and $q=49/125$ for `0.4959230317`; updated Theorem `thm:n4` phrasing to "sequentially reveals a permission vector $D \in \{0,1\}^4$"; added "(after rescaling the 61 masses by $1-\varepsilon$)" in the sentinel limit note.

## Version 1.0.1 — December 25, 2026

Post-release review revision of v1.0.0 (`10.5281/zenodo.25615844`, Concept DOI `10.5281/zenodo.25615843`):
- Added the reverse inequality `c*(n) <= 1/2` (`n >= 2`), zero-padding monotonicity `c*(n) <= 272/545` (`n >= 5`), and existence of `lim c*(n)`.
- Stated the exact `dual_general` DP reduction and the `p_i = 0` polynomial-extension convention.
- Added explicit definitions of Algorithm 3 and its shifted variant (`delta = 0.014`), and updated Table 2 order-model column to `adversarial (DLN indexing)`.
- Corrected the 61-element example wording from instance balance to sentinel value (`min_i C_i = 0.486216`; sentinel `0.48582047 < 0.486307`).
- Corrected `FSZ2026` title, added `FSZ2021` and `CVZ2014`, clarified `DLN2026` Theorem 3.2, and attributed the `m = 2` prefix family to this paper (`Part E`).
- Corrected `check_independent_ocrs.py` check count from `25` to `23`.

## Version 1.0.0 — December 24, 2026

Initial public release.
