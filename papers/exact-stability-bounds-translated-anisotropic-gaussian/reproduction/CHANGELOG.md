# Changelog

## 1.0.0 (January 1, 2027)
Post-release review delta from 1.0.0:
- Aligned Section 1, Key idea, and Section 4 with the unnumbered Discussion of `arXiv:2612.49037v1` (removed invented Open Question numbering and simplified the non-Gaussian scope statement).
- Restricted the Theorem 2(2) product cancellation identity to `c in span{1}` (in particular `c = 0` and `c = c_bary`), and added `1 <= m <= d/2` to the `Omega(m^2)` barrier statements in the Abstract, Key idea, Theorem 2(2), and Section 4.
- Clarified in the Abstract, Section 1, and Section 3 that only the exact-integer Python verifier was executed for this release, while the ISO C99 port and Lean 4 file were not compiled.
- Standardized the `Use of AI tools.` paragraph before References to the canonical two-sentence statement.
- Refreshed `README.md`, `RUN_RECORD.txt`, PDF, and `SHA256SUMS`.

## 1.0.0 — 2027-01-01
- Initial release addressing Discussion Open Questions #1 and #3 of Negrea, Terenin, and Farina (`arXiv:2612.49037v1`).
- Post-release review updates:
  - Definition (1) of $L_{\mathcal{Y},\mathcal{V},\Sigma,c}$ aligned with the source infimum-over-$\theta$ inequality of `arXiv:2612.49037v1`; removed vanishing-denominator clause.
  - Replaced "negative-correlation condition" with "normal-cone condition (NCC)" throughout; added explicit $\Sigma\succ 0$ hypothesis to Theorem 1(1).
  - Theorem 1(2): stated $\mathcal{Y}=[0,1]^2$, restricted unshifted failure ($L=+\infty$) to $\rho\in(0,1)$, removed the $(1-\rho)^{-1}$ cancellation wording, and added the complete unshifted impossibility and shifted $L^*=2$ proof.
  - Theorem 1(3): replaced the Shift-NCC proof with the complete $k\ge 1$ flip argument checking the affine endpoints $\rho=\pm 1/(d-1)$.
  - Theorem 2(1): replaced the proof with the exact midpoint $\theta(y)$ argument for $K=\min(m,d-m)$ and matching lower bound.
  - Theorem 2(2): removed the raw label and correction wording, and added the general-translation lower bound $L_{I,c}\ge m/2$ and variance decomposition over $v$.
  - Theorem 3: restated and proved exact midpoint halving for (1) equicardinal payoff-bounded rewards ($L\le 1/2$), (2) equal-side $m$-set rectangles ($L\le s\min(m,d-m)/2$), and (3) odd matchings ($L\le (1+\varepsilon m)/2$); removed the odd-matching constant claims and corresponding Table 1 row.
- Public release packaging: internal tracking labels removed from source headers and final stdout sentinel; verifier code unchanged.
