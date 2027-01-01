# Changelog

## 1.0.2 (January 1, 2027)
- Post-release review proof correction (Section 4, Diagonal-relaxation arithmetic checks): replaced the invalid diagonal-increase argument (which can raise matrix rank above $r$, e.g. $r = 1$, $Z = \mathrm{diag}(1,0) \mapsto I_2$) with the exact Gram-ball convexity proof showing that the rank-$\le r$ maximum of $\langle C, Z\rangle$ ($C \succeq 0$) over $D_\eta$ is attained at $\|u_i\|^2 = 1 + \eta$ and therefore equals $(1 + \eta)\operatorname{val}_r(C)$. Verifier scripts are unchanged from `1.0.2`.

## 1.0.2 (January 1, 2027)
- Revisions addressing post-release review feedback on `1.0.2`:
  - **Title, Abstract, Remark 1:** Updated title and abstract to reflect the unconditional `M(r) = Theta(r^2)` and `Delta = O(n^{1/3})` result of Theorem 7 (root-system instances) and the unconditional dual-BCH relative gap bound `c_0 = 1/612` of Theorem 6.
  - **Theorem 6 (The dual-BCH family):** Added complete unconditional proof via even-8-wise independence, degree-2 hypercontractivity, and Holder's inequality giving `val_r(WAW) <= (1/d)(1 - 1/(612r))` and `M(r) <= m_r <= 258r^4` (`c_0 = 1/612`).
  - **Section 4 (`D_eta` regime):** Replaced conditional wording with the unconditional two-line analysis: the gap closes for every fixed `eta > 0` at large `r`, and persists unconditionally for `eta <= 1/(612r)` for both families. Removed the unproved parameter `69`.
  - **Open Questions:** Moved Theorem 6 and the `D_eta` regime to Settled, deleted `Decisive step`, and kept only the best constants `c_0` in Theorems 6 and 7 as open.

## 1.0.2 (January 1, 2027)
- Revisions addressing post-release review feedback on `1.0.2`:
  - **Root-system instances (`Theorem 6`):** Added complete proof that the `4r^2` root-system vectors `e_j`, `(e_i +/- e_j)/sqrt(2)` in `R^{2r}` yield `M(r) <= 4r^2` (`c_0 = 1/36`), settling `M(r) = Theta(r^2)` and sharpness up to `Delta = O(n^{1/3})`; updated Key idea, Open Questions, and Decisive step accordingly.
  - **Fourth-moment upper bound (`Proposition 8`):** Added one-paragraph proof that `E[S^4] <= 15s^2` for every zero-diagonal symmetric `B` (strictly if `B != 0`) and removed that item from Open Questions.
  - **Weighted trace relaxation `T_w`:** Proved that the rank-one point `Z = zz^T` (`z_i = sqrt(d)(v_i)_1`) attains `1/d` over `T_w` for every `r >= 1`; updated Key idea, Section 4, and Open Questions (deleted prior open item (ii), moved to Settled).
  - **Verifier comment cleanup:** Cleaned comment headers in `verify_liu_ma_zhang_2612_40367.c` and `verify_liu_ma_zhang_2612_40367.lean` (no logic changes).

## 1.0.2 (January 1, 2027)
- Required, recommended, and optional revisions addressing review feedback on `1.0.1` (`10.5281/zenodo.25841081`, concept DOI `10.5281/zenodo.25828086`):
  - **Title & `M(r)` definition:** Revised title (`paper.tex`, `pdftitle`, `CITATION.cff`, `README.md`) to state explicitly that the `O(n^{1/5})` SDP sharpness bound is conditional. Aligned `M(r)` in Section 2 with Lemma 5.1 of Liu--Ma--Zhang (relative gap `>= c_0 val_m(A)/r` for `r >= r_0`, rather than merely strict gap).
  - **General-`r` construction:** Added explicit dual-BCH sign-orbit definition (`h(u)_i = (-1)^{Tr(u_1 x_i + u_3 x_i^3 + u_5 x_i^5 + u_7 x_i^7)}`), multiset/multiplicity handling, derivation of the isotropic condition from even-2-wise independence, and distinction from the full-hypercube branch used in the `r=1,2,3` certificates.
  - **General-`r` BCH independence proof:** Added Proposition `prop:bch` proving even-8-wise independence for all `r >= 1` via the BCH bound (designed distance 9), correcting the prior `(15,4)` limit wording (the verifier directly checks up to `k=4` at `d=15`, while `d=15, t=4` is even-8-wise independent by Proposition `prop:bch`).
  - **Diagonal relaxations:** Clarified that the `eta = 1/(138r)` and `T_w` lines are arithmetic checks only; gap persistence over `D_eta` depends on the conditional `val_r(WAW) <= (1/d)(1 - 1/(69r))` bound, collapse over `T_w` is not proved here, and `alpha = 2/17, 69, 138` are parameters of the conditional statement.
  - **Lemma 3 proof:** Added the full verified multigraph coefficient derivation (`A`, `P_2`, `D`, `C_4`, `s^2`, `R_2`, `Tr(B^4)`).
  - **Remark 1 premises:** Added `Delta' = max{r_0, Delta + 1}` and `r >= Delta'`, marking `Delta <= O(n^{1/5})` as a conditional implication.
  - **Bibliography & metadata:** Added MacWilliams--Sloane (1977), distinguished `r=2,3` (2-design identity only) in the abstract, added table caption explaining multiplicities and Barvinok--Pataki `binom(r+2,2)`, noted `W_4, W_5` live in the verifier script, removed top-level `doi:` in `CITATION.cff` (moved concept and prior DOIs to `identifiers:`), cleaned phrasing in `README.md` and `paper.tex`, and kept the verifier scripts unchanged.

## 1.0.1-rc1 (January 1, 2027)
- Required fixes addressing review feedback on `1.0.0`:
  - Added full definitions, Lemma 1 (orthogonal-projector duality `val_m(WAW) = 1/d`), Proposition 2 (`m_r <= 256r^4 + 2r <= 258r^4`), and Lemma 3 (exact fourth-moment chaos identity and `15s^2 - E[S^4] = d(d-1)(12d-17)` on `K_d`).
  - Corrected dual-BCH table/text, table headers, `r=1` exact rank-1 optimum `(229 + 30*sqrt(2))/578 approx 0.46960`, and references verbatim.

## 1.0.0 (December 31, 2026)
- Initial release candidate manuscript with pure-integer Python 3 verifier plus companion C99 and Lean 4 verifiers.
