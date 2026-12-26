# Changelog

## 1.0.2 — 2026-12-15
- Released as 1.0.2: version 1.0.1 was already published (10.5281/zenodo.25252445); this is candidate 1.0.1-rc3 under the next version number.
- Replaced internal shorthand check labels and codenames in `verification/component-bounds/verify_v14_never_middle_components.py`, `verification/weighted-quotient/verify_v14_weighted_quotient.py`, and `verification/verify_nine_slack.py` with plain descriptive check names while preserving every existing verification check, positive/negative control, and AST self-audit.
- Synchronized `RUN_RECORD.md`, subdirectory `SHA256SUMS`, root `SHA256SUMS`, `CITATION.cff`, `README.md`, and `paper/main.tex` / `paper/main.pdf` to Version 1.0.1.

## 1.0.1 — 2026-12-13
- Added Statement 5 proving the nine-alternative clique-slack lower bound $\Delta_9(D) \ge 10 + 10 b_0 + 6 b_1 + 3 b_2 + 10 e_0 + 6 e_1 + 3 e_2 + e_3 \ge 10 + 10 b_0 + 6 b_1 + 3 b_2 + e$ and the logarithmic bound $\Delta_9(D) \ge 10 + 3 \lceil \log_2 N \rceil$ (forcing $\Delta_9(D) \ge 37$ for $N \ge 493$), using notation $\Delta_9(D)$ distinct from the comparison-graph edge count $W$.
- Added Table 1 comparing every slack term against the exact clique-size decomposition ($\Delta_9 = 528$) of Fishburn's 488-order alternating domain, together with three nine-alternative product witnesses establishing sharpness and full term activation.
- Added standalone integer-only verifier `verification/verify_nine_slack.py` with built-in AST self-audit (zero asserts, floats, true divisions, or dynamic evaluation).
- Updated author metadata block, institutional URLs, and keyword metadata.

## 1.0.0 — 2026-12-09
- First public release (`doi:10.5281/zenodo.25000846`).
