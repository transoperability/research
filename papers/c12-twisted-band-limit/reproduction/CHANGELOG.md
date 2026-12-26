# Changelog

## 1.0.1
- Scoped title, abstract, remarks, and table captions to accurately state that the pure-integer verifier individually verifies the 14 submitted lowest nontrivial twisted-band witnesses corresponding to the 27 modes tracked from `w_{z,base} = 10^8` (`25/27` remain Morse-perfect in the strict limit, `12/8/5`); higher bands (`r >= 2, q >= 1`) and full completeness certification over all `dim V_{gamma_1} = 110` modes remain open.
- Disclosed the `snap = 10^6` (`10^{-12}` real resolution) rounding rule applied to `psi_int` prior to lexicographic tie-breaking, contrasting `10^{-17}`--`10^{-15}` symmetry-tie rounding noise with the genuine `2.43 x 10^{-10}` edge difference on `(6,4)` `point_inv`.
- Added bibliography and in-text citations for `DavisKahan1970`, `Forman1998`, `Kato1995`, and the companion even-parity paper (`doi:10.5281/zenodo.25614049` / v1.0.0 `10.5281/zenodo.25614050`).
- Closed model definitions (`sigma` formulas and orders `2,7,7`/`2`, `w_h`/`w_v` ranges, explicit statement dropping `Delta L_z` in this first-order twisted-band reduction), refined Proposition 1 to orbit-cycle lengths `12|O|` with exact `dim V_{gamma_1}` values (`24/24, 6/20, 8/28`, total `110`), and noted untracked `(7,3)` `point_inv` modes `{4,5}` and first-order transition scan values in Open Question 1.
- Hardened `evidence/verify.py` with strict CLI flag rejection (unknown flags exit `2`), `--negative` and `--tamper` modes (exit `1`), and an in-run witness-tamper control (`WITNESS_TAMPER_REJECT=PASS`).
- Added `www.transoperability.org` to the author block, switched `pdfkeywords` to topical keywords, removed duplicate `Acknowledgments.` text, and aligned `CITATION.cff` to `type: article`, `license: CC-BY-4.0` without `date-released` or unminted version DOI.

## 1.0.0
- Initial release (`doi:10.5281/zenodo.25614081`) analyzing the lowest nontrivial `sigma`-character twisted-band limit (`r=1, q=0`) on `T_{m,k} x_sigma C_{12}` across `(6,4)`, `(7,3)`, and `(7,4)`.
- Verified 12 strict-limit Morse-perfect `(1,3,3,1)` witnesses (`half_twist`: 8 `[4,2,2]`; `point_inv`: 4 `[0,2,2]`) and 2 collapsing `(6,4)` `point_inv` witnesses (`band_idx {2,3}`).
