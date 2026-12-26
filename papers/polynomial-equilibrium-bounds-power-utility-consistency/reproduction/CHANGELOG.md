# Changelog

## Version 1.0.1

Following post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25578829`), this maintenance release makes six mathematical and attribution corrections and updates release metadata:

1. **Theorem 2(3) proof (`main.tex`):** Corrected the cubic deviation kernel minimum to $h_3(\alpha^*) = (62 - 13\sqrt{13})/27 > 14/25$ with the exact integer chain $1172^2 = 1373584 > 1373125 = 325^2 \cdot 13$, and recorded the sharp kernel constant $27/(62 - 13\sqrt{13}) \approx 1.78479 < 25/14$.
2. **Theorem 2(1), Abstract, Table 1, and Section 5:** Restricted the $1 + O(d/n)$ approximation claim to full-availability singleton monomial games ($S_i = \{\{r\} : r \in R\}$, $c_r(x) = a_r x^d$) with bounded weights and coefficients, and added the disjoint-resource counterexample showing full availability is necessary.
3. **Section 3 ($q = 1$ consistency):** Replaced the invalid product-of-loads claim with the lexicographic ordinal potential $(\text{number of occupied resources}, \prod_{r:\ell_r>0} \ell_r)$.
4. **Theorem 4, Abstract, Section 5, and Bibliography:** Credited Igal Milchtaich (1996, *Games and Economic Behavior* 13(1):111–124, `doi:10.1006/game.1996.0027`) via the explicit 2-player unweighted player-specific payoff reduction (including restricted strategy sets), while retaining the short self-contained elementary proof.
5. **Proposition 3, Abstract, and Remark:** Added and proved global uniqueness of the $\Phi_c$ minimizer $\mathbf{s}^*$ for every $d \ge 2$ and $L \ge 15d$ via convex linearization and an integral comparison, aligning the Abstract and tightness remark with the proved domain.
6. **Section 5 (Decisive step):** Revised the statement to reflect that the Lemma 1 kernel bound gives $4/3$ (quadratic) and $27/(62 - 13\sqrt{13}) \approx 1.78479 < 25/14$ (cubic, $\xi_3 = 3/4$) for these diagonal potentials.
7. **Verification & Metadata:** Extended `scripts/verify_rdws_bounds.py` with exact integer verification of `1172^2 > 325^2 * 13`, the sharp cubic constant bracket `1.78479`, and Proposition 3's `L = 15d` branch inequality for `d = 2..6`; replaced placeholder DOI metadata with Version 1.0.1 referencing previous public version `doi:10.5281/zenodo.25578829` and added topic `pdfkeywords`.
