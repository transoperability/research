# Changelog

## 1.0.3 (2026-12-24)

Revision addressing post-release review items on the `10.5281/zenodo.25584777` line (building on v1.0.2, latest public release v1.0.1 `doi:10.5281/zenodo.25585054`):

- **Section 2 (Setting and Notation):** Made the Loewner domination direction and passive symplectic rotation explicit: every physical Gaussian measurement seed $M$ dominates a pure seed $M_0 = (1/2) O \operatorname{diag}(D^{-1},D) O^T$ with $O \in \operatorname{Sp}(2n) \cap \operatorname{O}(2n)$ and $D \succeq I_n$, giving $s(F,M) \le s(F,M_0) = s(O^T F, (1/2)\operatorname{diag}(D^{-1},D))$ with $O^T F$ uniform on $\mathbb{S}^{2n-1}$.
- **Section 8 (Open Questions, item 1):** Qualified Proposition `prop:sharp` accurately as showing that the second-moment estimates behind the $E^{3/2}$ ($n=2$) and $E^2/\log(2E)$ ($n=3$) rates have the optimal order in $a$ for the $k=1$ family (so this averaged-KL argument cannot be improved on that family), without claiming protocol attainability of those sample complexities.
- **Section 8 (Open Questions, item 2):** Corrected both rank-$k$ tail exponents from $(n-k)/2$ and $(n-k+1)/2$ to $(n-k+1)/2$ and $(n-k+2)/2$ for general $k \ge 2$ (consistent with $n/2$ and $(n+1)/2$ at $k=1$).
- Synchronized package directory name, `CITATION.cff` version, and `README.md` heading to `1.0.3`.

Verification scripts (`verify_preskill_2612_18669.py`, `verify_preskill_2612_18669.c`, `check_independent_fewmode_gaussian.py`), figure (`fig_sensitivity_tail.pdf`), and Lean file are unchanged from v1.0.2.

## 1.0.2 (2026-12-24)

Revision addressing post-release review items on v1.0.1 (`doi:10.5281/zenodo.25585054`):

- Replaced `log E` with `log(2E)` in the `n = 3` lower bound across the Abstract, Theorem `thm:sample`, proof, Table `tab:summary`, introduction, and open questions so the bound is well-defined and valid on the full domain `E >= 1`.
- Replaced the unspecified `1 - Tr(rho^2) = O(epsilon)` promise in Theorem `thm:sample` with the explicit constant `1 - Tr(rho^2) <= 15 epsilon` (noting `<= 25 epsilon / 2` for mixed-state tomography and `<= 15 epsilon` for nearest-pure-state learning).
- Distinguished Theorem B.13 (`O(epsilon)` impurity, mixed-state tomography) from Theorem B.15 (`O(sqrt(n) epsilon)` impurity, nearest-pure-state learning) for `n >= 5` in the introduction and Table `tab:summary`.
- Corrected the author list and arXiv version for `CMF2026` (`arXiv:2603.18136v2`) to S. Chen, F. A. Mele, M. Fanizza, A. Li, Z. Mann, H.-Y. Huang, Y. Chen, and J. Preskill.
- Added the missing `a tau >> 1` regime, exact `2/(a tau)` asymptotic, and uniformity-in-`a` clarification to the motivating example in Section 1.
- Scoped the introductory heterodyne-optimality statement to `n >= 2` (noting `Theta~(E / epsilon^2)` for `n = 1` mixed-state tomography).
- Added conditioning clarification in Lemma `lem:tail`, Loewner-monotonicity note and expanded citation range in Section 2, heterodyne upper-bound comparison and zero-mean note beneath Table `tab:summary`, and quotation citation-key note in Section 1.
- Synchronized package directory name, `CITATION.cff` title/version, and `README.md` metadata to `1.0.2`.

Verification scripts (`verify_preskill_2612_18669.py`, `verify_preskill_2612_18669.c`, `check_independent_fewmode_gaussian.py`), figure (`fig_sensitivity_tail.pdf`), and Lean file are unchanged from v1.0.1.

## 1.0.1 (2026-12-24)

Metadata update (`doi:10.5281/zenodo.25585054`), abstract tightening, motivating example paragraph, and `CMF2026` title update.

## 1.0.0 (2026-12-24)

Initial release (`doi:10.5281/zenodo.25584778`).
