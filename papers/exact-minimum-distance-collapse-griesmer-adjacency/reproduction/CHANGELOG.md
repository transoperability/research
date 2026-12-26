# Changelog

## 1.0.3 — 2026-12-25
- Post-release review repair (supersedes v1.0.2, DOI `10.5281/zenodo.25601853`; Concept DOI `10.5281/zenodo.25308929`):
  - **CRITICAL (Attribution scope):** Distinguished Bhatnagar, Chakraborty, and Kumar (`arXiv:2405.06621`, streaming codes with sliding-window delay constraints) from the binary block-code analogue studied here, and linked `\cite{tot_baseline}` in the Introduction.
  - **CRITICAL (Open Questions):** Narrowed the even-`t` post-plateau slot `r = r_0 + 1` to `t = 4` (`k >= 4`) and `t = 6` (`k >= 5`), proving `n_max^(t)(r_0 + 1) = r_0 + 2` for all even `t >= 8` via the Griesmer estimate of Theorem 3 and `alpha(C_n) = floor(n/2)`. Added a Table 1 note reflecting this closure.
  - **Verifier:** Replaced the synthetic boolean flip in `--negative 1` with a genuine false-claim rejection check and noted `k = 2..6` sampling in the plateau loop comment.
  - **Metadata & clarity:** Added required `authors` entries to `CITATION.cff` references, corrected the v1.0.2 changelog reference from Remark 5 to Remark 6, fixed wrapped ceiling notation in `README.md`, added the linear-functional `GL(4,2)` map and odd-weight parity remark in Theorem 3, added Definition 1 recovery equivalence, added `.org` alongside `.com` on page 1, and trimmed keywords to math and project terms.

## 1.0.2 — 2026-12-24
- Post-release review repair (supersedes v1.0.1, DOI `10.5281/zenodo.25547702`; Concept DOI `10.5281/zenodo.25308929`):
  - **CRITICAL (Concept DOI):** Corrected Concept DOI to `10.5281/zenodo.25308929` across `paper/main.tex`, `README.md`, `RUN_RECORD.md`, and `CITATION.cff`, explicitly distinguishing the $t=2$ baseline Concept DOI `10.5281/zenodo.24880932`.
  - **CRITICAL (Attribution):** Added Bhatnagar, Chakraborty, and Kumar (`arXiv:2405.06621`) to the introduction and bibliography; clarified the unpublished status (no public DOI) of the $t=3$ companion technical note and marked Remark 6 conditional on it.
  - **CRITICAL (Verifier):** Eliminated both `SyntaxWarning` escape warnings (empty stderr under `-W error`), replaced draft comments with clean `GL(4,2)` reduction reasoning, added programmatic verification that all `120` 7-caps in `F_2^4 \ {0}` lie in at least one of the `15` hyperplane-complement 8-caps, added unequal-block `[n, 2, t+3]` witness checks (`t=1..10`), and added `--negative 1` and `--negative 2` negative controls plus unknown-flag rejection. Narrowed the Abstract verification claim to match exactly what the script executes.
  - **Domain & scope:** Explicitly stated the trivial code ($k=0$, $n=r$) convention for $n_{\max}^{(t)}(r)$, widened Definition 1 and Theorem 2 to $n \ge 2$, and scoped the Abstract's exactness claim to $r \le t+1+\lceil t/2\rceil$.
  - **Structure & polish:** Promoted the unequal-block construction to Theorem 5, added MacWilliams & Sloane (1977) reference, fixed the duplicate URL in the author block to `.com` / `.org`, added the $r_{\mathrm{esc}}$ column to Table 1, added Open Questions, and moved affiliation tags after topic keywords.

## 1.0.1 — 2026-12-23
- Post-release review repair (supersedes v1.0.0, DOI `10.5281/zenodo.25308930`):
  - Corrected the Abstract third result: replaced the false adjacency claim that the equal-block $[3m, 2, 2m]$ Plotkin code starts immediately beyond the plateau for all $t$ with the exact $[n, 2, t+3]$ bound at $r = t+1+\lceil (t+3)/2\rceil$ (one step above $r_0$ for odd $t$, two steps above $r_0$ for even $t$), keeping $[3m, 2, 2m]$ at $r = 3m - 2$ as an equal-block family.
  - Added the explicit unequal-block construction to Section 4: with $d = t+3$, repeat the three nonzero columns of $\mathbb{F}_2^2$ exactly $\lceil d/2\rceil$, $\lfloor d/2\rfloor$, and $\lceil d/2\rceil$ times to obtain weights $d$, $2\lceil d/2\rceil$, and $d$ (all $\ge t+3$).
  - Added Acknowledgments paragraph and standardized the Use of AI tools statement.
  - `verification/verify.py`, Theorems 2–4, Remark 5, and Table 1 remain unchanged.

## 1.0.0 — 2026-12-16
- Generalized $t=2$ and $t=3$ circular mixed-erasure bounds to arbitrary $t \ge 1$ further erasures.
- Proved universal $d_{\min} \ge t+2$ collapse and $n_{\max}^{(t)}(r) = r$ barrier for $1 \le r \le t+1$.
- Proved universal Griesmer--adjacency plateau $n_{\max}^{(t)}(r) = r+1$ for $t+2 \le r \le t+1+\lceil t/2 \rceil$.
- Proved post-plateau escape via $[3m, 2, 2m]$ Plotkin codes ($m = \lceil (t+3)/2 \rceil$).
- Added pure-integer AST 7-Zero verifier (`verification/verify.py`) and compiled deterministic 3-pass PDF.
