# Changelog

## 1.0.0 — 2026-12-19
- Initial release proving the global linear upper bound $W_*(v) < c_0 v + c_1$ for all $v > 1$, where $c_0 = 10 + 4\sqrt{6}$ and $c_1 = -2 - \frac{7}{6}\sqrt{6}$.
- Added $(1 - t)$-cancelled nonsingular algebraic reformulation $H(\sqrt{y}, t) = 0$ valid on $[0, 1]$.
- Added tail negativity and monotonicity lemma for $f_n(t)$ ($n \ge 1$) on $[0, 1/2]$.
- Added standalone pure-rational verifier `verification/verify_global_negativity.py` (19/19 exact checks, 30,871 certified dyadic intervals, 3 negative controls).
## 1.0.0 (Revision 2 — 19 December 2026)
- Completed the full Leibniz-rule third-derivative bound for (1/6)|S_2^(3)(xi)| on [0, 1/128], adding the previously omitted xi*h_1'''(xi), xi*h_2''(xi), and xi^2*h_2'''(xi) terms for A, B, and the full chain-rule terms for C^(-p) = D_0^p w(t)^p. Updated M from 0.11155413 to 0.11241387 and asymptotic margin from 0.0005882634 to 0.0005815467 (still strictly positive on (0, 1/128]).
- Corrected the unnumbered equivalence display between eq. (4) and Lemma 2 by taking square roots on both sides before cancelling 1/[2 sqrt(1-t) sqrt(y-t)].
- Removed stray QED glyph extraction artifact at the end of Section 3.3.
- Updated verification summary to 20/20 exact checks and refreshed stdout SHA-256 to fb17628b0cf78bb862af8d528b48dbf2924e1c236859672a8dd596932b335944.

