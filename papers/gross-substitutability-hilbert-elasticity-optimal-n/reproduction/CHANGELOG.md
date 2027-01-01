# Changelog

## Version 1.0.4 — January 1, 2027

- **Key idea box (Decisive argument, p. 1):** Corrected `det(WS) >= 0 for N = 2 (failing at N = 3)` to `det(WS) >= 0 for every N; for N = 2 this yields delta(WS) = tr(WS) - 1 in [0, tau(B)^2], whereas the one-step bound delta(I_N - WS) <= 1 fails already at N = 3`, following post-release review.
- **Title and metadata:** Shortened the title to *Hilbert Elasticity under Gross Substitutability and Two-Good CES Tatonnement* (9 words) across `main.tex`, `CITATION.cff`, and `README.md`; bumped version from `1.0.3` to `1.0.4`.
- **Bibliography DOIs:** Added Crossref DOIs for Dobrushin (1956), Seneta (1981), Arrow--Block--Hurwicz (1959), Eisenberg (1961), and Chipman (1974).
- **Layout:** Tightened page margins slightly (`1.9cm`/`1.70cm`) and bibliography spacing so the manuscript remains 6 balanced A4 pages with 0 errors and 0 warnings.

## Version 1.0.3 — January 1, 2027

- **Theorem 2(2) (boundary iff clause):** Corrected `(with alpha* = sigma iff tau(B) = 0 and alpha* = 1 iff sigma = 1)` to `(with alpha* = sigma iff tau(B) = 0 or sigma = 1, and alpha* = 1 iff sigma = 1)`, since when `sigma = 1` we have `alpha* = 1 = sigma` even if `tau(B) > 0`.
- **Theorem 3 (include `kappa = 1`):** Removed the unnecessary `kappa != 1` restriction from the Theorem 3 statement and noted parenthetically that `kappa = 1` gives `g_1 === 0`, `tau(K) = 0`, and the unique equilibrium `u = v = 0`.
- **Section 1 (Dobrushin scrambling remark):** Added one sentence immediately after the `kappa_GS(M)` / `alpha_dom(M)` display identifying `kappa_GS(M)` as Dobrushin's scrambling coefficient `1 - delta(P) = min_{i!=k} sum_j min(P_{ij}, P_{kj})` rescaled from `P = I_N + alpha^{-1} M` for any `alpha >= alpha_dom(M)`.
- **Key idea box (prior-art check date):** Added `(checked 31 December 2026)` to the limited follow-up preprint search statement.
- **Metadata and version history:** Bumped version to `1.0.3` (January 1, 2027), removed the prior `1.0.2` own-version DOI banner from page 1 and the top-level `doi:` key from `CITATION.cff`, and added `1.0.2` (`10.5281/zenodo.25833328`) to the prior public versions list across `main.tex`, `README.md`, `RUN_RECORD.md`, and `CITATION.cff`. Separated the `pdfLaTeX` candidate build record from any subsequent release-time typesetting.

## Version 1.0.2 — December 31, 2026

- **Theorem 3(1) converse proof (sign fix and scale uniqueness):** Replaced the erroneous `a_{22} - a_{12} = -1` statement with the exact reduction `1 - a_{11} = -a_{21}` and `1 - a_{22} = -a_{12}`. Proved explicitly that `C := (sum_j K_{ij} xi_j^r) / xi_i` is independent of `i` iff `t = g_kappa(rt)`, that both log-scale equations collapse to `-a_{21} ln X - a_{12} ln Y = ln C` with nonzero coefficient vector `(phi, 1 + phi)/(1 + phi + psi)`, and that the solution line direction `(1 + phi, -phi)` matches the price-scaling direction `(p, P) |-> (tp, tP)`, establishing one-to-one correspondence between roots `t` and positive equilibria up to scale.
- **Abstract and Theorem 1(3) (boundary CES clarification):** Clarified that `M_path` is realized at an equilibrium price by a *boundary* CES exchange economy with nonnegative taste weights `beta_{hi} >= 0`, outside Cao and Wang's standing assumption `B >> 0`, and noted that any strictly positive perturbation makes `kappa_GS > 0`.
- **Theorem 3(3) proof (general rational family and relative scale):** Replaced the one-line "direct substitution" statement with the explicit reduction `u = v = ln(p/q)`, cleared-denominator identity `p^2(p^2+pq+q^2) + pq^3 = p^4 + pq(p^2+pq+q^2)`, and relative scale formula `s := P_1/p_1 = 1/(1 + kappa(q/p)^2) = p(p^2+pq+q^2)/(p^3+p^2q+pq^2+q^3)` (`(p,q) = (2,1)` gives `T = 7/2`, `s = 14/15`, `tau(K) rho(|A|) = 10/9`).
- **Theorem 2(1)--(2) proof (citations and absolute-value justification):** Added the justification that for `c = (1 - sigma) tau(B)^2 >= 0`, `max(|x|, |x - c|) = max(x, c - x)`, and cited Proposition 1, Lemma 2, and Lemma S5 (Appendix B.1, Proof of Proposition 2, following Equation (27)) of Cao and Wang (`arXiv:2612.40982v1`) for `delta(WV) <= delta(W)delta(V) <= tau(B)tau(E)` and `delta(WS) <= delta(W)delta(S) <= tau(B)^2`.
- **Theorem 2(3) and Corollary 3 (squeeze bound, explicit endowments, smoothness):** Added the row-norm upper bound `delta(I_3 - WS) <= 2` closing the limit via the squeeze theorem, wrote explicit endowments `e_{hi} = w_h S_{hi}`, and noted `C^1` smoothness of `F_{alpha^*}` (from `B >> 0`, `sigma > 0`, `e_bar > 0`) for Corollary 1(i) of Cao and Wang.
- **Metadata and formatting:** Removed the trailing slash from the author website URL, removed the unminted own-version DOI from page 1 and `CITATION.cff` (listing concept DOI `10.5281/zenodo.25818286` and prior public versions `1.0.0` and `1.0.1`), and adjusted margins slightly (`2.0cm`/`1.85cm`) so the manuscript typesets cleanly across 6 balanced A4 pages with 0 warnings and 0 overfull boxes (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## Version 1.0.1 — December 31, 2026

- Public release (`doi:10.5281/zenodo.25829761`): contraction-regime restriction for Theorem 2, Corollary 3, `|g_kappa'| <= tau(K)` magnitude bound, complete diagonal reduction statement, `alpha_dom(M_path) = 3`, Remark 2, and hardened `verify.py`.

## Version 1.0.0 — December 31, 2026

- Initial complete manuscript (`doi:10.5281/zenodo.25818287`).
