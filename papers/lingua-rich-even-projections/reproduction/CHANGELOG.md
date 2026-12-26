# Changelog

## 1.0.9 — 2026-12-26

- Added Wu (Zenodo 24580785) and Correia (Zenodo 24967752) pre-review citations and narrowed the open odd-alphabet projection range to `d >= 7` (plus parallel `u_{2d}` frontier note in Section 5).
- Corrected Theorem `thm:length-row-margins` Part 3: `g_0` is the unique minimum on the half-period `0 <= i < s`, attained twice on `0 <= i < L` at `i = 0` and `i = s`.
- Completed Theorem `thm:uniform-residual` proof: explicit elementary derivation of `D_s = 1/c - 2^s`, `z_0 in (-1/4, 5/39)`, `z_t > -89/288`, decreasing envelope `E(m') <= E(1) = 373/936` giving `193/468 < 5/12`, `z_{s-1} < 5/12`, asymptotic sharpness remark (`z_0 -> -1/4`, `z_{s-1} -> 5/12^-`), and matrix derivation of the Part 3 recurrence.
- Completed Theorem `thm:uniform-0-bispecial` proof: period preservation under bispecial closure, `0`-synchronized `lefts/rights` induction, maximality of `P_n` and `0P_n`, full induction for `|w_n| = a_n + b_n - g_{n mod s}`, and return-word correspondence.
- Corrected Dolce--Pelantová DOI to `10.3233/FI-222102` and cited `limit` in Section 1.
- Upgraded Corollary `cor:closure-sfixed` / `cor:uniform-grich` to `P_S(2t) = 2` exactly and `P_S(2t-1) = 0`.
- Tightened Theorem `thm:uniform-richness` multi-occurrence statements inside arbitrary `P_n` blocks.
- Cleaned `pdfkeywords` (removed non-topical house terms), split header blocks with both `.com` and `.org` homepages, removed own-version DOI placeholder from page 1, split Abstract into 3 paragraphs, updated Appendix scope (`Remaining conjecture`), fixed missing `\par` lines, and refreshed `inputs/REPORT.md` and `inputs/TARGET_NOTE.md`.
- Added strict CLI argument rejection (exit code `2`) to all five scripts in `verification/`.

## 1.0.8 (portability and hygiene updates) — 2026-12-25


- Separated the `Version / Prior / Concept` and `Keywords / Homepages` header lines in `paper/main.tex` into two standalone `\begin{center}` ... `\end{center}` environments with `\end{center}` on its own line for portable TeX compilation.
- Removed non-topical house terms from `pdfkeywords`, visible `Keywords`, and `CITATION.cff` keywords (author affiliation and both homepages are unchanged).
- Removed the unused `sys` import from `verification/verify_uniform_richness_v106.py` and renamed two local variables (`is_pal` in `v106`, `shift_off` in `v108`) for identifier clarity without changing any mathematical computation or verifier output.
- Recompiled `paper/main.pdf` cleanly across 3 passes of `pdflatex` and refreshed `SHA256SUMS`.
## 1.0.8 (revision notes) — 2026-12-17

- Tightened Theorem `thm:uniform-0-bispecial` Part 1 proof ($w' = x 0 y$ decomposition and explicit $\mathrm{lefts}_{\mathbf u_m}(L) = \mathrm{rights}_{\mathbf u_m}(L) = \{0, L\}$ with $LLL \notin \mathcal L(\mathbf u_m)$ forcing $|w'| \le p$).
- Corrected Part 3 index typo ($|\pi_d(v_t)| = \sum_{i=0}^{t} u_i$).

## 1.0.8 — 2026-12-16

- Proved Theorem `thm:uniform-0-bispecial`: single-zero exclusion for repetitions $> 2$, $0$-synchronized bispecial reduction to $\mathbf u_{2d-1}$, all-index shift $b_{n+s}-b_n=a_n$ ($n \ge 0$) and $H M^t(e_{j+1}-e_j) = u_{t+j+1}-2u_{t+j} > 0$ ($t \ge s-1, 1 \le j < L$), and exact lengths $|w_n|=a_n+b_n-g_{n\bmod s}$, shortest return-word lengths $|u_{\min}(w_n)|=|u_{\min}(S(w_n))|=a_n$, and exponents $< E^*(\mathbf u_m)$ via $|z_n| < 5/12 < g_0 \le g_i$ for the initial $0$-containing bispecial family $\{w_n, S(w_n)\}_{0 \le n \le s}$ uniformly for all even $d = 2k \ge 4$.
- Added pure-rational verifier `verification/verify_uniform_0_bispecial_v108.py` (`UNIFORM_0_BISPECIAL_V108_PASS checks=3402 fails=0 even_d=4..20 exact_w_d=4,6 neg_controls=2`, identical in `-I -B` and `-I -B -O`).
- Updated Abstract, Introduction, Section 5 (Open questions), and Appendix A (`Verification record`).

## 1.0.7 — 2026-12-16

- Proved Theorem `thm:uniform-zerofree-exponent`: uniform closed-form lengths $|U_r| = (5 \cdot 2^{2r-1} - 4)/3$ and $|P_{2r}| = (5 \cdot 2^{2r} - 5)/3$ ($1 \le r \le k-1$), uniform $(2^+)$-power-freeness of $P_n$ ($0 \le n \le s$) for all even $d = 2k \ge 4$, universal zero-free repetition exponent bound $\le 2 < E^*(\mathbf u_m)$, and exact shortest return-word lengths $|u_{\min}| \ge |w|$ across all seven nonempty zero-free bispecial families ($7k-6$ factors).
- Added pure-rational verifier `verification/verify_uniform_zerofree_exponent_v107.py` (`UNIFORM_ZEROFREE_EXPONENT_V107_PASS checks=114 fails=0 even_d_lengths=4..20 exhaustive_d=4,6,8 threshold_violation_checks=2`, identical in `-I -B` and `-I -B -O`).
- Updated Abstract, Introduction, Section 5 (Open questions), and Appendix A (`Verification record`).

## 1.0.6 — 2026-12-16

- Added Theorem `thm:uniform-richness`: uniform classification of all $7k-6$ nonempty zero-free bispecial factors and $3d-2$ empty-factor bigrams for every even $d = 2k \ge 4$, proving ordinary richness of $\mathbf z_d$ for all even $d \ge 2$.
- Added Corollary `cor:uniform-grich`: uniform $G$-richness of $\mathbf z_d$ for every even $d \ge 2$ via Theorem `thm:uniform-richness` and Corollary `cor:closure-sfixed`.
- Added pure-integer verifier `verification/verify_uniform_richness_v106.py` (`UNIFORM_RICHNESS_V106_PASS checks=540 fails=0 even_d=4..20 bruteforce_d=4,6,8 counterexamples=3`, identical in `-I -B` and `-I -B -O`).

## 1.0.5 — 2026-12-16

- Proved Theorem `thm:uniform-residual` and Corollary `cor:uniform-margin`: uniform initial (`0 <= t <= s-1`) and all-index (`n >= 0`) scalar residual bounds `|z_n| < 5/12 < g_0 <= g_i` for all even `d >= 4`, with exact contraction identity `sum_{j=1}^s Lambda_m^{-(d-j)} = (Lambda_m^s - 1)/(Lambda_m^s + 1) < 1`.
- Added `verification/verify_uniform_initial_residual_v105.py` (exact `fractions.Fraction` verifier, 120 checks across `d = 4..40`, explicit `4s` interval induction for `d = 4, 6, 8`, and 3 counterexamples).

## 1.0.4 — 2026-12-15

- Extended the reversal-shift symmetry identity `S(pi_d(phi_m^n(L))) = pi_d(phi_m^{n+s}(0))` to all `n >= 0` uniformly for every even `d = 2k >= 2`, and proved `R`-closure, `S`-closure, and the existence of two distinct `S`-fixed factors of every positive even length `2t >= 2`.
- Reconciled the richness scope: proved ordinary richness of `z_d` at `d = 4, 6, 8, 10` via Theorem 1, `R`-closure, exact `7k-6` zero-free bispecial enumeration, empty-factor bigrams, and Proposition 7.4 of Dvorakova-Mol-Pelantova, while keeping `d >= 12` ordinary richness, `G`-richness, and the critical exponent open.
- Proved uniformly for all even `d >= 4` the length-row annihilation `h^T (M^s(M-2I)-I) = 0`, exact matrix correspondence for `a_t` and `b_t` (`t >= 0`), closed forms for `a_i` and `b_i` (`1 <= i <= s`), margin half-periodicity `g_{s+i} = g_i`, and unique minimum `5/12 < g_0 <= 6/13 < 5/4 < g_i`.
- Expanded `verification/verify_rich_even_20261215.py` to 123 exact integer/Fraction checks (including empty-factor bigrams, extended symmetry, `S`-fixed factors, closed forms, and 4 counterexamples) and updated the title.

## 1.0.3 — 2026-12-15

- Added the uniform recurrence and symmetry proofs for even alphabets and the length formula for the last image.
- Expanded the exact checks to 88 and specified the ranges of the finite tests.

## 1.0.2 — 2026-12-09

- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-02

- First public release.

