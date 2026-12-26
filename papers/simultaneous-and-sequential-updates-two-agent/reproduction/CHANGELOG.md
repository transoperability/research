# Changelog

## Version 1.0.5 (2026-12-25)

Changes since 10.5281/zenodo.25614264 (post-release review):
- Required 1: Specified explicit local/global framework tuples and common initial state/external stream in Theorem `thm:proj`, clarified bounded-run truncation at arbitrary horizons, narrowed the Mode I statement (showing failure when a hypothesis fails, leaving necessity as Open question `oq:proj`), and updated Section 3 wording (`where a hypothesis of Theorem~\ref{thm:proj} fails`).
- Required 2: Updated Appendix A to remove the stale open-projection item, specify the actual scope of Lean's `two_agent_projection_bijection` (conjunction rearrangement for already-separated predicates, not KS16 support or horizon conventions), and state precisely that machine evidence for Theorem `thm:multibundle` at arbitrary `m` is not supplied.
- Required 3: Repaired the disjointness justification in Remark `lawgen` (`X_AB ⊆ I_A` while `X_BA` is disjoint from `I_A` by definition, rather than claiming `T_B` and `T_A` are disjoint).
- Recommended 1: Stated explicitly in Section 4 that a window of length `k` opened at `T` covers events and constraint instances with event timestamp at most `T+k`.
- Recommended 2: Cleaned archive references in `README.md` to point cleanly to previous v1.0.4 (`10.5281/zenodo.25614264`).
- Recommended 3: Deleted the unrelated `rem:pcrit` decision-model remark and its `3/19` cutoff mentions in Section 5 / Appendix A.
- Version metadata bumped to `1.0.5` (`Concept DOI: 10.5281/zenodo.24989610`, placeholder DOI `10.5281/zenodo.25618320`). The Python verification scripts and Lean certificate are unchanged from v1.0.4 and were not re-executed in this delta round.

## Version 1.0.4 (2026-12-24)

Changes since 10.5281/zenodo.25548588 (post-release review):
- Added Theorem `projection criterion` (shared auxiliary definitions, causal theory, and initial state; own-rule action support per KS16 Section 3.4; decomposable joint precondition) and narrowed Open Questions accordingly; positioned Mode I as a boundary case where the criterion fails.
- Downgraded Proposition `projection on a coded instance` to `projection check on a coded instance`, unifying wording across the Abstract, Introduction, Section 3, Section 5, Open Questions, and Appendices to `16 action-subset schedules` (`5` models) and noting that the verifier encodes the joint predicate as the conjunction of the two local predicates.
- Unified `need_shield(D)` as an event (matching `a_7` in BSB22 Figure 7) across Section 4 conventions, Remark `horizonall`, and Appendix B (removing `need_shield` from the fluent list); disclosed in Section 5 that the verifier's `H_D` check encodes `D <= win_end` rather than an independent event-level simulation.
- Disclosed the time-0 clock shift relative to KS16 (timestamps from 1) and BSB22 Figure 7 (external events at time 1) in Section 4, added `under the conventions of Section 4` in the Abstract, and clarified the alternative `cheap(1)` state-2 timing remark under the event reading (noting the persistent-fluent alternative `k* = 3` at `D = 2`).
- Closed the converse sentence at the end of Theorem 1's proof by connecting `R = empty` to the invariant suffix `tau` with `k = 0` and part (1), and added the explicit eligibility note before the extension characterization.
- Added a contrast paragraph in Section 2 against BSB22 Section 2.1.1's independence assumption for concurrent events.
- Moved Remark `a decision model` (`rem:pcrit`) from Section 4 to Appendix A.
- Aligned `README.md` with the Lean certificate header (`Init-Only; no Mathlib required`), fixed Appendix A wording (`All three Python programs`, `Section 2`), added BSB22 postconditions (`a_3` terminates `p`, `a_8` initiates `q`) in Appendix B, added the `.org` URL to the Page 1 author block, and cleaned `pdfkeywords` / `Keywords`.
- Updated version metadata to `1.0.4` (`Concept DOI: 10.5281/zenodo.24989610`, `Previous version (v1.0.3): doi:10.5281/zenodo.25548588`, placeholder DOI `10.5281/zenodo.25618320`). The Python verification scripts and Lean certificate are unchanged from v1.0.3 and were not re-executed in this delta round.

## Version 1.0.3 (2026-12-23)

Changes since 10.5281/zenodo.25267558 (post-release review):
- Corrected Section 3 Mode II synchronized joint commit example, comparison table, and Appendix B: the cost-minimizing valid pair is `(b_wait(1), a_fast(2))` at total cost `3` (`(b_work(1), a_safe(2))` also succeeds at cost `4`).
- Updated `verification/successor_checks/verify_v13_kelps_multiagent_hka.py` to enumerate all 4 Mode II action pairs and check minimum total cost.
- Corrected the induction invariant in the proof of Theorem 1 (parts (2)--(3)) to track the last initiation of each fluent in the suffix.
- Corrected the persistence argument in the proof of Remark 4 (`need_shield` holds from state `D` on; constraint instances are `t >= D - 1`, violated first at `t = D - 1`).
- Corrected the accepted-schedule counts for the [BSB22] example in Appendix A and Appendix B (`48` accepted `a6` schedules plus `12` preferred `a4+a7` schedules; `24` rejected `a3+a7` pairs).
- Numbered equation `(1)` for `X_AB, X_BA`, clarified Lean and independent-script coverage in Remark 4 and Appendix A, and aligned author/DOI metadata (`Concept DOI: 10.5281/zenodo.24989610`, `Previous version (v1.0.2): doi:10.5281/zenodo.25267558`), 4-part `Open Questions`, `Acknowledgments`, and `CITATION.cff`.

## Version 1.0.2 (2026-12-16)

Changes since 10.5281/zenodo.25261282:
- Bumped release version metadata from 1.0.1 to 1.0.2 and set the single placeholder DOI `10.5281/zenodo.25548588` with `Previous version: 10.5281/zenodo.25261282`.
- Added `CITATION.cff` and `CHANGELOG.md` and regenerated `SHA256SUMS`.
