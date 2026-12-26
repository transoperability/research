# Changelog

## 1.0.1 (2026-12-21)

Corrections from post-release review:
- **Theorem 2 and Abstract (ii):** Restricted Theorem 2 and Abstract (ii) to symmetric unimodal densities $F$ (without log-concavity) and split the proof exhaustively by $F(a/2)$:
  - Case I ($F(a/2) \ge 1/3$): retained Player 2's deviation to $y = -a - \varepsilon$ and added the omitted single-entrant subgame (Player 3 enters alone, Player 4 stays out) with exact first-order bounds and unimodal monotonicity.
  - Case II ($F(a/2) < 1/3$): replaced the deviation with Player 3 entering directly at $x_3 = 0$ and proved no Player 4 reply ties or wins using $F(a) > 1/4$ and unimodality. Noted that Case II for arbitrary multimodal symmetric $F$ remains open.
- **Theorem 3 proof, case 3:** Fixed the reversed ordering inequality to $a \le q_{1/4} \le x_3 < 0 < -x_3 = x_4 \le q_{3/4} \le -a$ and stated why $u + q_{3/4} \in (-q_{3/4}, q_{3/4})$.
- **Theorem 3 proof, opening and case 2:** Explicitly excluded the degenerate coinciding profile $(m,m,\mathrm{out},\mathrm{out})$ and verified that no Player 4 reply defeats Player 3's median deviation under symmetric unimodal $F$.
- **Sections:** Added standalone Acknowledgments section before AI Disclosure.
- Unchanged: Lemma 1, Theorem 4, all 15 Lean 4 theorems, and all 1,313 exact rational Python checks.

## 1.0.0 (2026-12-18)

Initial release.
