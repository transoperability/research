# Changelog

## 1.0.1 (2026-12-25)

- Repaired Section 2 model statement, Theorem 2.2 quantifiers (`{Unif({0,1}^n)}`-robust, `eps = 1/3`, `delta = 1/4`, sample-plus-query complexity `s + q`), and proof with explicit probability ledger (`3/4` vs `1/2 + o_k(1)`) and integer ceiling `m = ceil(36 * 2^k * ln n)`.
- Replaced Lemma 2.1 swap proof with the mixture decomposition yielding `d_TV(P, U^{otimes s}) <= max(a, b) <= C(s,2)/m`.
- Downgraded Appendix A (and abstract/attribution/caption references) from "alternative self-contained construction" to arithmetic ingredients only (farness and view-closeness proofs are omitted).
- Corrected Alon--Weinstein (`AW12`) bibliography entry to *Local correction with constant error rate* (*Algorithmica* 72(2):466--482, 2015) and clarified its `O(2^k)`-query self-corrector role alongside Halevy--Kushilevitz.
- Updated Abstract quantifiers and distinguished `s`-sample view from `q` queries.
- Added distribution-free implies robust note to Corollary 2.4 and `eps`-dependence to Open Question 1.
- Initialized `diff_coords[16] = {0}` in `verify_robust_junta.c` so `-Wall -Wextra -Werror` builds with zero warnings.
- Updated `README.md`, `RUN_RECORD.md`, `pdfkeywords`, `www.transoperability.org`, and version DOI notice (`Preprint (version DOI pending assignment)`).

## 1.0.0 (2026-12-25)

- Packaging revision: included compiled manuscript PDF (`paper/main.pdf`) inside the release archive under `unif-robust-junta-swap-1.0.0/`.
- Initial release of the short corollary note (`doi:10.5281/zenodo.25615690`).
