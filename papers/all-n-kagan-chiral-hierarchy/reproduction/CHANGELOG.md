# Changelog

## Version 1.0.4 (2026-12-26)
- **Theorem 5.1 complementary corner proof repaired:** Replaced the false inequality `Q_n(z) <= n(1+e^2)^{(n-1)/2} <= 2n` (which fails for `n >= 100` at `e = (ln n)/(2n)`) with the mean-value-theorem bound `Q_n(z) <= n(1+e)^{n-1} <= n^{3/2}` since `(1+e)^n <= e^{ne} < sqrt(n)` in the corner, yielding `R_n = O(sqrt(n) ln n) = o(n / ln n)` (replacing `O(ln n)`).
- **Header, metadata, and record alignment:** Added `www.transoperability.org` alongside `www.transoperability.com` on page 1; removed house tokens from `pdfkeywords` (topical keywords only); removed self-DOI `\nolinkurl` line from page 1 and updated previous-version DOI to `10.5281/zenodo.25643001` (v1.0.3); updated `RUN_RECORD.md` with exact compiled PDF/source hashes, sizes, and page count; removed unshipped `artanh` verifier claim.
- **Section 2 & Section 1 definitions:** Replaced undefined symbols (`E(z), s(z), L`) with a direct definition of `R_n(z; X_0, m)` explicitly scoped to the envelope function itself; streamlined the Section 1 `n=2` paragraph to link directly to Section 2.
- **Section 5 auxiliary bounds:** Added exact identities `Q_n - P_n = ((1-e^2)/(2e))[(1+e)^{n-1} - (1-e)^{n-1}] >= 0` and `P_n - e Q_n = (1-e)^n >= 0`; added explicit rational bound `ln 2 < 53056/76545 + 1/78732 = 1910051/2755620 < 17/23`; noted monotonicity of `j/(2^{j-2}+1)` for `j >= 7`; printed the two-line large-`X_0` (`<= 1 + 1/X_0`) and large-`e` (`<= 1/e`) bounds.
- **Bibliography:** Corrected Geiger et al. *Chem. Sci.* 2020, **11** page range from `10185--10191` to `12453--12463`; completed companion record `10.5281/zenodo.25604390` title (*"...in the Models of Jia, Gong, and Wu"*) and marked it as concept DOI. Confirmed `{GirardKagan1998}` full DOI `10.1002/(SICI)1521-3773(19981116)37:21<2922::AID-ANIE2922>3.0.CO;2-1` was already intact.
- **Documentation:** Added this `CHANGELOG.md`, clarified abstract/Figure 1(b) envelope scoping, and noted the independent `401 x 400` `n=4` grid scan in Table 1 caption.

## Version 1.0.3 (2026-12-26)
- Repaired Theorem 5.1 Option A bound, conservative `n=4` witness rounding, Lean scope wording, and Kagan/Soai attribution.
