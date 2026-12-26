# Changelog

## Version 1.0.0 (2026-12-25)
- Initial release integrating the universal top-residue stability theorem ($r = b - 1$, $b \ge 4$, $q \ge 5\lceil\log_2 b\rceil + 5$ and exact table for $b = 3,\dots,12$) with the even-$b$ $C_{b-1}$ rotation pairing and full $b = 4$ $C_2$ subcases 2(i)–2(iii) lowering the method threshold at $b = 4, r = 3$ to $q_0(4) = 6$ ($k = 27$).
- Includes exact base values ($c_3(6) = 5/6$, $c_2(6) = 1/3146$, $c_3(7) = 56/165$, $c_3(8) = 84/605$) and polynomial decrease certificate under $q \mapsto q + 3$ for all $q \ge 6$.
- Documents small-$k$ values $m_3(5) = 4 > N_3(5) = 3$ and $m_4(7) = 24 > N_4(7) = 15$.
- Explicitly notes that the bundled Lean 4 files formalize arithmetic lemmas only.
