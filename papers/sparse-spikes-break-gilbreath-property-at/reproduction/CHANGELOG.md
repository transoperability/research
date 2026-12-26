# Changelog

## 1.0.1 (December 2026)
- Clarified the fair-parity (2-separated mass <= 1/2) hypothesis for the uninterrupted-subtraction parity barrier in the abstract.
- Clarified the existential quantifier in the monotone uniform failure theorem (abstract and Section 4): for each unbounded nondecreasing psi there exists a monotone nondecreasing f <= n * psi(n) whose uniform inputs fail infinitely often almost surely.
- Completed the non-monotone uniform remark by defining Y_k, bounding the remaining n_{k-1} right-edge terms via Lemma 3.7(ii), and strengthening the deterministic lower bound to D^{n_k-1} >= 3.
- Specified the right-to-left coordinate order (X_{n-1}, ..., X_{m+1}) -> (b_0, ..., b_{L-1}) for the F_2 involution and the eventual-bound choice of n_1 in Section 2, refined the quantifier wording in Proposition 2, and inserted the explicit induction step for n_k = 2^{2^k} in Section 4.
- Added Table 1 comparing growth envelopes across models, added Open Question 4 on weaker anti-concentration (2-separated mass <= 1 - epsilon for 0 < epsilon < 1/2), and completed the bibliographic entries for Liu (2026) and Nowicki (2026).
- Scoped the Reproduction section to finite cases only, extended `verification/verify_gilbreath_linear_growth.py` with the strengthened D^{n-1} >= 3 check, a finite fair-parity preservation check (L = 1..10), and a fourth negative-control mutation (`mutations=4/4`).
- Standardized page-1 Concept/previous-version DOI metadata, cleaned `pdfkeywords`, updated `CITATION.cff` (Concept DOI in `identifiers`, omitting unminted version DOI and `date-released`), and unified all checksum manifests as `SHA256SUMS.txt`.

## 1.0.0 (December 2026)
- Initial release (`https://doi.org/10.5281/zenodo.25614215`).
