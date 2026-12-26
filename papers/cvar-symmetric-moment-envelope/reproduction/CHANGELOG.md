# Changelog

## 1.0.0
- Proved Lemma 1: exact reduction of symmetric bounded-support CVaR to half-range radius $Z = |X| \in [0, 1/2]$.
- Proved Theorem 2: exact four-regime symmetric upper CVaR envelope split at $2\sigma^2 \le 1/2 \le 1-2\sigma^2$ with explicit three- and four-point symmetric witnesses.
- Proved Theorem 3: exact three-regime symmetric lower CVaR envelope split at $\sigma \le 1-\sigma$ with explicit two- and three-point symmetric witnesses.
- Proved Corollary 4: Bernoulli collapse at $\sigma^2 = 1/4$ and strict improvement over asymmetric envelopes for $\sigma < 1/2$.
- Added pure-integer `Fraction` verifier `verification/verify_release.py` (`sym_upper=7`, `sym_lower=7`, `pos_ctrl=10`, `neg_ctrl=3`).
