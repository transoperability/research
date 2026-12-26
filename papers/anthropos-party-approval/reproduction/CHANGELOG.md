## 1.0.6 (December 2026)

- Following post-release review of `doi:10.5281/zenodo.25616790`, cited Brill and Peters (EC 2023, `doi:10.1145/3580507.3597785`) in Section 2 and stated the exact relationship between the party-approval adaptation of PJR/EJR and their unseated-witness axioms $\mathrm{PJR}^+/\mathrm{EJR}^+$.
- Added Proposition 8 (`prop:pjrplus-bridge`) proving the inclusion hierarchy $\mathcal{F}_{\mathrm{EJR}}\subseteq\mathcal{F}_{\mathrm{PJR}}\subseteq\mathcal{F}_{\mathrm{PJR}^+}\subseteq\mathcal{F}_{\mathrm{JR}}$ and $\mathcal{F}_{\mathrm{EJR}}\subseteq\mathcal{F}_{\mathrm{EJR}^+}\subseteq\mathcal{F}_{\mathrm{PJR}^+}\subseteq\mathcal{F}_{\mathrm{JR}}$, minimal two-voter strict separation at $(2,2,2)$ with $A=(\{a\},\{a\})$ and $W=[a,b]$, and disappearance of both Proposition 7 manipulations under unseated-witness $\mathrm{PJR}^+/\mathrm{EJR}^+$, accompanied by the new exact-integer verifier `witnesses/verify_pjr_plus_bridge.py` (verified across all 3,984 anonymous profiles in `(2,4,4)` and `(3,3,6)` with `634` PJR and `655` EJR strict separations and 3/3 negative controls).
- Defined $C$ and stated disjointness $C+c_y+1\le n$ explicitly in Proposition 6(1); added the explicit score chain for the $0\to\ell\ge 2$ case and Figure 1 (TikZ diagram of the 18-voter Case 1 vs. Case 2c split) in Section 6; cited Phragmén (Brill et al., 2024) and the Method of Equal Shares (Peters and Skowron, 2020) in Section 9; added a provenance-only disclaimer for unverified SAT figures in Appendix A; split the abstract into two paragraphs and added `www.transoperability.org` to the author block.
- Corrected PDF byte/SHA-256 reporting in `README.md` and `RUN_RECORD.txt` (recording both the v1.0.5 deposited 177,288-byte PDF and the v1.0.6 compiled 461,381-byte PDF), updated `CITATION.cff` (`Previous version: doi:10.5281/zenodo.25616790`), and re-sealed `SHA256SUMS`. Both original Python verifiers, both Lean 4 files, and the four-voter witness table remain preserved byte-identically.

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

## 1.0.2 — 2026-12-13
- Separated the feasibility-preservation boundary (Case 1 vs. Case 2) with explicit worked examples and an abstract Backward Feasibility for Gaining Committees (BFG) criterion (Proposition 1).
- Extended the analysis to general representation axioms (Section 6) and added Table 2 and `witnesses/verify_general_rep_boundaries.py`.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references.

## 1.0.0 — 2026-12-02
- First public release.
