# Changelog

## 1.0.1 (25 December 2026)

- **Conditional ceiling downgrade:** Restated the $N \ge 3$ Wallis result across the title, abstract, Sections 4–5 (Theorem to Proposition), verifier docstring, README, and CHANGELOG as a *conditional* arithmetic ceiling: if a linear-odd-part construction obeys $R_N[\phi] \le [(N-1)d M_1(d)^2]^{-1}$ for a precisely defined ratio $R_N[\phi]$, that route cannot reach $C_1$ for $N \ge 3$; the antecedent itself is not proved here.
- **Constant distinction & bibliography:** Added an Introduction paragraph distinguishing the indirect Coulomb constant $C_{\mathrm{LO}}$ from the exchange-only constant $C_*$, and added four verified references (Chan–Handy 1999, Lewin–Lieb–Seiringer 2022, Li PRA 2026, Perdew–Sun 2022).
- **Attributions & cover page:** Corrected Ye Li's code repository citation from `[42]` to `[1]`, added the contribution boundary noting that $t_0 = 5/4$ and the two-line reduction are already stated in Supplement SII.2 of `arXiv:2612.19596v2`, removed the stray draft-text remnant from `\date`, added `www.transoperability.org` alongside `www.transoperability.com`, and unified `pdfkeywords` with the topical body keywords.
- **Proof clarity & verifier hygiene:** Cited the classical Wallis product for $a_d > 2/\pi$ in Section 5 and verifier comments; defined $\psi(r)$ with a one-line completeness proof for the $SU(N)$ Fierz identity; expanded the undefined $C_*^{(2)}$ notation and noted the sharpness of the $g_2$ margin ($1/100$ vs. true gap $\approx 0.01059$ at $t = 5/4$); added strict unknown-flag rejection to `evidence/verify_lieb_oxford_scalar.py`.

## 1.0.0 (23 December 2026)

- Initial release providing an exact-rational reproduction of Ye Li's two-electron Lieb–Oxford scalar simplex inequality (`arXiv:2612.19596v2`, Supplement Eqs. (S54)–(S58)) via the algebraic inflection identity at $t_0 = 5/4$ and pure-rational linear envelopes over dyadic bins.
- Added exact $\mathbb{Q}[i]$ checks of the $SU(N)$ Bloch–Fierz identity for $N = 2, 3, 4$, balanced-point prefactor scaling $M_{\mathrm{bal}}(N,1)^3 = 2(N-1)^3/N$, and Wallis-sequence ceiling calculations for $N = 2,\dots,10$.
- Included deterministic read-only verifier `evidence/verify_lieb_oxford_scalar.py` with dual-mode check, negative check, and four mutation checks.
