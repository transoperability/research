# Changelog

## 1.0.5 — January 2, 2027
- Post-release review repair relative to `1.0.4-rc1`:
  - Replaced four raw label placeholders in Table 1 (`Prop. core`, `Lem. counts`, `Lem. golden`, `Thm. plane`) with Huang's exact theorem/lemma/proposition numbers (`Prop. 4.1`, `Lem. 2.3`, `Lem. 4.3`, `Thm. 1.2`).
  - Updated verifier output banners to `PAPER=dispersion-unit-square-1.0.5` and refreshed `SHA256SUMS`.

## 1.0.4-rc1 — January 2, 2027
- Post-release review repairs relative to `1.0.3-rc1`:
  - Fixed the closed-form identity for `kappa` in Section 1 from `2 - 2/sqrt(5)` (incorrect, `1.1056`) to `5 - 2*sqrt(5)` (`0.527864`).
  - Clarified in the note after Theorem 1 and in Open Questions that the `log N / N` lower bound is proved only along a subsequence (`limsup`), while the all-`N` bounds proved are of order `1/N` from below and `1/log N` from above; whether `gamma - N disp(N) >= c log N / N` holds for all large `N` remains open.
  - Updated verifier output banners to `PAPER=dispersion-unit-square-1.0.4-rc1` and refreshed `SHA256SUMS`.

## 1.0.3-rc1 — January 2, 2027
- **CRITICAL repair (Theorem 4(B)):** Replaced the false claim that symmetry in `(p,q)` makes the mixed partial vanish with the rigorous tangent-space eigendirection proof on the two-dimensional slice `Omega = {(p,q,r) : 0<r<=1, p>=r, q>=r, p+q=1+r}` using `e_1 = (1,-1,0)` and `e_2 = (1/2,1/2,1)`: under `(p,q,r) -> (q,p,r)`, `e_1 -> -e_1` and `e_2 -> e_2`, so `D^2G(e_1,e_2) = 0`, and both diagonal entries `g''(phi^-1) < 0` and `h''(rho) < 0` are strictly negative.
- **Exact Huang (arXiv:2612.48008v1) citations & tie handling (§3, Proof of Theorem 3(B)):** Opened the original arXiv HTML and cited exact section/equation numbers: Sections 2–3, Lemma 2.1 (generic perturbation for ties, replacing the earlier incorrect claim of a limiting convention in `E_s`), Lemma 2.2(i) (`T_e(s) = |I_e(s)|`), Lemma 2.3 Eqs. (2.2)–(2.4), Lemma 3.1 Eq. (3.3), and Proposition 4.1 Eqs. (4.1)–(4.2). Also fixed `Lemma lem:lattice` -> `Lemma 4.2` in Proof of Theorem 2(A), `A. Wiart` -> `J. Wiart` in Kritzinger–Wiart, and Lachmann–Wiart's title to match Huang [7],[8].
- **Theorem 3(C) scope & monotonicity:** Added explicit `for every N >= 4` scope and the trivial `N disp(N) >= gamma` remark on the asymptotic bound; added the derivative proof `f'(x) < 0` for `N >= 15`, `x in (0, gamma)`; corrected the tangent-line domain from `[0,1]` to `[0,1)`; noted the numerical minimum `Phi_min ≈ 0.0129534` at `t ≈ 0.28301` (within `0.00012` of `0.0128371`).
- **Abstract & provenance:** Added `"inside Huang's core integral inequality"` to the abstract and tightened it under 200 words; corrected prior public DOI lineage in `README.md` (`25851683` for v1.0.1, `25867511` for v1.0.2, concept `25840649`) and moved v1.0.2 mathematical repairs under `## 1.0.2`.
- **Optional cleanups:** Updated `PAPER=dispersion-unit-square-1.0.3-rc1` in Python and ISO C99 verifier banners; updated nontriviality threshold `1621 -> 1620` (`ceil(e^(14/gamma)) = 1620`); softened Section 4 title from `"Tight Four-Corner Octagon Bound"` to `"Four-Corner Octagon Bound"`.

## 1.0.2 — January 1, 2027
- Mathematical repairs relative to public 1.0.1 (`10.5281/zenodo.25851683`): imported-notation paragraph and conditional upper-bound statements, Fibonacci-block wrap case (`q_t + 1 <= j <= 2q_t`), octagon equality retraction (`N=1, R -> 0+`), asymptotic-bound derivation (`C_asymp / (log N - log(2*gamma))`) and planar threshold substitution (`N_0(eps) = ceil(exp(5/eps))`), Lean non-execution disclosure, bridge jump invariance argument, title softening (`Tight` -> `Improved`), `s_+` decimal (`0.853031`), completed `Kritzinger--Wiart` (`arXiv:2007.02297`) and `Lachmann--Wiart` (`arXiv:2109.11222`) citations, DOIs for Ostrowski and Dupain--Sós, and `alpha, beta` parameterization source.
- Standardized the AI-use disclosure paragraph as the final unnumbered paragraph before References.

## 1.0.1 — January 1, 2027
- Public release `10.5281/zenodo.25851683` prior to the v1.0.2 mathematical repairs.

## 1.0.0-rc1 — January 1, 2027
- Initial release candidate sharpening both sides of Huang's convergence rate for the optimal dispersion constant of the unit square (arXiv:2612.48008v1).
- Proves the zero-endcap golden-ratio rectangle bridge, universal bound disp(N) <= gamma / (N + 1 + 1/(4*sqrt(5))), and odd-Fibonacci-block lower bound limsup (N / log N)(gamma - N disp(N)) >= gamma / (12 log phi) > 0.328065, disproving gamma - N disp(N) = O(1/N).
- Proves the exact dominating tail-kernel supremum J_max ≈ 0.106391 (6.515x sharper than log 2), nonempty-strip bounds sum T_e(s) <= Ns - (1-s) and |E_s| <= 3N - 5, uniform rate gamma - N disp(N) <= 5 / log N for all N >= 2, and explicit planar threshold R_0(A, epsilon) = sqrt(A * (ceil(e^(5/epsilon)) + 1)).
- Proves the four-corner octagon lattice count sqrt(5) N <= R^2 + phi^3 R + sqrt(5) < (R+3)^2 and quantitative negative-definiteness of the pair-function Hessian at (phi^(-1), phi^(-1), rho).
- Bundles pure-integer Python and ISO C99 verifiers (byte-identical stdout, negative controls 1..4 exit 1, invalid flags exit 2) plus a pure-Init Lean 4.35.0 formal certificate (22 theorems, no Mathlib).
