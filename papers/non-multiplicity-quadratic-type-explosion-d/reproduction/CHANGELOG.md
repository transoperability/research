# Changelog

## Version 1.0.3 (December 2026)

- **Lifting proof completion (Theorem 3.1(3))**: Added the piecewise three-block minimum justification for $E(c_0) = 2(m-1-c_0) + 4P + 6 - 3d_0 \ge b + 1 > 0$ in the $q = 4$, $K \nmid c$ case.
- **Verification scope and ceiling attribution**: Clarified in the abstract and Section 4 that the Python verifier audits finite ranges (20 semigroups by default, 31 in `--full`), while universal statements are proved in the text and the upper bound $\limsup \le 1/2$ uses the cited ceiling (1).
- **Verified companion DOIs**: Added published Zenodo DOIs for all cited companion works (`10.5281/zenodo.25466944`, `10.5281/zenodo.25468009`, `10.5281/zenodo.25468032`, alongside `10.5281/zenodo.25457758`).
- **Proof clarity and gap sharpness**: Explicitly noted the $m$-addition step in Theorem 2.1(2), the blockwise symmetry $R_1^{(h,b)} = m - R_1^{(h,b)}$ and substitution $r_1 = m - r$ (excluding $r = 1$) in Theorem 2.1(3), and the observed runner-up gap $= 2$ across all 12 audited $N_{h,b}$ instances in Section 4.
- **Metadata & package hygiene**: Standardized Page-1 front matter (including Concept DOI `10.5281/zenodo.25467411` and previous version `10.5281/zenodo.25547662`), replaced generic PDF keywords with subject keywords, narrowed Acknowledgments to the foundational monograph, unified CLI verifier flags, and sealed all 9 files in `SHA256SUMS.txt`.
- **Unchanged assets**: `verify_nonmultquad.py`, `fig_nonmultquad.pdf`, and `fig_nonmultquad.png` remain byte-identical to Version 1.0.2.

## Version 1.0.2 (December 2026)

- Published Zenodo record `10.5281/zenodo.25547662`.

## Version 1.0.1 (December 2026)

- Published Zenodo record `10.5281/zenodo.25511196`.

## Version 1.0.0 (December 2026)

- Initial release (`10.5281/zenodo.25467412`, concept DOI `10.5281/zenodo.25467411`).
