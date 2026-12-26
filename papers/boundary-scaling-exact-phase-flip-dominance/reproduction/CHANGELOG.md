# Changelog

## 1.0.0 (2026-12-17)
- Added `\section{Open questions}` before the bibliography (`paper/main.tex`).
- Clarified in Table 1's caption that the `Speedup` column is the integer floor of the exact unrounded rational ratio $U_\star^- / U_{\mathrm{deph}}^+$.
- Removed `-rc2` draft tag from Reference `[1]` and added `pdflatex` engine and page-count details to `RUN_RECORD.md`.

## 1.0.0 (2026-12-15)
- Proved non-asymptotic two-sided bounds on $U_{\mathrm{deph}}(\gamma, q)$, exact linear scaling of $U_{\max}^{\mathrm{GAD}}$, and the $(1-\gamma)^{3/2}$ crossover separating $\Theta(1/\Delta_{\mathrm{EB}})$ dominance from $\gamma \to 1^-$ reversal.
- Added exact rational interval verifier `evidence/verify.py` (9/9 checks passing, AST 7-metric all zero, dual-mode `-I -B` / `-I -B -O` invariant).
