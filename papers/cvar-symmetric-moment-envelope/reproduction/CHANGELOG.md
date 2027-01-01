# Changelog

## 1.0.1 (2027-01-01)
- Added formal proof of Corollary 4 with explicit asymmetric bounded-support envelopes and strict-improvement ratios.
- Handled the $\beta = 1/2$ ($\sigma^2 = 1/4$) Bernoulli witness in Theorem 2 Regime 1 and clarified per-atom mass wording ("each") in Regimes 1–3.
- Added the formal CVaR definition, literature comparison, and bibliography entries for Li–Shao–Wang–Yang (2017) and Bernard–Kazzi–Vanduffel (2025).
- Refined Lemma 1 quantile equalities to hold almost everywhere, added the explicit $\alpha = 0$ argument and expanded direct-evaluation witness derivations in Theorem 3, and tightened the abstract wording.
- Updated `verification/verify_release.py` to reject unknown CLI arguments with exit code 2, explicitly branch $\beta = 1/2$ in `sym_upper_witness`, verify Bernoulli witness symmetry, and test `check_symmetric_law` rejection on the asymmetric two-point lower witness $Y_+^\star = \{(3/8, 4/5), (1, 1/5)\}$.
- Removed release-internal wording and page-1 own-DOI line; updated metadata to `1.0.1` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.0
- Proved Lemma 1: exact reduction of symmetric bounded-support CVaR to half-range radius $Z = |X| \in [0, 1/2]$.
- Proved Theorem 2: exact four-regime symmetric upper CVaR envelope split at $2\sigma^2 \le 1/2 \le 1-2\sigma^2$ with explicit three- and four-point symmetric witnesses.
- Proved Theorem 3: exact three-regime symmetric lower CVaR envelope split at $\sigma \le 1-\sigma$ with explicit two- and three-point symmetric witnesses.
- Proved Corollary 4: Bernoulli collapse at $\sigma^2 = 1/4$ and strict improvement over asymmetric envelopes for $\sigma < 1/2$.
- Added pure-integer `Fraction` verifier `verification/verify_release.py` (`sym_upper=7`, `sym_lower=7`, `pos_ctrl=10`, `neg_ctrl=3`).
