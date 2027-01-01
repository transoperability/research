# Changelog


## Version 1.0.0 (January 2, 2027, revision 4)
- Applied correction from post-release review in Section 3 (proof of Theorem 3):
  - Replaced the global uniqueness claim for the relaxed LP optimum with existence of an optimal dual-supported distribution $D^*$ from Proposition 15 of `[AKR2026]` (noting non-uniqueness at even $n$, even $\nu$, such as $(n,\nu)=(4,2)$), and added a self-contained uniqueness proof for odd $n$, $\nu=1$ via $f(j)=(j-s)(j-s-1)$.
  - Stated $D_0=1$, $D_1=0$, and $D_2=0$ explicitly before the dual bound $\sum_i D_i \le 2^n/(n+3)$.

## 1.0.0 (January 1, 2027)
- Initial release addressing Open Problems 1 and 2 of Abiad, Krotov, and Reijnders (arXiv:2612.49172v1):
  - Theorem 1: Single-eigenspace rigidity (delta < q/2) for even q >= 4, plus diagonal n = 2 construction and even prime-power twice-repeated Simplex dual family.
  - Theorem 2 (q = 2 only): Complete binary odd-multiplicity dichotomy (Family I: n = 2^k, mu = 1; Family II: n = 2^k - 2, mu = n - 1).
  - Theorem 3 (q = 2 only): Complete binary full-vs-relaxed Delsarte LP dichotomy (equality iff not (n = 4k + 1, n >= 5)). Following post-release review, the Case 3 proof gives the complete all-k dual upper bound and explicit primal attainment construction establishing opt(Full LP) = 2^n / (n + 3) for every k >= 1.
  - Theorem 4: Non-binary antipodal positivity D*_n >= 0 for all q >= 3, n >= 3, and nu in the sharp range (equality solely at (3, 4, 1)), with 232 tested triples (q in {3..6}, n in {2..12}).
- Following post-release review, corrected the cited parameter definition in Section 1 to eta = a + r(q - r) = (r + 1)(q - r - 1), narrowed the abstract's divisibility wording to match what is proved, and replaced broad quantifier labels with explicit parameter ranges.
- Compiled PDF (6 pp. A4, zero LaTeX errors, zero undefined references, zero overfull boxes).
- Deterministic pure-integer companion verifier (sys only, byte-identical under -I -B and -I -B -O, negative controls 1..4 exit 1, invalid args exit 2).
