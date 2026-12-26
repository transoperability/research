# Changelog

## 1.0.3 (2026-12-25)

- **Pre-flight release-name gate fix:** Replaced an internal abbreviation for negative-control checks in the v1.0.2 changelog line with plain-English prose.
- **Version bump:** Updated package folder, `paper/main.tex`, `CITATION.cff`, `README.md`, `CHANGELOG.md`, and `SHA256SUMS` to `1.0.3`.
- **Unchanged:** All mathematical proofs, body text, and `verification/verify_bimodal_minimax.py` (SHA-256 `6feb417eaca7c5bd0df1ac736ae7ee60552d8d38b0f42dfb60fd411834c20c60`) are unchanged from v1.0.2.

## 1.0.2 (2026-12-25)

Revisions addressing post-release review of v1.0.1 (`doi:10.5281/zenodo.25615122`; Concept DOI `doi:10.5281/zenodo.25289155`):

- **Required 1 (§1 regularity & known constants):** Added `C^1` neighborhood assumption on `I x (J_1 u J_2)`, `L_x, L_y > 0`, explicit separation of known (`J_1, J_2, L_x, L_y`) vs unknown (`z`, separation constants) parameters, continuity of `b_r`, and envelope identity `G_r'(x) = d_x f(x, b_r(x))`.
- **Required 2 (Theorem 2 hypothesis & proof):** Qualified endpoint hypothesis to a single active branch at each endpoint with `G' < 0` (left) and `G' > 0` (right). Completed the proof step showing certificate triggering inequalities and why finite `Z_all` forces the nested limit point `x_*` to be a local minimizer of `G`.
- **Required 3 (Query bound constants):** Explicitly displayed parameter dependence `O_{z,c_0,c_1,p_0,p_1,L_x,L_y,|I|,|J|}(log^2(1/eps) log log(1/eps))` including exponential-in-`z` separation round `s_0 = 2^{m_0-1}` (`m_0 = 2^{ceil(log_2(z+2))} - 1`), and active probe count `O(log(s_0 + k))`.
- **Required 4 (Open Questions flat crossing):** Corrected flat-crossing example from adding `h(x)` to adding `h(x)y`, so `|G_1 - G_2| ~ 2|h(x)|` is exponentially flat rather than identically zero.
- **Required 5 (Recent related work):** Cited Hu–Simchi-Levi (`arXiv:2611.38362`, CA-GDA) and Chen–Cui–Kim–Tang (`arXiv:2612.22308`, gradient integration over connected domains), explaining why Theorem 1(a) on disconnected `I x (J_1 u J_2)` does not contradict Chen et al.
- **Recommended 2–5:** Replaced `"Baseline v1.0.1"` with `"The unimodal baseline"` in Abstract; tightened Theorem 1(b) neighborhood statement; updated bibliography with ICML 2020 / PMLR 119 (Jin et al.), COLT 2023 (Chae et al.), and unimodal baseline entry (`doi:10.5281/zenodo.24979331`); added verifier scope disclosure in Section 4.
- **Metadata hygiene:** Added `https://www.transoperability.org/` alongside `.com` on Page 1; cleaned `pdfkeywords` and `Keywords:`; set `CITATION.cff` `version: "1.0.2"` and placeholder `doi: "10.5281/zenodo.25626210"`.
- **Unchanged:** `verification/verify_bimodal_minimax.py` remains byte-identical to v1.0.1 (SHA-256 `6feb417eaca7c5bd0df1ac736ae7ee60552d8d38b0f42dfb60fd411834c20c60`) and was re-verified in dual-mode (`-I -B` and `-I -B -O`). Strengthening negative-control checks and adding a `z=3` instance (Recommended 1) are deferred to a future verifier pass.

## 1.0.1 (2026-12-23)

Applied three corrections from post-release review:

- **Theorem 2, item 1:** Clarified that each stage preserves a local minimizer $x_*$ of the envelope $G$. When $G = G_r$ near $x_*$, $(x_*, b_r(x_*))$ is a local minimax point; at a transversal crossing, $0 \in \mathrm{conv}\{G_1'(x_*), G_2'(x_*)\}$, but neither $(x_*, b_r(x_*))$ is a local minimax point because $\partial_x f(x_*, b_r(x_*)) = G_r'(x_*) \neq 0$.
- **Proof of Theorem 2:** Separated the single-active-branch case (local minimax point) from the two-active-branch crossing case (minimizer of $\max\{G_1, G_2\}$ with $0 \in \mathrm{conv}\{G_1'(x_*), G_2'(x_*)\}$).
- **Abstract:** Updated the convergence statement to match Theorem 2 item 1 and stated the polynomial separation hypotheses explicitly for the $O(\log^2(1/\epsilon)\log\log(1/\epsilon))$ query bound.
- **Formatting and metadata:** Updated page-1 author links, labelled previous version DOI explicitly (`previous version v1.0.0: doi:10.5281/zenodo.25289156`), added the four-part Open Questions section, and standardized Acknowledgments and AI-tool disclosures.
- **Unchanged:** `verification/verify_bimodal_minimax.py` is byte-identical to v1.0.0.
