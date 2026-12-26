# Changelog

## 1.0.2 — 2026-12-15
- Added Section 5 (Theorems 4–5 and Proposition 1):
  - Proved the column-factorization formula $N(S) = \prod_{v\in A} |\mathcal{T}_v|$ for labeled frameworks satisfying $S \subseteq \mathrm{stb}(F)$, and proved that Condition (A) is both necessary and sufficient for a pairwise co-occurring subset to be forced into every stable superset realization.
  - Proved that the minimum stable completion surplus of $S_n$ is exactly $\Delta_{\mathrm{stb}}(S_n) = 1$ for every $n \ge 10$, with lower bound forced by $M = \{1,5,6\}$ and matching upper bound attained by the canonical symmetric framework $H_{S_n}$ ($\mathrm{stb}(H_{S_n}) = S_n \cup \{M\}$).
  - Computed the exact labeled superset-realizer count $N(S_{10}) = 14\cdot 8\cdot 3\cdot 6\cdot 68\cdot 6\cdot 6\cdot 12\cdot 44\cdot 68 = 177{,}192{,}271{,}872$ (while exact realizers number $0$), gave an explicit $10$-extension superset realizer obtained by deleting $0 \leftrightarrow 2$ from $H_{S_{10}}$, derived the closed-form formula for $N(S_n)$ at all $n \ge 10$, and recorded the corresponding results for $S'_{10}$ ($N(S'_{10}) = 4{,}292{,}352{,}000$, $\Delta_{\mathrm{stb}}(S'_{10}) = 1$).
- Added Figure 1 in Section 2 illustrating pairwise co-occurrence forcing of $M = \{1,5,6\}$.
- Added `verification/verify_stable_completion_and_counts.py` (pure Python 3 stdlib, exact integer arithmetic) and updated `verification/verify_compact_af_sec62_inf.py` with unpacked-root relative path fallback and clean summary labels.
- Preserved `proof_files/CompactAFBeyond.lean`, `proof_files/CompactAFSec62Inf.lean`, `raw/n10_nostb.lrat.xz`, `raw/n10_k2_nostb.lrat.xz`, and `witnesses/sec62_inf_witnesses.json` byte-identical to version 1.0.1; explicitly distinguished baseline Lean 4 coverage (Theorems 1–3 only) from Section 5's analytic and Python-verified results.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-03
- First public release.
