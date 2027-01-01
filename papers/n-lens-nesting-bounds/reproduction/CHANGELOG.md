# Changelog

## 1.0.1 (1 January 2027)
- Defined admissible signed nesting trees directly via the pole--zero budget inequalities (1)--(2) and added a general-$N$ argument-principle / maximum-modulus proof sketch in Section 1.
- Clarified the census definition as enclosed finite zeros $Z_{\mathrm{enc}} \le 2N-2$ (remaining zeros directly in the unbounded root region) and added the exact-equality comparison sequence ($1, 3, 13, 59, 252$) to Theorem 2 and Table 1.
- Replaced the flawed $d_{\mathrm{pole}}=N-2$ sharpness remark in Theorem 2's proof with an explicit extremal chain for $N \ge 3$ (and noted $N=2$ trivially), noted the $N=2$ vacuity in Part (b), and fixed the missing closing parenthesis in Table 1's $N=5$ witness.
- Added an explicit remark distinguishing admissibility (budget condition) from actual lens realizability ($N=2$: 6 vs. 3; $N=3$: 24 vs. 9--11).
- Added foundational references (Schneider & Weiss 1986; Erdl & Schneider 1993; Danek & Heyrovsky 2015 ApJ 806, 63), standardized the `Use of AI tools.` disclosure, narrowed Appendix A's verifier description to match executed checks, and updated `verification/verify_release.py` to check $Z_{\mathrm{enc}}=2N-2$, verify Table 1 witnesses, and reject unknown CLI arguments with exit code `2`.

## 1.0.0 (21 December 2026)
- Initial release proving general $N$-body nesting bounds (Theorem 1), sharpness constructions, and exact admissible signed nesting tree census for $N=1,\dots,5$ (Theorem 2).
