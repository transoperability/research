# Changelog

## 1.0.1 (December 25, 2026)

- Clarified the physical scope of Theorem 3: $\beta_L^*(d) = 4d/(1-d^2)$ is the curvature-cancellation (stability-boundary) threshold of the zero-circulating-current stationary point, not an achievable zero contrast; beyond $\beta_L^*$, the physical contrast reopens through the circulating-current minima of Giazotto Eq. (56).
- Aligned all equation references to arXiv:2612.33485v1 numbering: main text (1)–(32), Appendix A Eqs. (33)–(34), Appendix F Eqs. (54)–(57); replaced PDF page numbers with section references.
- Added the factored closed form for $d_{\mathrm{eff}}(d,\beta_L,\delta)$ and denominator positivity $4(1+d\delta)^2/(1-d^2) > 0$ at $\beta_L = \beta_L^*(d)$.
- Added the exact Rayleigh–Jeans spectral-weight integrals $\int_0^\infty \tau_1\,du = 2\pi/(k(2+k))$ and $\int_0^\infty \tau_2\,du = \pi/(k(1+k))$ deriving $R_1, R_2$ in Theorem 4(iv), noting they are flat-kernel ratios rather than finite-temperature thermal contrast.
- Expanded Theorem 1's proof with the explicit Glasser form $\phi(\omega)$ and $C_0 \to 0^+$ divergence note; added numerical Darboux values $F_{\mathrm{on}}(W) \approx 0.047530$, $F_{\mathrm{off}}(W) \approx 0.038258$, $dF_{\mathrm{on}}/F_{\mathrm{off}} \approx 1.0063$ in the Remark after Proposition 2.
- Updated cover metadata (removed draft DOI wording, added `www.transoperability.org`, topical `pdfkeywords`, `pdfauthor`, `T1`/`lmodern` fonts), clarified `--mutate 5` as an undeclared-ID guard, completed author name `Francesco Giazotto`, and added Open Question (3) for circulating-current closed forms.

## 1.0.0 (December 23, 2026)

- Initial release packaging exact circuit identities, finite-capacitance susceptance decomposition, cumulative-dominance boundary witness, all-order linearised-junction asymmetric dc-SQUID laws, and complementary shunt transmission bounds building on F. Giazotto, arXiv:2612.33485v1.
- Explicitly distinguishes the OFF-state conductance ratio $\rho_{\mathrm{off}} = L_{J0}/L_{\mathrm{off}}$ (extreme-arm split ratio $111/91$ at $d = 1/10$, $\beta_L = 1/5$) from the effective contrast $d_{\mathrm{eff}} = L_{\mathrm{on}}/L_{\mathrm{off}}$ (extreme-arm split ratio $109/91$, with $L_{\mathrm{on}}/L_{J0} = 44099/41980$ at $\delta = 0$).
- Ships read-only exact rational verifier `evidence/verify_giazotto_heat_switch.py` (17/17 checks) and Lean 4.35 check file `evidence/GiazottoHeatSwitch.lean`.
