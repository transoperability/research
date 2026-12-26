## 1.0.5 (December 2026)

- Following post-release review of `doi:10.5281/zenodo.25548192`, credited Aziz et al. (2017) for JR/EJR and Sánchez-Fernández et al. (2017) for PJR in Section 2 and the bibliography, and stated explicitly across the abstract, Sections 1, 2, and 7, and Table 2 that the paper uses the party-approval adaptation of PJR and EJR (where a single common approved party can justify multiple seats).
- Replaced the brief parenthetical in Section 6 for a quota rise from `0` to `l >= 2` with the explicit `k > n` seat-reservation argument via Theorem 4, and made the `f >= 1` seat-count step explicit in Proposition 6(1).
- Aligned all references to the preserved baseline Lean 4 checks to past tense, fixed `SHA256SUMS.txt` -> `SHA256SUMS` in `README.md`, aligned replay commands across `README.md` and Appendix A, and updated `CITATION.cff`, `RUN_RECORD.txt`, and `SHA256SUMS` (`Previous version: doi:10.5281/zenodo.25548192`). Both Python verifiers, both Lean 4 files, and the four-voter witness table remain byte-identical to Version 1.0.4.

## 1.0.4 (December 2026)

- Following post-release review of `doi:10.5281/zenodo.25283207`, split the `Unconstrained / JR` row in Table 2 into separate `Unconstrained` (Case 2 vacuous) and `JR` (`Can occur; protected (JR-CCAV=CCAV)`) rows, and added the four-voter JR Case 2 non-vacuity witness ($k=2$, $A=(\{a\},\{b\},\{c\},\{d\})$, $\{d\}\to\{c\}$) in Section 7.
- Refined wording in the abstract and Section 3 to state that BFG is a sufficient condition for Case 1 protection, added the remark in Section 6 that a Case 2c manipulation requires $\operatorname{req}_y(A)\ge 1$, and clarified the `Hard Pareto+WPR` Case 2 cell in Table 2 to note that the Theorem 5 profiles have no Pareto-dominated party.
- Extended `witnesses/verify_general_rep_boundaries.py` to check the four-voter JR Case 2 witness, Pareto non-dominance of the Theorem 5 profiles, and a `--negative` self-test (exit code 2), verified byte-identically under `-I -S -B -W error` and `-O -I -S -B -W error`.
- Updated `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, and `SHA256SUMS.txt` (`Previous version: doi:10.5281/zenodo.25283207`).

## 1.0.3 (2026-12-16)

- Standardized the auxiliary false-score rejection theorem identifier to `sCC_false_score_rejected` in `verification/PartyApprovalWPR.lean`.
- Replaced all five raw Unicode em-dash characters (`—`) in `paper/main.tex` with standard LaTeX `---` ligatures so every em-dash renders cleanly in `paper/main.pdf` with zero missing-character font warnings.
- Updated version metadata (changes since `10.5281/zenodo.25244427`) and re-sealed `SHA256SUMS` after clean-room dual-mode Python verification.

# Changelog

## 1.0.2 — 2026-12-13
- Separated the feasibility-preservation boundary (Case 1 vs. Case 2) with explicit worked examples and an abstract Backward Feasibility for Gaining Committees (BFG) criterion (Proposition 1) explaining why incumbent feasibility alone protects against manipulation for WR, JR, and WPR but fails for PJR, EJR, and hard Pareto + WPR.
- Extended the analysis to general representation axioms (Section 6): proved that WR-CCAV and JR-CCAV satisfy SP-UV for all $k,m,n\ge 1$ and every fixed committee order (Proposition 6), while PJR-CCAV and EJR-CCAV fail SP-UV both via Case 2 (6-voter cohesive-group disqualification separating WPR from PJR/EJR) and via Case 1 (9-voter BFG breakdown where the original winner remains feasible yet a newly unlocked committee strictly beats it in coverage, $9>8$, under any tie-breaker; Proposition 7).
- Added Table 2 summarizing the BFG, Case 1, Case 2, and SP-UV boundary across all five constrained CCAV families, and contrasted the 18-voter WPR profile under Case 1 ($\{a\}\to\{z_1\}$) vs. Case 2c ($\{a\}\to\{y\}$).
- Added standalone exact-integer verifier `witnesses/verify_general_rep_boundaries.py` (standard library only, checked with and without `-O`, exhaustively verifying WR-CCAV and JR-CCAV across all 3,984 anonymous profiles in $(2,4,4)$ and $(3,3,6)$ plus all new worked examples).
- Aligned metadata and author affiliation (`B2AGI · TRANSOPERABILITY`, institutional links, ORCID, keywords, and AI-tools disclosure) and deduplicated replay commands in `README.md`. Baseline Lean 4 files, witness archive, and `verify_party_approval.py` remain unchanged from `1.0.0`/`1.0.1`.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-02
- First public release.
