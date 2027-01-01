# Changelog

## 1.0.0
- Initial version analyzing dimension-collapsed tangent lifting ($m(6,q) = 15 q^2(q+1)$ for odd primes $q \ge 7$), the sharpened $Q_0(r) \le 3r^5$ threshold for `Lemma 3.3` ($r \ge 5$), Bertrand prime window $[Q_0(r), 2Q_0(r)] \subset [1.244 r^5, 6r^5]$, deterministic translation-free witness verification ($q_{\min}(5) = 19$), and the characteristic-2 collapse ($\lambda^2 + \lambda + 1 = 0$) with $\mathbb{F}_{16}$ witness.
- Explicitly noted that $r = 3$ (`Corollary 1.5`, $1.69$) does not improve, and separated deterministic checks from external CP-SAT solver-certified results ($q_{\min}(6) = 29$, $r_{\max}$ non-monotonicity, and 1D odd-prime maxima for $q \le 97$).
- Bundled sanitized pure-integer Python 3 verifier, ISO C99 companion verifier, and Lean 4.35.0 certificate source.
- Post-release review update: added full random-selection Proof of (3) for Theorem 1(3) and probabilistic deletion proof for Theorem 2; corrected the definition of translation-free in Theorem 4; dropped the undefined D_new column from Table 1; replaced raw LaTeX labels with arXiv:2612.50041v1 numbering; and updated Section 6 Open Questions (noting Remark 2.9 and solver-free q_min(6)=29 as already known).

- Post-release review update (Theorem 3): defined `ex_L^(r)(n,{T,W})` and `epsilon_r^new = (log_q(q^4+q^2-1)-4)/(6+90q^2(q+1))` explicitly in Theorem 3 and added its complete proof from Bertrand's postulate, Theorems 1(3) and 2, and Construction 2.2 / Lemmas 2.3, 2.5, 3.5 / Proposition 3.6 of arXiv:2612.50041v1.
- Formatting: placed the verbatim `Use of AI tools.` paragraph as the last unnumbered paragraph before References.
