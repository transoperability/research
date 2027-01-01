# Changelog

## 1.0.0 (2027-01-01)
- Initial release giving an independent pure-Python recomputation over $\mathbb{F}_{64}$ on the $6{,}720$-state ($13{,}440$-sheet) localization graph for $14$-CNOT three-qubit synthesis patterns (arXiv:2612.49110v1).
- Post-release review update: rewrote Abstract, Key idea box, and Section 1 to credit arXiv:2612.49110v1 (Sections 3.2--3.4 and Lemmas 6--9) for the graph, recurrence, pairing formula, vanishing for $r \ge 3$, and pattern counts; corrected every reference from Proposition 2(ii)--(iii) to Proposition 4(ii)--(iii); removed the undefined affine-rectangle identity; and extended the five-step operator statement and `CHECK_4` of `verification/verify_cnot3q_mod2_obstruction.py` to all $6{,}720$ states and both middle pairs $(1,2)$ and $(0,2)$.
