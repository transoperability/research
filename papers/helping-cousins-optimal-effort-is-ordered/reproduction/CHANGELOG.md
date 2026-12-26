# Changelog

## 1.0.1 (2026-12-22)
- Post-release review revision of `doi:10.5281/zenodo.25522545`.
- Corrected Section 5, Open Question 4 ("Start here"): replaced the $X=\{0,1,2\}$ minimality claim with a smallest discrete test case $X=\{0,1\}$ ($
ho_1 < \rho_2$, $F(x)=x$), and replaced the inaccurate marginal-cost jump statement with the exact two-point reversal criterion $\rho_1/8 + \Delta_{\rho_1} \ge 0 \ge \rho_2/8 + \Delta_{\rho_2}$ and the counterexample $G_{\rho_1}(x)=-x$, $G_{\rho_2}(x)=-2x$ giving $M(\rho_1)=M(\rho_2)=\{0\}$.
- Added exact rational check #6 in `verify_cousin_effort.py` covering the two-point criterion across $2{,}916$ discrete cases and the counterexample.

## 1.0.0-rc1 (2026-12-22)
- Initial release candidate.
- Formalized the global, boundary-inclusive weak ordering of maximizers for $W_\rho(x) = \rho F(x)/8 + G(x)$ as an application of monotone comparative statics (Topkis 1978; Milgrom and Shannon 1994), crediting Jeon and Buss (2007, Appendix A) and Hamilton (1964).
- Added supporting-interval convexity proof, smooth quadratic and boundary-saturation examples, a weakly increasing $F$ counterexample, exact rational verifier `verify_cousin_effort.py`, and the four-part Open Question section.
