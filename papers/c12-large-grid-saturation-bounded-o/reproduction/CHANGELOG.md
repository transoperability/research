# Changelog

## 1.0.5 (2026-12-26)

Revision following post-release review of public version 1.0.4 (`doi:10.5281/zenodo.25635402`).

- **Section 1 item 3 (exact 3D cubical lower-star link definition):** Replaced the abbreviated "octahedron lower-star link" description with the exact edge and face rules implemented in `verify.py` (diagonal strictly-lower condition for edges `E`, all seven other cube vertices strictly lower for octants `F`, seam neighbors taken through `phi`).
- **Author block, PDF metadata, and page-1 header (actually applied in `main.tex`):** Added `www.transoperability.org` alongside `www.transoperability.com`, removed `B2AGI, Transoperability, Theory of Transoperability, ToT` from `pdfkeywords`, removed `\nolinkurl` and omitted the unminted v1.0.5 DOI line on page 1, and updated the previous-version pointer to `1.0.4` (`doi:10.5281/zenodo.25635402`).
- **Verifier CLI guard and `--negative` control (`verify.py`):** Added strict argument rejection (unexpected args exit `2`) and `--negative` (in-memory mutation of first witness rejected with `NEGATIVE_CONTROL_MUTATION=REJECTED`, exit `0`). Witness data JSON is byte-identical to `1.0.4`.
- **Eigenvalue subclusters:** Refined the two untwisted eigenvalue clusters in Section 2 to the four exact subclusters `[7,607, 7,619]` (4), `[10,101, 10,111]` (2), `[20,273, 20,308]` (4), and `[30,410, 30,446]` (2).

## 1.0.4 (2026-12-26)

Revision following post-release review of public version 1.0.3 (`doi:10.5281/zenodo.25616638`).

- **Section 1 certification clarity:** Defined `r = mode` and half-open bracket `[s_L, s_R)` explicitly in Section 1 item 1; clarified in Section 1 item 2 that the Davis--Kahan bound uses $\mu$-separation ($\ge \gamma_0$ from the Rayleigh quotient $\mu$ to every other eigenvalue $\lambda_j$, $j \ne r$), not a gap assumed around $\lambda_r$ itself; added the explicit octahedron lower-star link summation formula ($b_0 - 1$ to $c_1$, $b_1 = b_0 - (|V|-|E|+F)$ to $c_2$) in Section 1 item 3.
- **Companion baseline citation and lower-bound wording:** Added bibliography entry `\bibitem{c12moderate}` citing `doi:10.5281/zenodo.25488499` (prior release 1.0.0: `doi:10.5281/zenodo.25460444`) and cited it in the Abstract, Theorem 1, Table 1, Section 3, and Acknowledgments. Downgraded Theorem 1 item 3 from "Observed Even--Odd $m$ Split" to "Listed Even--Odd $m$ Pattern (lower bounds only)".
- **Witness archive reproducibility and verifier docstring:** Added the full SHA-256 hash of `c12_large_grid_witnesses.json` (`e722816e4478233faa1f913d1a9105c9a708f76ba81cf7494167160b544003be`) in Section 1 and the proof, noting that `(w_h, w_v)` are stored verbatim in the archive. Updated `verify.py` docstring to remove "optimal coupling" and "dichotomy preserved" wording and label all three seam counts as listed lower bounds with no exhaustiveness claim.
- **Metadata and house style alignment:** Updated version to `1.0.4` (`December 26, 2026`), removed unminted DOI lines and `\nolinkurl` from the PDF and `CITATION.cff`, updated the author block to list both `www.transoperability.com` and `www.transoperability.org`, cleaned `pdfkeywords`, enabled `lmodern` T1 fonts, and updated `RUN_RECORD.md` hashes and byte counts.

## 1.0.3 (2026-12-24)

Revision following post-release review of public version 1.0.2 (`doi:10.5281/zenodo.25543401`).

- Separated untwisted and half-twist (`Q`-perfect and `F2`-perfect) from point inversion `sigma` (`F2`-perfect only).
- Added self-contained operator definition block and Davis--Kahan factor-8 derivation.
- Framed all witness counts as certified listed lower bounds (`>= 12/873`, `>= 9/873`, `>= 14/873`).
- Added references to Davis and Kahan (1970) and Forman (1998).

## 1.0.2 (2026-12-22)
- Corrected exact Davis--Kahan inequality in Section 1 and `verify.py`, replaced `c12_large_grid_witnesses.json` (`e722816e`), and updated version/DOI headers.

## 1.0.1 (2026-12-22)
- Scoped claims to the three tested grids `(6,4), (7,3), (7,4)` and added open-question framing.

## 1.0.0 (2026-12-17)
- Initial release (`doi:10.5281/zenodo.25397669` concept record).
