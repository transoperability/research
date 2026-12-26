# Changelog

## Version 1.0.3 (2026-12-24)

Updates from post-release review of Version 1.0.2 (`doi:10.5281/zenodo.25547492`):

- **Section 3, opening paragraph:** Replaced the claim that equality at $d = 3s$ ($n = 3s - 1$) requires $(h,k) = (s, 2s-1)$ and that adjoining $\mu_{\mathrm{mid}}$ is necessary with the exact two-realization characterization: $(h,k) = (s, 2s-1)$ (odd $k$, midpoint-augmented, gap $2q+2$) and $(h,k) = (s+1, 2s-2)$ (even $k$, no midpoint, gap $2q+1$).
- **Section 1, open question 2:** Clarified that the even symmetric core $A \sqcup A_{\mathrm{sym}}$ does not force a 1-unit defect at $d = 3s \ge 6$; the ceiling is attained both by the midpoint-augmented core of Section 3 and by the even core with $h = s+1$, $q = s-1$.
- **Header & Metadata:** Updated version to `1.0.3`, standardized the page 1 author block (`transoperability.com · .org`), explicitly labelled the pending DOI placeholder alongside previous public versions `1.0.2` (`25547492`), `1.0.1` (`25513291`), and concept record (`25472791`), and omitted pending DOI and `date-released` from `CITATION.cff`.
- **Unchanged Assets:** `verify_univonethird.py`, `fig_univonethird.pdf`, and `LICENSE` remain byte-identical to Version 1.0.2.

## Version 1.0.2 (2026-12-23)

Updates from post-release review of Version 1.0.1 (`doi:10.5281/zenodo.25513291`):

- **Theorem 3.2, proof (Cohen-Macaulay type $t$):** Replaced the inaccurate shorthand claim that adding $m+1$ maps every $m+r$ ($r \in R_1$) into $2m+R_2$ with the exact case split: for $1 \le r \le h$, add $m+(h+1-r)$ to land at $2m+(h+1) \in 2m+R_2$; for $r \in X^*$, add $m+1$ to land at $2m+(r+1) \in 2m+R_2$.
- **Theorem 4.1, proof (Cohen-Macaulay type $t$):** Replaced the inaccurate shorthand claim for $H^{-1}(0) \cup (m+H^{-1}(1))$ with the exact witness additions: add $m-1$ to $0$, $m-1$, $m+\mu_{\mathrm{mid}}$, and $m+(m-2)$; add $m+(h+1-r)$ to $m+r$ ($1 \le r \le h$) to reach $2m+(h+1)$ with $H[h+1]=2$.
- **Figure 1(b):** Regenerated `fig_univonethird.pdf` so the plotted curve shows the exact verified lower bound from Theorem 4.1, [9] ($\lfloor (d^2 - 6d + 5)/4 \rfloor$ for $d \ge 9$, fixing $d = 10$ from $8$ to $11 > 8$), and [10].
- **Header & Metadata:** Updated version to `1.0.2`, added `www.transoperability.org` to the author block, explicitly labelled the placeholder DOI (`10.5281/zenodo.25547492`) alongside previous public versions `1.0.1` (`25513291`) and `1.0.0` (`25472792`), and aligned `README.md` to reference `SHA256SUMS`.
- **Unchanged Assets:** `verify_univonethird.py` and `LICENSE` remain byte-identical to Version 1.0.1.

## Version 1.0.1 (2026-12-22)

Updates from post-release review of Version 1.0.0 (`doi:10.5281/zenodo.25472792`):

- **Section 6, Open Question 2:** Replaced the superseded question asking whether positive non-multiplicity excess exists for $d \in \{4, 5, 6\}$ with the verified sporadic examples realizing $t(S) > e(S)$ at every $d \in \{3, 4, 5, 6\}$.
- **Abstract & Remark 4.3:** Aligned framing to state that Theorem 4.1 extends the explicit family-based range to $d \ge 7$, with $d \in \{3,4,5,6\}$ covered by the sporadic examples in Section 6.
