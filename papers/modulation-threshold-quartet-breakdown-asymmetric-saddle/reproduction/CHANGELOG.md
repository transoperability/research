# Changelog

## 1.0.1 (2026-12-26)
- Added exact Davis-Kahan margin link connecting the approximate witness vectors to the exact eigenmodes in both the manuscript (abstract, Section 2, Table 2) and `evidence/verify.py`.
- Upgraded `evidence/verify.py` to enforce `res < 1e-3` (`res_scaled_sq * 1000000 < vv^3`), the exact integer Davis-Kahan margin inequality (`8 * res_scaled_sq < dmin^2 * gap_num^2`), and strict CLI argument rejection (exit code `2` on extra arguments).
- Added explicit definitions of the half-twisted torus edges, graph Laplacian, cubical lower-star Morse counts, doubly perfect condition, and `E_y/E_x`; clarified Proposition 1 item status (observations vs. certified witnesses); corrected the anisotropy explanation to reflect `j`-constancy of the quartet modes; and added references.
- Clearly separated exploratory Table 3 sweep statements from certified Tables 1-2 results in the abstract.
- Cleaned PDF metadata (`pdftitle`, `pdfkeywords`), corrected the Rayleigh residual formula, added `CITATION.cff`, updated house block (`.com` and `.org`), updated `README.md` to reference Concept DOI `10.5281/zenodo.25510495`, and added Table 1 caption clarifications.

## 1.0.0 (2026-12-22)
- Characterized the modulation-amplitude breakdown threshold of the even-width `C24` quartet on `(4,3)`, `(4,4)`, and `(6,3)` at `wz_base = 100000000`.
- Demonstrated anisotropy resilience (`wv_base = 0` at `mu = 1` stays 4/4 perfect) versus sharp modulation-driven collapse (even-offset modes `idx0+2`, `idx0` break first; odd-offset partners stay doubly perfect).
- Certified asymmetric sign-flip saddle creation on `(4,3)`: `(1,5,5,1)/(1,4,4,1)` at `mu = 2500` (`idx = 8`) and one-sided perfection `(1,4,4,1)/(1,3,3,1)` at `mu = 4000` (`idx = 6`).
- Added 8 pure-integer witnesses and pure-stdlib dual-mode verifier `evidence/verify.py` (`S = 2^120`, `diff = 0 B`).
