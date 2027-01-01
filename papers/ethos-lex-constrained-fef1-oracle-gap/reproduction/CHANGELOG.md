# Changelog

## 1.0.17 — January 1, 2027
- **Proposition `prop:fef1-beta-sharpness` converse (Must-Fix 1 + Gift 1):** Added the missing oracle-output hypothesis ($\widetilde{\mathcal O}_0(M)=\{g_0\}$) and the unconditional threshold $\eta \ge 1 - \frac{\beta}{1-1/(m-1)}$ (matching the right endpoint of $\mathcal J_{m,\beta}$), with the shrink-to-singleton counterexample ($m=4, \beta=4/9, \eta=0, u_0=13$, FEF1 gap $5$); synchronized the Abstract.
- **Abstract spread-separation scoping (Must-Fix 2):** Restored the $s_i^{\mathrm{FEF1}} p_i < (1-\frac{1}{m-1}) k q_i$ condition in the Abstract and tightened $k-1 \ge R_0$ to $k-1 > R_0$ in Proposition `prop:spread-vs-fefx`(3).
- **Proposition `prop:budget-multiagent-tightness`(2) final bundle (Must-Fix 3 + Gift 2):** Narrowed the claim from halting at $\{g_{i,2}\}$ to moving past $\{g_{i,1}\}$ (through $\{g_{i,2}\}$) and terminating with $\beta_i$-FEFx, adding the explicit trajectory condition $\theta_i v_i(S_i) \le (1-\eta_i)V_{C,i}$ and the $\beta=2/3, \eta=1/4$ trajectory $\{g_1\}\to\{g_2\}\to S$.
- **Verifier scope & `elapsed_ms` (Must-Fix 4):** Scoped the Abstract verifier claim to finite instances in Appendix A and noted that `verify_fef1_universal_v103.py` prints `elapsed_ms` on its final line (identical counts, timing field excluded).
- **Definitions & hygiene (Must-Fix 5 + Recommended 1–5):** Added explicit Coupled Algorithm 1 definition, clarified $\beta$-FEFx scope, added $T\neq\varnothing$ guard and scan-order note, added non-polynomial termination note, unified 0-based profile indexing $(\mathcal F_0,\dots,\mathcal F_{n-1})$, connected Barman et al. citation in the Introduction, split the Abstract into three paragraphs, removed the page-1 own-DOI banner and top-level `CITATION.cff` `doi:`, and reordered topic keywords before house keywords (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.16 (2026-12-31)
- Switched document class to A4 (`\documentclass[11pt,a4paper]{article}`) instead of US Letter.
- Updated cover date format to `December 31, 2026 (first published December 2, 2026)`.
- Shortened title to `Decoupled FEF1 and phase boundaries under approximate oracles` (8 words, zero list joins) and synced `pdftitle`, `README.md`, and `CITATION.cff`.
- Standardized the four-line author signature (`www.transoperability.com` only, no `.org` URL) and aligned `CITATION.cff` `keywords` with page-1 `Keywords:` and PDF `pdfkeywords`.
- Removed internal label reference from `verify_fef1_universal_v103.py` docstring and sanitized `beta` substrings inside `ValueError`/`fail` message strings in the verification scripts (mathematical logic untouched).
- Added concise `Open Questions` (Settled / Open / Decisive step / Start here) and `Acknowledgments` sections, and recorded the exact compiled page count in `README.md`.

## 1.0.15 (2026-12-18)
- Standardized the `Use of AI tools.` disclosure to the fixed two-sentence house wording.
- Updated version/date metadata in `paper/main.tex`, `CITATION.cff`, `README.md`, and `SHA256SUMS`.
- Mathematical proofs, statements, and all 12 pure-rational verification scripts remain unchanged from v1.0.14.

## 1.0.14 — 2026-12-17
- Fixed minor algebraic typo in the proof of Proposition (`prop:agent-fef1-vs-proper-fefx`, p. 20): corrected `(2k-4)(k-1)^2 - (k-3)(2k-3)k = 2k^2 - 3k - 2 > 0` to `k^2 + k - 4 > 0`.
- Added Proposition (`prop:multiagent-proper-fefx-threshold`): established the exact multi-agent threshold $k \ge n$ for simultaneous $(n-1)$-agent proper-subset $(1 - \frac{1}{m-1})$-FEFx versus FEF1 separation against $A_j$ at uniform spread $R_i = k/(k-1)$ and $m = k + (n-1)(k-2)$, proving exact equality iff $k = n$, strict inequality for $k > n$, threshold collapse $s_i^{\mathrm{prop}} = k - 1 = s_i^{\mathrm{FEF1}}$ for $3 \le k < n$, and FEF1 restoration upon adding one good.
- Added pure-rational verifier `verification/verify_fef1_multiagent_proper_fefx_threshold_v114.py` (`0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `MULTIAGENT_PROPER_FEFX_THRESHOLD_PASS sep_instances=10 collapse_ctrl=3 restore_ctrl=1`).

## 1.0.13 — 2026-12-16
- Added Proposition (`prop:budget-multiagent-tightness`): extended desire-multiplier lower-bound tightness (`thm:desire-multiplier-tightness`) to exact oracles ($\eta_0 = 0$) for all $m \ge 3$ and $\beta_0 > \frac{1}{m-1}$ under a single knapsack budget $\sum_{g \in X} w(g) \le B$, and to simultaneous $n$-agent sub-threshold failure under individual knapsack budgets where all $n$ agents halt at $A_i = \{g_{i,1}\}$ and violate $\beta_i$-FEFx against a shared charity good $\{g_0\}$ by exact gap $1$.
- Added Proposition (`prop:agent-fef1-vs-proper-fefx`): established agent-targeted FEF1 versus proper-subset $(1 - \frac{1}{m-1})$-FEFx valuation-spread conservation ($Z = A_j$, $|A_j| = k \ge 3$), proving that unlike the charity case (`prop:spread-vs-fefx`), FEF1 is strictly stricter than proper-subset $(1 - \frac{1}{m-1})$-FEFx against $A_j$, and constructing an explicit pure-integer family with $R_i = k/(k-1)$ ($n = 2$, $m = 2k - 2$) that satisfies proper-subset $(1 - \frac{1}{m-1})$-FEFx while strictly violating FEF1.
- Added pure-rational verifier `verification/verify_fef1_budget_multiplier_and_agent_fef1_sep_v113.py` (`0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `BUDGET_MULT_AGENT_FEF1_PASS exact_eta0=6 multi_budget=3 agent_sep=5 fef1_failures=5 ctrl=1`).

## 1.0.12 — 2026-12-16
- Added Theorem (`thm:desire-multiplier-tightness`): proved exact lower-bound tightness of the desire multiplier $\theta_0(\beta_0, \eta_0) = \frac{\beta_0}{1 - \eta_0}$ for all $m \ge 4$, $\beta_0 = p/q \in (0, 1]$, $\eta_0 = a/d \in (0, 1 - \beta_0]$ with $\beta_0 > \frac{1 - \eta_0}{m - 2}$, showing that every sub-threshold $\theta_0' = u/w < \frac{\beta_0}{1 - \eta_0}$ halts in one step at $A_0 = \{g_1\}$ and strictly violates $\beta_0$-FEFx against $\{g_0\} \subseteq C$ by exact gap $1$ (while exact $\theta_0$ continues and satisfies $\beta_0$-FEFx).
- Added Proposition (`prop:het-agent-spread`): generalized heterogeneous $\beta_i$-FEFx valuation-spread conservation to agent-targeted envy ($Z = A_j$, $n \ge 2$, $|A_j| = k \ge 1$), establishing $m \ge k + \sum_{i \neq j} \lceil \beta_i k / R_i \rceil \ge k(1 + \sum_{i \neq j} \beta_i / R_i)$ with pure-integer tightness, individual bundle sharpness at $s_i - 1$, exact equality iff $t_i p_i \mid r_i q_i k$ for all $i \neq j$, and proper-subset separation at $\lceil \beta_i (k - 1) / R_i \rceil < \lceil \beta_i k / R_i \rceil$.
- Added pure-rational verifier `verification/verify_fef1_multiplier_tightness_and_agent_spread_v112.py` (`0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `MULTIPLIER_AGENT_SPREAD_PASS mult_cases=8 agent_tight=4 exact_eq=1 proper_sep=3`).

## 1.0.11 — 2026-12-16
- Added Theorem (`thm:het-beta-eta`): generalized $(\beta, \eta)$-FEFx Decoupled Algorithm 1 to arbitrary agent-specific profiles $(\beta_i, \eta_i)_{i \in N}$ with per-agent desire multipliers $\theta_i(\beta_i, \eta_i) = \frac{\beta_i}{1 - \eta_i} \le 1$, proving unconditional finite termination, per-agent $\beta_i$-FEFx (plus FEF1 whenever $\beta_i \ge 1 - \frac{1}{m-1}$), and single-coordinate cycle sharpness when even one agent $i_0$ has $\eta_{i_0} \in (1 - \beta_{i_0}, 1)$.
- Added Proposition (`prop:het-beta-spread`): generalized $\beta$-FEFx valuation-spread conservation to heterogeneous per-agent targets $\beta_i = r_i/t_i \in (0, 1]$ and spreads $R_i = p_i/q_i \ge 1$, establishing $m \ge k + \sum_i \lceil \beta_i k / R_i \rceil \ge k(1 + \sum_i \beta_i / R_i)$ together with a pure-integer construction achieving global spread $R_i$, individual sharpness at $s_i - 1$, and exact equality whenever $t_i p_i \mid r_i q_i k$ for all $i$.
- Added pure-rational verifier `verification/verify_fef1_het_beta_eta_v111.py` (`0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `HET_BETA_ETA_PASS term_cases=8 cycle_cases=12 spread_cases=5 exact_eq=1`).

## 1.0.10 — 2026-12-16
- Added Proposition (`prop:spread-vs-fefx`): proved generalized $\beta$-FEFx valuation-spread conservation $m \ge k + \sum_i \lceil \beta k / R_i \rceil \ge (1 + \beta \sum_i R_i^{-1})k$ and FEF1 valuation-spread conservation $m \ge k + \sum_i \lceil (k-1) / R_i \rceil \ge k + (k-1)\sum_i R_i^{-1}$ with pure-integer tightness and individual sharpness, and established an exact FEF1-versus-$(1-\frac{1}{m-1})$-FEFx separation showing that for every $k < m - 1$ the tight FEF1 spread construction satisfies FEF1 while strictly violating $(1-\frac{1}{m-1})$-FEFx (coinciding iff $k = m - 1$).
- Added pure-rational verifier `verification/verify_fef1_spread_vs_fefx_v110.py` (exact pure-rational checks `0/0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `SPREAD_VS_FEFX_PASS beta_cases=48 sep_cases=10 fefx_failures=19 eq_ctrl=1`).

## 1.0.9 — 2026-12-16
- Added Proposition (`prop:fef1-beta-sharpness`): proved a sharp FEF1-necessity converse for the $(\beta, \eta)$-FEFx phase boundary, showing that whenever $\beta < (1 - \frac{1}{m-1})^2$, for every rational $\eta \in (\frac{1}{m-1}, 1 - \frac{\beta}{1 - 1/(m-1)})$ Decoupled Algorithm 1 with $\theta(\beta, \eta) = \frac{\beta}{1-\eta}$ and membership short-circuit $\widetilde{\mathcal O}_0(D) = D$ ($D \in \mathcal F_0$) halts in one step at $A_0 = \{g_0\}$, satisfying $\beta$-FEFx while strictly violating FEF1 against $C = M \setminus \{g_0\}$ by exact gap $1$ (and proving that no single-step FEF1 violation occurs when $C \in \mathcal F_0$ and $\beta \ge (1 - \frac{1}{m-1})^2$).
- Fixed minor arithmetic typo in the proof of Proposition (`prop:m6n-exact-threshold`): corrected $P_n(3n+1) = -9n^2 + 3n - 1$ to $-9n^2 + 6n - 1 = -(3n - 1)^2 < 0$.
- Added pure-rational verifier `verification/verify_fef1_beta_necessity_v109.py` (exact pure-rational checks `0/0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `FEF1_BETA_NECESSITY_PASS cases=10 total_gap=10 controls=2`).

## 1.0.8 — 2026-12-16
- Added Theorem (`thm:beta-eta-phase`, Theorem 3 in compiled numbering): characterized the exact $(\beta, \eta)$-FEFx phase boundary for general rational $\beta = p/q \in (0, 1]$ and $\theta(\beta, \eta) = \frac{\beta}{1-\eta}$, proving unconditional finite termination and $\beta$-FEFx (plus FEF1 when $\beta \ge 1 - \frac{1}{m-1}$) for all $\eta \in [0, 1 - \beta]$ and constructing an explicit 2-cycle for every rational $\eta = a/d \in (1 - \beta, 1)$.
- Added Proposition (`prop:m6n-exact-threshold`, Proposition 3 in compiled numbering): proved that the subcritical separation window $\mathcal W_{n,m} = (1 - \sqrt{(m-3n-1)/(m-3n)}, \frac{1}{m-1})$ is nonempty if and only if $m \ge 6n$ ($P_n(6n) = 3n - 1 > 0$, $P_n(6n-1) = -3n + 1 < 0$), lowering the fixed-$\eta=1/m$ threshold $m \ge 6n + 1$ by exactly one good across all subcritical $\eta < \frac{1}{m-1}$.
- Added pure-rational verifier `verification/verify_fef1_m6n_and_beta_phase_v108.py` (exact pure-rational checks `0/0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `M6N_BETA_PHASE_PASS m6n_sep=5 m6n_minus_1_empty=5 neg_ctrl=1 beta_term=10 beta_cycle=5`).

## 1.0.7 — 2026-12-16
- Added Theorem 6 (`thm:threshold-sharpness`): extended Theorem 1 to the closed endpoint $\eta = \frac{1}{m-1}$ ($\theta = 1$) and proved exact termination-threshold sharpness by constructing an explicit 2-cycle for every rational $\eta = a/d \in (\frac{1}{m-1}, 1)$ ($m \ge 3$, $n \ge 1$) even with an exact oracle on $C$.
- Added Proposition 4 (`prop:agent-target-tightness`): generalized heterogeneous general-$\eta$ spread-conservation tightness and individual sharpness from charity targets ($Z \subseteq C$) to agent-targeted envy ($Z = A_j$, $n \ge 2$) with $m = k + \sum_{i \neq j} s_i < (1 + (1-\eta)\sum_{i\neq j} R_i^{-1})k + (n-1)$.
- Expanded page-1 AI disclosure to include the standard author-responsibility sentence (`The author checked the results and is responsible for the content.`) and fixed a markdown formatting typo in `README.md`.
- Added pure-rational verifier `verification/verify_fef1_threshold_and_target_tightness_v107.py` (exact pure-rational checks `0/0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `ENDPOINT_ETA_PASS cases=12`, `SUPERCRITICAL_CYCLE_PASS cases=8`, `AGENT_TARGET_TIGHTNESS_PASS cases=192 exact_eq=6`, `NEG_CTRL_V107_PASS count=2`, `ALL_FEF1_V107_VERIFIED`).

## 1.0.6 — 2026-12-16
- Added Proposition 3 (`prop:multiagent-eta-window`): extended the multi-agent $m \ge 6n+1$ universal separation from $\eta = 1/m$ to the full continuous rational window $\eta \in (1 - \sqrt{(m-3n-1)/(m-3n)}, \frac{1}{m-1}) \supseteq [\frac{1}{m}, \frac{1}{m-1})$ via $d^2$-scaled pure-integer valuations.
- Added pure-rational verifier `verification/verify_fef1_multiagent_eta_window_v106.py` (exact pure-rational checks `0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff -> `MULTIAGENT_ETA_WINDOW_PASS cases=48 neg_ctrl=2`).

## 1.0.5 — 2026-12-16
- Added Theorem 5 (Multi-agent universal separation for $m \ge 6n+1$): generalized the $m \ge 7$ coupled-vs-decoupled separation to all $n \ge 1$ agents with exact coupled FEF1 violation gap $m^2 - (6n+1)m + 3n > 0$ (sharp at $m = 6n$, gap $-3n < 0$) and decoupled FEF1 margin $3nm > 0$.
- Added Proposition 2 (Heterogeneous general-$\eta$ tightness and individual sharpness): constructed a pure-integer $n$-agent instance for all rational $\eta = a/d \in [0, 1)$ and heterogeneous rational spreads $R_i = p_i/q_i \ge 1$ achieving global spread $R_i$ on $M$, exact ceiling tightness $m = k + \sum_{i=0}^{n-1}\lceil \frac{1-\eta}{R_i}k\rceil$, exact equality when $dp_i \mid (d-a)q_i k$ for all $i$, and individual bundle sharpness at $s_i - 1$.
- Added pure-rational verifier `verification/verify_fef1_multiagent_sep_and_het_tightness_v105.py` (exact pure-rational checks: `0/0/0/0/0/0`, `-I -B` vs `-I -B -O` 0-byte diff, 30 multi-agent separation cases, 5 sharpness cases, 80 heterogeneous tightness cases, 5 exact-equality cases, and 2 negative controls).

## 1.0.4 — 2026-12-15
- Closed proof gaps in Theorem 1 (explicit subset condition on oracle output, u_k=0 non-strict inequality, removed reverse inference from A_j in F_i, and proved FEF1/FEFx via post-scan D_i, rejected-proposal bound, deletion-loop halting condition, and no-repair condition).
- Closed proof gaps in Theorem 2 and Proposition 1 (explicit optimality of OPT(Q U {k, k+2}), exact halting gap (v_k+1)/(m-1)^2 - 1 > 0, and general-eta gap kd[d-(m-1)a]/(m-1) - theta_dec > 0).

## 1.0.3 — 2026-12-13
- Removed internal terminology from `CHANGELOG.md` and `verification/verify_fef1_universal_v103.py`, recompiled `paper/main.pdf` (Version 1.0.3), and resealed `SHA256SUMS`.

## 1.0.3 — 2026-12-13
- Proved Theorem 1 (unconditional multi-agent Decoupled Algorithm 1 without charity feasibility at termination).
- Proved Theorem 2 (universal closed-form separation family for all $m \ge 7$, sharp at $m=6$).
- Proved Theorem 3 (valuation-spread conservation law $m \ge (1 + (1-\eta)/R)k$).
- Added `verification/verify_fef1_universal_v103.py` (exact integer/Fraction arithmetic, standard and `-O` mode parity) and updated author, affiliation, ORCID, keyword, and project URL metadata.

## 1.0.4 (2026-12-15)
- Added Proposition (Continuous eta-separation window for m >= 7): extended the m >= 7 separation from eta = 1/m to the full rational window (1 - sqrt((m-4)/(m-3)), 1/(m-1)), yielding pure-integer valuations after d^2 scaling.
- Added Theorem 4 (Multi-agent valuation-spread conservation and tightness): generalized valuation-spread conservation to n >= 1 agents with heterogeneous spreads R_i and proved exact ceiling tightness m = k + n*ceil(k/R) at eta = 0.
- Added pure-rational verifier verification/verify_fef1_general_eta_and_multiagent_v104.py (AST 0/0/0/0/0/0/0, -I -B vs -I -B -O 0-byte diff, 3 negative controls).
- Removed \hbadness/\vbadness and aligned paper/main.tex with LATEX_CLEAN_0 across 6 pages.
