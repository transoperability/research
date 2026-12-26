# Changelog

## Version 1.0.3 (December 2026)

Following post-release review, Version 1.0.3 applies the following mathematical, bibliographic, and packaging updates to Version 1.0.2 (`doi:10.5281/zenodo.25544491`):

- **Signed determinant formula eq. (13) and explicit closed form for $w$**: Corrected the missing pivot permutation sign $(-1)^{\mathrm{piv}+1}$ in $\det(M_{\mathrm{pref+out}})$ and stated the explicit closed form of $w \in \mathbb{Q}$ for both $r_0 \ge D$ and $r_0 < D$.
- **Hypotheses, terminology, and scope**: Made $p_i \ge 2$, $b_j \ge 2$, $E \ge 2$, fixed $(p_{\mathrm{bg}}, b_j, U)$ as $P \to \infty$, and the fixed residue class $E \bmod d$ explicit in Lemma 3.2 and Theorem 3.3; replaced "strictly lower-triangular" with "block lower-triangular" in Lemma 3.2 and Theorem 3.3; added the one-line justification of $v_j = T/Q + O_q(1)$; corrected the $(1-\gamma)P$ divisibility phrasing in Theorem 3.3(c); added Remark 3.4 (even $G \ge 2$ with unrestricted thin parities) and focused Open Question 2 on all-even thin components; and broadened "odd composite modulus" to "odd modulus" in the Abstract.
- **Bibliography, metadata, and manifest hygiene**: Updated the Kneser addition theorem citation to Kneser (1955), removed the mismatched DOI from the Axis-Simplex companion citation, cleaned PDF keywords and header metadata to reference the concept DOI (`doi:10.5281/zenodo.25443923`) and v1.0.2 predecessor (`doi:10.5281/zenodo.25544491`), and standardized the checksum manifest filename to `SHA256SUMS.txt` across all archive files.
- **Unchanged verification and figure**: `verify_asymm_multigcd.py` (102 primary exact checks, 31 Bareiss determinants up to $131 \times 131$, 17 composite $U$-ary sumsets, 195 negative controls) and `fig_asymm_multigcd.pdf` are unchanged and byte-identical to Version 1.0.2.

## Version 1.0.2 (December 2026)

- Added the explicit outlier-sharing block-triangular orbit construction in Theorem 3.3 extending all parts (a)–(c) to $\gamma \in (0, 1)$, tightened Abstract and Section 4 statements, and cleaned Figure 1 panel titles.
