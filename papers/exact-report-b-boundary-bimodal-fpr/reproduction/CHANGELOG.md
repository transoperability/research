# Changelog

## 1.0.3 — January 2, 2027
- Post-release review repairs:
  - Introduction: Added a self-contained notation paragraph defining horizon `m`, audit budget `k`, scaling `x = m/k`, run-level safe-run FPR cap `beta`, Report-A/B formats, `Delta_A(m,k,beta)`, `Delta_B(m,k,beta)`, and why `H - L` lower-bounds `Delta`; removed the note about the target paper's AI-use disclosure.
  - Theorem 1: Explicitly attributed part (a) to Ho; defined `l_2^- := l_2(a_2^*)` in (b); expanded the proof with boundary maximizer handling (`d_i = 0`, `d_i = 1`), continuity and interior-domain range checks for `N = 2, 3`, strict convexity of each `F_N^*`, and a global supporting-line proof on `[l_2^-, 1/3]` covering `[0, 3/4]`, `[3/4, a_2^*]`, and `[a_2^*, infinity)`.
  - Theorem 2 & Table 1: Stated the sharper exact closed-form bound `(3 - 2 sqrt(2)) - (4 - 5/sqrt(2)) kappa_k` (strictly exceeding Ho's baseline from `k >= 3`) alongside the verifier-checked `(2 - sqrt(2)) kappa_k` form (`k >= 4`), and added `k = 1` row to Table 1.
  - Theorem 3: Removed the unverified Proposition S2.1 number; added the explicit per-step marginal law and `F_tau` conditional-expectation / tower-property step yielding `L(beta) <= beta(beta + 1/k + 1/x)`.
  - Theorem 4: Clarified `V_S(beta)`, `V_L(beta) > 0`, and `F_0 subset F_t`.
  - Reproducibility & metadata: Narrowed the Lean description to 22 integer-algebra identities (not the probabilistic limits themselves); replaced "zero division" with "integer floor division and remainder only"; clarified `COMPLETE ENVELOPE` scope; standardized the `Use of AI tools.` paragraph before References; removed the own-DOI line and trailing slash on the author URL; bumped metadata to `1.0.3` (`January 2, 2027`). Verifier scripts (`.py`, `.c`, `.lean`) are unchanged from `1.0.2` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.2 — January 1, 2027
- Post-release review repair: replaced the proof of Theorem 3 with explicit two-branch constructions and bounds for both $\beta/4$ (cohort-restricted fresh-vs-persistent, citing Ho's Proposition S2.1 for $\beta=1$) and $\beta(1-\beta)$ (stopping-time bound under no advance warning). Added the matching Proposition S2.1 attribution after the Theorem 3 statement and in Abstract (3).
- Bumped version metadata to `1.0.2` and refreshed `SHA256SUMS`. Verifier scripts (`.py`, `.c`, `.lean`) are unchanged from `1.0.1`.

## 1.0.1 (January 1, 2027)
- Revision addressing post-release review findings:
- Theorem 1: Replaced unproved infinite-staircase claim and misquoted Ho Appendix D citation with a self-contained proof of $f = F_2^*$ on $[3/4, a_2^*]$, exact arc $U_B(l) = l(2-3l)/(1-l)$ on $[l_2^-, 1/3]$, clarified vertical gap $U_B(l^*)-l^* = 3-2\sqrt{2}$, and certified sign-change boxes for $F_N^* - F_{N+1}^*$, $N = 2..5$ (further staircase stated as a conjecture).
- Theorem 2 & Table 1: Supplied full construction and proof of parts (a) and (b) (and DP parameters for $k=2,3$); corrected closed-form threshold from $k \ge 5$ to $k \ge 4$ (`0.0571 beta`, `1.15x`), added $k=4$ row, and aligned $k=5..100$ table entries with the exact verifier output (`0.0688`, `0.0983`, `0.1195`, `0.1386`, `0.1482`).
- Theorem 3: Clarified that tightening $\beta = 1 \to 1/2$ preserves the lower bound $1/4$ (no matching upper bound claimed).
- Theorem 4: Formally defined $\Gamma_d^{\mathrm{FPR}}(\beta)$ and $\Gamma_d^{\mathrm{uncon}}$; retained the proved $1/\beta$ upper bound and Bayes tower identity for $\mathcal{F}_0$-measurable gates with equal expected calibrated score sums on $R \in \{0,r\}$, moving the $(1-o(1))$ lower bound and $1/\beta$ attainment to Open Questions.
- Shortened title to lead with the single main result (*Exact second arc of the Report-B evaluation-ambiguity boundary*); added Acknowledgments section; removed boilerplate wording in the reproducibility section; updated cover date to `January 1, 2027`, standardized AI disclosure wording, and removed release-candidate labels inside the archive.

## 1.0.0 (December 31, 2026)
- Initial companion release to Cheng-You Ho (arXiv:2612.48776v1, [cs.AI; cs.LG], submitted December 30, 2026).
- Theorem 1: Integrable polynomial orbit for Report-B `U_B(l)`, exact rational arc `l(2-3l)/(1-l)` on `[l_2^-, 1/3]`, algebraic margin `(1-3l)^2/(4(1-l))`, and certified sign-change boxes for `F_N^* - F_{N+1}^*`, `N = 2..5`.
- Theorem 2: Uniform-in-`k` `+14.2%` improvement and non-clairvoyant two-stage Poisson-martingale lower bound converging to `3.466x` Ho's baseline (closed form beats Ho from `k >= 4`; DP from `k = 2`).
- Theorem 3: Report-A bimodal FPR-cap gap `max(beta(1-beta), beta/4)` under no advance warning and per-step marginal matching.
- Theorem 4: Universal upper bound `1/beta` and a Bayes tower identity for `F_0`-measurable gates with equal expected calibrated score sums.
