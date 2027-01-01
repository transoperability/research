## 1.0.2 (2027-01-01)
- **CRITICAL attribution fix (Herzog–Hibi–Stamate 2021)**: Narrowed the citation in Section 1 and the Key idea box to state accurately that residue eventual periodicity was proved for `3`-generated shifted families and observed for general generator counts (the family here has `2w+2` generators), replacing "sharpening" with "a case of".
- **O'Neill–Pelayo (2017, arXiv:1708.09527)**: Separated the `P`-periodicity of the Cohen–Macaulay type `t_R(s)` from the conjectures in the Abstract, Key idea box, Theorem 1, and Open Question 1, noting that it follows from Theorem 4.8 and Corollary 4.9 of O'Neill–Pelayo applied `md` times (since `e(s) >= e(0) > 2Td >= T^2`); added bibliography entry `ONeillPelayo2017`.
- **Notation & clarity**: Renamed `r_0 = (T+1-2m) mod T` in Section 1 to `\rho_0` to avoid colliding with `r_0(s) = (m-b)\Delta_r` in Theorem 3; clarified `\mu(j)` as the minimal generator count of `\tr(K(S_j))`; added the Gate 3 implication note and `s_r = 0` (`t_R = 1`) qualifier to the Abstract; added the observed Frobenius quotient candidate formula to Open Question 3 (marked as unarchived).
- **`RUN_RECORD.txt` consistency**: Rebuilt dynamically from the actual `pdflatex` output PDF bytes, page count, and SHA-256 hash in this archive, removing the contradictory engine/deposited-PDF wording.
- **Metadata**: Cover date updated to January 1, 2027 (Version 1.0.2), page-1 own-version DOI line and trailing slash on `www.transoperability.com` removed, `CITATION.cff` updated to `version: "1.0.2"` with `identifiers:` (Concept DOI `10.5281/zenodo.25469174` and prior v1.0.1 DOI `10.5281/zenodo.25834601`) and no top-level `doi:` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

# Changelog

## 1.0.1 (2026-12-31)

- **Scope discipline (Abstract, Corollary, Theorem 3):** Narrowed claims from universal statements over all positions and parameters to the verified range of Table 1 (14 configurations, 683 distinct semigroups, 2 to 6 full periods), separating general statements as explicit conjectures. Clarified in the proof of Theorem 3 that the palindrome identities for `colen_R` and `mu_R` do not follow from the coordinate involution alone.
- **Canonical trace residue attribution:** Identified `colen(j)` as the residue `res(S_j)` of Herzog, Hibi, and Stamate in Section 1 and added bibliography entries for their 2019 *Israel J. Math.* and 2021 *Semigroup Forum* (`arXiv:2008.01428`) papers. Added the DOI (`10.5281/zenodo.25469129`, concept `10.5281/zenodo.25469128`) for `Jung2026MasterWave`.
- **Extended verification suite:** Expanded `verification/verify_self_w2_p01_oq86.py` from 8 configurations (299 semigroups, 889 checks) to 14 configurations (683 semigroups, 2,035 checks), extending `(3,4)` and `(5,2)` to 6 full periods and adding `(3,6)`, `(3,8)`, `(5,5)`, `(7,3)`, `(9,2)`, and `(11,2)`. Updated Table 1 accordingly (`G1 440/440`, `G2 683/683`, `G3 683/683`, `G4 229/229`).
- **Verifier hardening:** Wrapped negative residue indices explicitly into `[0, e-1]` in the minimal-generator check, added a comment explaining why `e = x - d` is omitted from the Dijkstra step list, and rejected unrecognized command-line flags with exit code 2.
- **Algebraic step & gate independence:** Added the one-line algebraic proof that `e(s) - e(s - P) = 2Pmd = mdT` (since `T = 2P`) in Theorem 1, and noted in Section 4 that Gate 3 is implied by Gate 2 and the `(q, r_0)` part of Gate 4 is coordinate algebra.
- **Formatting and metadata:** Replaced the opening box header with `Key idea.`, removed the page-1 own-version DOI line, standardized the 4-line author signature to `.com` without a trailing slash, placed house keywords after topic keywords, corrected `SHA256SUMS.txt` to `SHA256SUMS` in `README.md`, and added `CITATION.cff` and `CHANGELOG.md` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0 (2026-12-21)

- Initial release archived at https://doi.org/10.5281/zenodo.25469175 (concept https://doi.org/10.5281/zenodo.25469174).
