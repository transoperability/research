# Changelog

## 1.0.4 — 2026-12-26
- PDF metadata and wording clarifications (all mathematical results, exact rational certificates, Lean formal body, and CSV data unchanged from `1.0.3`):
  - Removed non-topical `pdfkeywords` (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`) from `paper/main.tex` so only topical keywords remain.
  - Added `www.transoperability.org` alongside `www.transoperability.com` in the page-1 author block and updated version metadata to `1.0.4` (`26 December 2026`) with `v1.0.3` listed under prior published versions.
  - Omitted the own-version DOI line on page 1, in `CITATION.cff`, and in `README.md` (concept DOI and prior published version DOIs retained).
  - Clarified Section 3.3 by noting that the two-step path length upper-bounds $d_\delta(Y,Y')$ pointwise by the shortest-path property.
  - Clarified Section 3.5 wording from "contracts by at least $(1-\delta)$" / "contracts by $(1-\delta)$" to "contracts by a factor of at most $(1-\delta)$".
  - Updated `code/ast_audit.py` to reject unexpected extra arguments or flags with usage output and exit code `2`.
  - Annotated the historical `1.0.0` changelog wording on Open Question 1.

## 1.0.3 — 2026-12-25
- Coordinate-notation repair and package-surface polish (all mathematical results, exact rational certificates, Lean formal body, and CSV data unchanged from `1.0.2`):
  - Corrected interior weight neighbor coordinates in Section 3.2 from $(x_{i-1}, x_{i+1})$ to $(u_{i-1}, u_{i+1})$ in transformed coordinates and made the context definition $(ll, l, r, rr) := (u_{i-2}, u_{i-1}, u_{i+1}, u_{i+2})$ explicit in Section 3.3.
  - Added the per-child boundary coupling construction in Section 3.4, the layer-by-layer path-coupling gluing argument in Section 3.5, and the $|\Delta\Phi| \le 4$ single-flip justification in the no-shortcut lemma proof.
  - Restored the full abstract qualifier `"uniformly bounded $u$-only cyclic Lyapunov potentials"` for Fritschek and Schaefer (`arXiv:2612.34641v1`) in Section 1 and Open Questions.
  - Tightened docstrings in `code/verify_implication_linear_decay_exact.py` (Suite B boundary upper-bound wording), `lean/implication_linear_decay_proof.lean` (`thm12` docstring scope; Lean formal body unchanged and not re-run), and `code/exact_tv_grid_check.py` (IEEE-754 double precision tolerance `1e-12`).
  - Updated Section 4 introductory verification-file wording, removed non-topical `pdfkeywords` (`B2AGI`, `Transoperability`, `Theory of Transoperability`, `ToT`), set `pdfauthor={Henry Chan Jung}`, formatted Table 2 `\delta = 0.45, k = 11` as `$2.06\times 10^{-11}$`, and organized `README.md` prior-version DOI links.

## 1.0.2 — 2026-12-25
- Package-surface attribution and precision alignment (all mathematical proofs, exact rational certificates, Lean formal body, and CSV data unchanged from `1.0.1`):
  - Scoped all remaining Fritschek and Schaefer (`arXiv:2612.34641v1`) references in `README.md`, `code/verify_implication_linear_decay_exact.py`, `code/verify_implication_linear_decay_c99.c`, `code/exact_tv_grid_check.py`, `lean/implication_linear_decay_proof.lean` (header comment only; Lean proof body unchanged and not re-run), and Section 2 of the manuscript to abstract-level claims (removing unverified open-question numbering, section/equation citations, and mechanism attributions pending full-text comparison).
  - Replaced remaining `"Exact"` labels for IEEE-754 double-precision outputs in `README.md` and regenerated `figures/tv_decay_curves.pdf` with panel (a) titled `"Complete-row TV \Delta_k vs. depth (dashed: (1-2\delta)^k)"`.
  - Standardized page-1 version self-label to `"Version 1.0.2"`, updated date to `25 December 2026`, and cleaned non-topical `pdfkeywords`.
  - Added finite-depth crossover values $k^* = \ln C_\delta / (-\ln(1-\delta))$ in Section 4, clarified Lean theorem labels (`thm01`--`thm12`) and formalization boundaries, added explicit orbit bijection ($z_{k,j} = \neg x_{k,k-j}$), $n$-dependence of $d_\delta$, $p=1$ context symmetry, and $W_1$ minimum-weight sentences, and bundled `code/ast_audit.py`.
  - Added concept DOI `10.5281/zenodo.25559056` under `identifiers` in `CITATION.cff` and an acknowledgment to Fritschek and Schaefer for posing the problem.

## 1.0.1 — 2026-12-24
- Post-release review repairs (all verification scripts, exact rational certificates, Lean 4 source, figures, and CSV data unchanged from `1.0.0`):
  - Aligned Section 2 model definition and indexing (`row 0 = S`, row `k` width `n_k = k+1`, boundaries `j=0, k`, interior `1 <= j <= k-1`, and row `k-1` width `n=k` in Section 3.2) with the verification code, Table 2, and the `k=4` (`n=5`) induction start.
  - Added Lemma (`No-shortcut property`) in Section 3.2 using the alternating pair potential `Phi(u)` to prove `d_delta(u, u^{\oplus i}) = w_i(u)` for every configuration and coordinate.
  - Made the parity-alternating transformation (`u_j = x_j` even, `\neg x_j` odd, `p_i = i mod 2`) and the coupling independence structure explicit in Sections 3.2 and 3.3.
  - Replaced unproved limit notation `gamma_IMP(delta)` with `liminf`/`limsup` bounds in Abstract, Theorem 1, and Open Questions.
  - Scoped `exact_tv_grid_check.py` accurately as IEEE-754 double precision (tolerance `1e-12`, exact rational certification in Suite C) and updated finite-depth step-rate prose in Section 4, Table 2, Figure 2, and `README.md`.
  - Scoped references to Fritschek and Schaefer (`arXiv:2612.34641v1`) to claims verifiable from its abstract pending full-text comparison.
  - Updated `hypersetup` PDF keywords and version metadata (`1.0.1`, `24 December 2026`).

## 1.0.0
- Initial complete manuscript, figures, exact rational Python verifier, float-free ISO C99 verifier, exact finite-depth TV checker (`k=1..11`), and bundled Lean 4 proof source.
- Established exact linear-in-delta complete-row total-variation scaling for the implication orbit on the noisy 2D directed triangular grid (historical phrasing: implication half of Open Question 1 of Fritschek and Schaefer, arXiv:2612.34641v1; scoped to abstract-level claims from 1.0.2 onward).
- Certified bit-exact parity (`TOTAL_FNV1A_64=fe8141693424fd97`, `CROSS_LANG_XDIFF=0`) across Python dual-mode (`-I -B -W error` / `-O`) and ISO C99 (`-O3` / `-fsanitize=undefined`), plus 3/3 negative fault-injection rejections.
