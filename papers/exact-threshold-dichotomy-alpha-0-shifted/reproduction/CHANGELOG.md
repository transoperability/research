# Changelog

## 1.0.1 — 21 December 2026
- Repaired the Lemma 4 proof derivation of `c'(m)` following post-release review: replaced the premature `F_theta ~ 2m*theta` approximation with the exact algebraic identity `c'(m) = -(theta^2 D + 2 q B)/(2 - D)` where `B = (1 + u) ln(1 - theta) + theta` and `D = (m + 1) q / (1 - theta)`, yielding `c'(m) = (q/2)(1 + O(m^{-1/2})) ~ (e^{-1/2}/2) exp(-sqrt(m))` with the differentiation line retained as a consistency check. The statement of Lemma 4, Table 1, Theorem 5, and Corollary 6 are unchanged.
- Minor clarifications: tightened non-circular phrasing in Lemma 2 proof; noted that the final `< 1` bound in Section 3 is enforced by `m*b^2 < 1` and that the `2/2` degree-6 Taylor checks are illustrative; clarified in Remark 7 that for `g(m) = (1 + alpha m^{-r}) c(m)` with small `r > 0`, the monotone set need not be `(-infty, 0]` even though the supremum threshold remains `alpha* = 0`.
- Fixed `README.md` checksum filename reference (`SHA256SUMS`).

## 1.0.0 — 21 December 2026
- Initial complete release proving the exact threshold dichotomy alpha* = 0 for d_alpha(m) = (m + alpha)(theta_m*)^2.
- Added exact critical derivative identity lemma, exact leading asymptotic A(m) ~ (e^{-1/2}/2) m^2 exp(-sqrt(m)), and pure-stdlib exact rational verification script.
- Added quantitative transition table, 300 DPI two-panel Figure 1, and open questions.
