# Changelog

## Version 1.0.0 (December 24, 2026)
- Initial complete release answering the multi-constraint question in Section 6 of Wu and Xia (`arXiv:2612.36926v1`).
- Includes the analytic QR normal form with explicit perturbation estimate (Theorem 1), exact `theta* = 7/8` breakdown inside `K ⊆ T` (Theorem 2), smooth 1D spectrum via the refined Bézout inequality (Theorem 3), non-extension of Corollary 4 (Proposition 1), and unique global minimizer with indefinite Lagrangian Hessian (Proposition 2).
- Packaged with exact Python 3, ISO C99, independent checker, and Lean 4 integer-identity scripts.

## Revision Notes (1.0.1, December 24, 2026)
- Printed resolved title *Explicit KL Exponents for PLQ Functions on the Sphere* for `arXiv:2611.32392` and updated the crediting sentence accordingly.
- Added Crossref DOI `10.1007/bf01580852` to Yuan (1990).
- Tightened bibliography item spacing so all 6 references fit on page 7 (eliminating the lone orphan line on page 8).
- Refreshed `SHA256SUMS` (no mathematical claims or verification scripts changed).

## Revision Notes (1.0.2, December 24, 2026)
- Added `k >= 1` (`K != {0}`) hypothesis to Theorem 1, Abstract (1), and Open Questions (noting `k = 0`, `n > m` yields `theta* = 1/2`).
- Replaced the invalid perturbation inequality in Theorem 1's proof with the direct bound `||grad_v R|| = O(delta ||z||^3)` and `||grad_z R|| = O(delta ||z||^3)`, and corrected `C_1 delta <= 2 c_0` to `C_1 delta <= 2 c_0^{3/4}`.
- Clarified Abstract (2) (`[-1/2, 1/2]^3` sign-lock valley argument; `m >= 4` lower bound sketched, not proved) and Abstract (3) (refined Bezout bound for smooth 1D intersections, with `K not subseteq T` for `m >= 2`).
- Added explicit `B != 0` remark in Theorem 2 Case 2.
- Added full proof for Theorem 3 (smooth 1D intersection, Fulton Sec. 12.3 refined Bezout inequality, evenness, attainment, `m = 2` spectrum with `d = 1` separated as `f = x^2`, and `m = 3` addition chains).
- Completed bibliography: added authors `Y. Chen, S. Pan, and A. Qi` to `arXiv:2611.32392` and added `Ai--Zhang--Yuan` (`arXiv:2409.01697v1`).
- Updated Lean 4 theorem count from `12` to `13` in Table 1 and `RUN_RECORD.md`.
- Updated p. 1 header URLs to include both `.com` and `.org`, updated version to `1.0.2`, added Concept DOI `10.5281/zenodo.25579588` (prev v1.0.1 `10.5281/zenodo.25581455`), and cleaned `pdfkeywords`.
- Refreshed `SHA256SUMS` after recompiling `paper/main.pdf` (8 pages, zero warnings).

## Revision Notes (1.0.3, December 25, 2026)
- Added explicit LICQ hypothesis ($\operatorname{rank} J_g(0) = m$) to Theorem 3, its proof, Abstract (3), and Open Questions (Settled), ensuring $Q_{\mathbb{C}}$ is locally a smooth complex curve at $0$ and $0$ is an isolated complex zero of $\{f, g_1, \dots, g_m\}$.
- Split the $m=3$ addition-chain realization statement in Theorem 3(4), its proof, and Abstract (3): length-3 chains have endpoints $d \in \{4,5,6,8\}$ (realizing $2d \in \{8,10,12,16\}$ via $f = y_3^2$), while $2d \in \{2,4,6\}$ are realized separately ($f \in \{x^2, y_1^2\}$ on $y_1=x^2, y_2=y_1^2, y_3=y_2^2$ and $f = y_2^2$ on $y_1=x^2, y_2=xy_1, y_3=y_2^2$).
- Added the QR chart Implicit Function Theorem invertibility, bi-Lipschitz Riemannian/coordinate gradient equivalence paragraph, $k \le n - m$ note, and unified $U(v,z)$ notation in Theorem 1.
- Renamed Remark 1 to *Cascade Lower Bounds ($m=3$) and Sketch ($m \ge 4$)* and added the explicit $m=3$ real-analytic cancellation curve family ($z_4=t$, $z_3=t^k$, $z_2=t^{2k-1}-4t^{14k-13}$, $z_1=(z_2^2-2t^{12k-10})/t$).
- Attributed Balashov–Polyak–Tremba Conjecture 1 as cited in Wu and Xia (`arXiv:2612.36926v1`).
- Promoted the non-LICQ one-dimensional order bound question (with the complex-branch counterexample structure $g_1=y^2+z^2$, $g_2=z^2+xy$, $f=(y-x)^2+z^2+x^2$) to Open Questions (d).
- Led Abstract (1) with the QR reduction, updated header date/version to December 25, 2026 / Version 1.0.3 (previous version v1.0.2: `10.5281/zenodo.25621159`), added matching `keywords` in `CITATION.cff`, and refreshed `SHA256SUMS`.
## Revision Notes (1.0.4, December 25, 2026)
- Fixed the duplicate author-block URL on p. 1 so both `www.transoperability.com` and `www.transoperability.org` appear as intended.
- Corrected the perturbation constant condition in Theorem 1's proof from $C_1 \delta \le 2 c_0^{3/4}$ to $C_1 \delta \le 2 c_0$ (using $\|z\|_2^3 \le c_0^{-3/4} h_0(z)^{3/4}$).
- Replaced the QR chart Implicit Function Theorem map $\Gamma$ with $\Phi(y,\eta;v,z) = (y - R(y,z)(v,\eta),\, \eta - U(y,z)^{-T}P(z))$ with the explicit block-triangular Jacobian argument and why $D\Psi(0)$ maps onto $T = T_0 Q$.
- Added the real-analytic orthogonal-complement Gram--Schmidt construction for the first $n-k-m$ columns of $R(y,z)$ (Theorem 1), the bi-Lipschitz transfer from $h_B$ to $f|_Q$ via the graph chart $\psi(z)$ (Theorem 2), and separated $2d \in \{2,4\}$ from $2d=6$ while stating $d$ is a positive integer (Theorem 3).
- Updated the `multi_quadratic_kl_theorems.lean` comment header from 12 to 13 theorems (matching `grep -c '^theorem '`, Table 1, and `RUN_RECORD.md`) and updated the cross-reference to Theorems 1--3 and Propositions 1--2 (Lean CLI not installed in this build environment, so Lean re-execution is unverified here).
- Narrowed Open Question (d) by adding the self-contained proof that $\ord_0(f|_Q) \le 8$ holds for $m=2$ in $\R^3$ even without LICQ, leaving general $m \ge 3$ open.
- Cleaned `pdfkeywords` to topical keywords only, merged the duplicate archive DOI lines in `README.md`, merged the duplicate `Release build` sections in `RUN_RECORD.md`, updated the header to December 25, 2026 / Version 1.0.4 (concept DOI `10.5281/zenodo.25579588`, previous v1.0.3 `10.5281/zenodo.25624804`), and refreshed `SHA256SUMS`.

