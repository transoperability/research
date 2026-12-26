# Changelog

## 1.0.3 (2026-12-25)
- Title, abstract attribution, and definition scoped to dimension m >= 2 (Bhargava Corollary 11(b) vs. Section 6.3).
- Replaced the erroneous mixed-box pandiagonal congruence parenthetical with the period-sum proof of automatic great-pandiagonality for mixed hyperboxes.
- Corrected witness counts: 1,080 distinct half-shift antipodal pairs (checked from 2,160 starting cells) and 48 directed great-pandiagonal orbits comprising 24 distinct cell sets.
- Added the dimension m = 4 minimal-shape uniqueness corollary for (4,4,18,18) and updated Open Question 4 to m >= 5.
- Strengthened the m-factor Krasner-Ranulac induction proof (first-step divisibility, maximality, converse check, and zero-exclusion parity).
- Removed duplicate prior DOI line from README.md, added proof of c_j(2^r) = delta_{j,r}, replaced Carlitz-Smirnov label with a direct last-run derivation, added Ollerenshaw-Bree equivalence sentence, and cleaned PDF metadata keywords.


## 1.0.2 (2026-12-25)

- Neutralized archive filenames, Lean namespaces, verifier pass token, and documentation references to remove workflow tokens, and added `pdfauthor={Henry Chan Jung}` metadata.

- Added the mixed-box bijection and $Z(P_r)$ reduction proposition before the mixed-box threshold theorem, explicitly defining Krasner–Ranulac strides $s_j = \prod_{i<j} d_i$, proving the all-axes-$2\pmod 4$ impossibility directly, and replacing the general 2-adic gap argument with a self-contained prime-case proof for $a \in \{1, 3, 5, 7\}$ (demoting the 2-adic gap to an observed remark).
- Added the Interval Subset-Sum Lemma and a complete proof for the infinite family $(16, 2a, 2b)$ ($a, b \ge 9$ odd); marked the $(16, 18, 18)$ ($38/24{,}360$) and $(4, 4, 18, 18)$ ($228/146{,}160$) counts as finite verifier results.
- Added the complete uniqueness proof for the minimal mixed shape $(4, 18, 30)$ ($N = 2{,}160$), the derivation $M_{\mathrm{total}}(4,18,30) = 128 \cdot 9! \cdot 15!$, and the justification for dividing by $8$ via the free action of $(\mathbb{Z}/2)^3$.
- Fixed normalization in Lemma~\ref{lem:dft}, Case~1 constancy step, and Case~2 orthogonal-line equation in Theorem~\ref{thm:dichotomy}.
- Clarified the $m$-factor Krasner–Ranulac induction (distinguishing Long 1967's 2-factor theorem), formal Dirichlet series convention ($\operatorname{KR}(1,\dots,1)=1$), Carlitz–Smirnov inclusion–exclusion, $W(B_m)$ action, and Section~4 cross-reference in the Abstract.
- Documented exact auxiliary scopes of the bundled Lean~4.35.0 files and noted that the `lean` binary is absent from the build environment.
- Added `--negative` (exit `1`) and unknown-flag (exit `2`) handling to `code/verify_witness_4_18_30_direct.py` and `code/independent_check_bk.py`, plus terminal token `INDEPENDENT_CHECK_BK_PASS` to `code/independent_check_bk.py`.
- Updated `README.md` (removed duplicate DOI, documented `6x6 brute most-perfect = skipped`), `CITATION.cff` (`Ollerenshaw–Brée` accent, `1.0.2`), and manuscript metadata (`transoperability.org`, topical `pdfkeywords`).

## 1.0.1 (2026-12-24)

- Published Zenodo archive `10.5281/zenodo.25607674` with explicit $(4,18,30)$ witness CSV and standalone direct checker.

## 1.0.0 (2026-12-23)

- Initial release (`10.5281/zenodo.25550443`).
