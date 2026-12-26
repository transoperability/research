# Changelog

## 1.0.0 (2026-12-16)
- Repaired Lemma 1 (Regime 1, $S \cap \{u_1, u_2\} = \emptyset$, $u_0 \in S$): replaced the false intermediate bound $u_S(u_0) \le N$ when $\deg_S(u_0) = 1$ with the exact case analysis over $\deg_S(u_0) \in \{0, 1\}$ and $s \le 3$, $s = 4$ ($S = \{u_0, v_0, v_1, v_{q-1}\}$, where $u_S(v_0) = (3N-3)/2 < 2N-1$), and $s \ge 5$.
- Repaired Proposition 1: replaced the $P_r \subset C_q$ ($4 \le q \le 8$) comparison against $(5N-4)/3$ with the exact endpoint bound $u_{P_r} \le (3N-1)/2 < 2N-q+3$ (and refined the $3 \le k \le 5$ / $k = 6$ threshold for $r = 1, 2$ to $N \ge 6$ / $N \ge 10$).
- Extended `verification/verify_barbell_cycles_avg_eq.py` algebraic checks to `220` exact rational checks covering both repaired inequalities.

## 1.0.0-rc1 (2026-12-15)
- Proved Theorem 1: every two-cycle barbell graph $C_p - C_q$ ($3 \le p \le q$) admits a nonempty strict core under average equal treatment (`avg-EQ`).
- Proved Lemma 1 (sealing of $B_{\mathrm{paw}}$ for $p=3, q \ge 5$ and $V(C_4)$ for $p=4, q \ge 4$), Lemma 2 (sealing of $B_0 = K_{1,3}$ for $p,q \ge 5$), and Proposition 1 (path-block and rotated cycle-block stability).
- Added standalone pure-integer/`Fraction` verifier `verification/verify_barbell_cycles_avg_eq.py` passing AST 7-ZERO and dual-mode determinism (`exhaustive=25 canonical_3_to_16=105 alg_checks=136 negative_controls=2/2`).
