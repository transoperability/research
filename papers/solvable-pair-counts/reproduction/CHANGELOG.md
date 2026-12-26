# Changelog

## 1.0.1 — 2026-12-25

- Fixed valuation scale in the minimum-dimension theorem (`v_p(N(L/R)) >= f d_S` for `q = p^f`), added Galois-descent / semisimple classification summary for `dim <= 7` (`sl_2`, `sl_2 + sl_2`, `sl_2(F_{q^2})`, `W_1(5)`, `W_1(7)`), and corrected the Block current-ideal wording (avoiding calling `S \otimes F_q[t]/(t^p)` simple).
- Defined `W_1(p)(F_q)` and its maximal subalgebra `W_0 = <e_0, ..., e_{p-2}>` explicitly, showing the partition of solvable pairs into `W_0`, transitive 1D lines, and transitive 2D solvable subalgebras.
- Added the Schur-lemma / centralizer justification for the `PGL_2(F_q)`-orbit size `q(q^2 - 1)` in Proposition `prop:a2`, and aligned Theorem `thm:sl3-char2` status honestly (proved at `q = 2` by direct enumeration; general-`q` formula conjectured from the sector decomposition and verified as a polynomial identity in code/Lean).
- Defined `u_3`, `su_3`, `psu_3(F_3) = su_3 / F_3 iI`, and `pgu_3(F_3) = u_3 / F_3 iI` explicitly over `F_9 / F_3`, replacing the "outer trace derivation" wording; narrowed Theorem 9 docstring in `SolvablePairCounts.lean` from general `q` to `q = 3` for `psu_3(F_3)`.
- Corrected script-scope attribution: `solvable_pair_count_checks.py` checks `S`, `D4`, `W(1;3)'`, `sl_3(F_2)`, and `M_2(F_2)` (and hashes `pgu_3 = 3,066,417` directly); it does not enumerate `Der(S) = 352`.
- Added verified references: Towers--Gutierrez--Fernandez (`arXiv:2511.08290`), Strade (`arXiv:math/0601413`), and Premet--Strade (`arXiv:math/0601380`, `arXiv:0711.2899`).
- Minor fixes: removed broken `mailto:henry@` author link; changed summary table header to `Status / value`; noted `5,616 = |GL_3(F_3)|/2 = |PGL_3(F_3)|` in Table `tab:a3`; noted `deficit 2` for `gl_3(F_3)`; updated Open Question 3 bounds (`<= 7` in char 2, `<= 8` in char 3); added MSC 2020 codes and keywords.
- Verification scripts (`solvable_pair_count_checks.py`/`.c` and `check_independent_solvable_pairs.py`) are unchanged from v1.0.0.

## 1.0.0 — 2026-12-25

- Initial release accompanying `arXiv:2612.33011v1` (`math.RT`, 20 Dec 2026).
