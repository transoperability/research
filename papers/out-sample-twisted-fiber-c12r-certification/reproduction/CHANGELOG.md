# Changelog

## Version 1.0.5 (January 2, 2027)

- **CHANGELOG 1.0.4 DOI fix (required):** Updated the `1.0.4` changelog entry to state that the minted `1.0.4` DOI (`10.5281/zenodo.25775497`) was printed on the cover, in `README.md`, and in `CITATION.cff` at deposit.
- **Weyl separation proof of the index law:** Replaced the unperturbed fiber-model prediction sentence in Section 1 with the exact Weyl inequality proof on $(8,3)$ and $(9,3)$ ($\|P\|\le 81{,}550$ and $81{,}556$ from max in-plane diagonals $40{,}755$ and $40{,}758$ plus $\|D\|\le 40$, vs. narrowest band edge $w_{z,\mathrm{base}}\cdot 4\sin^2(\pi/108)\approx 338{,}368 > \|P\|$).
- **Clarity and scope:** Moved the $d_{\min}(v)$ and $\gamma_0$ definitions from the exploratory `float64` paragraph to Theorem 1; distinguished the fixed shift $s_4$ from the half-twist $s_{m/2}$ on $(10,3)$ in Open Question; noted that an unarchived `float64` pass over all modes of the six Laplacians finds no perfect modes beyond the $14$ listed; added a one-line verification command in Section 3; moved the AI-use statement immediately before References; removed the duplicate previous-version DOI line on page 1.
- **Metadata synchronization:** Bumped version to `1.0.5` / `January 2, 2027`, listed `1.0.4` (`10.5281/zenodo.25775497`) under previous versions, omitted the unminted `1.0.5` self-DOI, streamlined `RUN_RECORD.md`, and regenerated `README.md` and `SHA256SUMS`.

## Version 1.0.4 (December 30, 2026)

- **Metadata and hash synchronization (required fix 1):** Updated `RUN_RECORD.md`, `README.md`, `CITATION.cff`, and `SHA256SUMS` to match the actual packaged v1.0.4 files (`c12-out-of-sample-8x3-9x3-1.0.4.pdf`: 123174 bytes, SHA-256 `24b39c4edbb48e1a0dc37720061066a187a1138f0f089c38b220705e59a91d79`; `c12-out-of-sample-8x3-9x3-1.0.4.tex`: 17711 bytes, SHA-256 `5f42a7d58dea8ab078db5f252b534f9ee9c576fe0e213838930a719ca243064e`), separating the prior deposited v1.0.3 PDF (`118,938` bytes, `00c5a11feac845e255d159a8f85b6357714c5a7becf9e36a3cf49ae20b7a4fa9`) and `.tex` (`16,266` bytes, `d4881eef9eec18ea80ff6db992933d1dcd0a4a80ada0020910abd154ec28d926`) for reference.
- **$C_{108}$ deviation precision fix (required fix 2):** Corrected the reported $(9,3)$ half-twist deviation above $4\sin^2(\pi/108)$ from `+4.91%` to `+4.93%` (`+4.928%` to `+4.931%`) in the Verification Summary and Table 1 caption.
- **Open Question update (recommended 1):** Replaced the universal quartet-persistence question with the $(m,k)$ classification question, adding the high-precision exploratory finding (50-digit Rayleigh quotient iteration, not integer-certified) that on $(10,4)$ under half-twist $s_5$, modes $21$ and $23$ have Morse counts $(1,4,4,1)$ for both signs while modes $20$ and $22$ remain $(1,3,3,1)$.
- **Clarity and precision (recommended 2 & 3, optional 2):** Scoped the seam-orbit index rule in Section 1 as an unperturbed fiber-model prediction, defined $e_{\mathrm{sq}}$, $y_{\mathrm{sq}}$, and $\min_d$ with the derivation of the Davis–Kahan constant $8$ in the Verification Summary, and changed "certifies 6 of 610" to "certifies at least 6 of 610" in the Abstract.
- **House standards:** Bumped version to `1.0.4` / `December 30, 2026`, removed the trailing slash from `https://www.transoperability.com`, printed the minted `1.0.4` DOI (`10.5281/zenodo.25775497`) on the cover, in `README.md`, and in `CITATION.cff` at deposit, and listed `1.0.3` (`10.5281/zenodo.25738447`) under previous versions.

## Version 1.0.3 (December 29, 2026)

- Corrected the Davis–Kahan exponent from $\|v\|_2^6$ to $\|v\|_2^4$, refined the 14 witnesses to integer scale $10^{34}$, corrected the Neumann/Weyl criterion to $(S^4\min_d)^2$, printed the minted `1.0.3` DOI (`10.5281/zenodo.25738447`) on the cover, in `README.md`, and in `CITATION.cff` at deposit, and noted the `+4.93%` $C_{108}$ deviation (corrected from `+4.91%` in v1.0.4).

## Version 1.0.2 (December 28, 2026)

- Added witness refinement and tighter bounds on $(8,3)$ and $(9,3)$.

## Version 1.0.1 (December 28, 2026)

- Previous public version (`10.5281/zenodo.25697581`).

## Version 1.0.0 (December 25, 2026)

- Initial public version (`10.5281/zenodo.25510243`).
