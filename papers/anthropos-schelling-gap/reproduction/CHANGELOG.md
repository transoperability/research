# Changelog

## 1.0.7 — 2026-12-24
- Corrections following post-release review of v1.0.6 (`doi:10.5281/zenodo.25548778`):
  - **Page 1 author block & metadata:** Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1 (bringing the manuscript into alignment with the v1.0.6 changelog), labeled Concept DOI `10.5281/zenodo.24704421` and previous version (v1.0.6) `doi:10.5281/zenodo.25548778`, updated `CITATION.cff` (`version: "1.0.7"`, `type: article`, placeholder DOI `10.5281/zenodo.25602389`, omitted `date-released`), and cleaned PDF/package keywords.
  - **Section 1 (Theorem 2 lower-bound status):** Clarified that Section 6 of Gairing–Vetta–Zhao computes the plateau upper-bound cost `(1/8) eps^2 opt` on Figure 6 without giving a lower-bound proof, and noted that Proposition 1 shows Figure 6 itself cannot witness such a lower bound under unrestricted continuous replacements.
  - **Section 1 (Introduction consistency with Section 5):** Replaced the stale sentence stating that sharp coefficients under slope/shape restrictions remain open with the exact Figure 6 results of Proposition 5 (`L`-Lipschitz, `L >= 1`: `eps^2 opt / (8(L+1))`) and Proposition 6 (concave `g_1`, `g_2 = 0`: `(sqrt(2) - 1) eps opt`), leaving open only the uniform rudimentary coefficient on general instances.
  - **Abstract:** Specified the range `0 < delta <= 1` for the rudimentary floor cost `delta^2 / 2 -> 0`.
  - **Section 5 (Proposition 6 proof):** Explicitly stated the sign intervals of `d(s) = g_1(s) - (1-s)` on `[0, s_*]` and `[s_*, 1]` and noted why `g_1(0) < 1` in the remaining case.
  - **Appendix A.5.2 (5/8 policy proof sketch):** Explicitly noted `u_i <= 1` after normalization (since `max_i u_i <= N`).
  - **Appendix A.5.3:** Deleted the redundant subsection repeating Proposition 6 under the heading for unchecked computations.
  - Note: In the v1.0.5 changelog entry below, the added Figure 6 propositions are numbered Propositions 5 and 6 in the current manuscript.
- All four Python verifiers and all three Lean 4 files are preserved unchanged from v1.0.6.

## 1.0.6 — 2026-12-23
- Correction following post-release review of v1.0.5 (`doi:10.5281/zenodo.25267923`):
  - Section 5, proof of Proposition 5 (first case): replaced `g_1(s)-(1-s) >= max{0, eta-(L+1)(1-s)}` with `|g_1(s)-(1-s)| >= max{0, eta-(L+1)(1-s)}`, adding the one-line justification that `g_1(s)-(1-s) >= eta-(L+1)(1-s)` for every `s in [0,1]` and `|a| >= max{0, b}` whenever `a >= b`.
- House metadata alignment: updated Page 1 author block with both official URLs, explicitly labeled previous version (v1.0.5) `doi:10.5281/zenodo.25267923`, standardized `Acknowledgments.` wording, and updated `CITATION.cff` (`type: article`, placeholder DOI, omitted `date-released`).
- Removed `verification/__pycache__/` from the release archive.

## 1.0.5 — 2026-12-15
- Closed both open questions on Figure 6 in Section 5 (`Proposition 4` and `Proposition 5`):
  - Proved the sharp `L`-Lipschitz (`L >= 1`) lower bound `eps^2 * opt / (8 * (L + 1))` for all nonnegative `L`-Lipschitz pairs `(g_1, g_2)` securing `eps * opt` at every stay-on-tie Nash equilibrium, attained by the Proposition 1 ramp at `delta = eps / (4 * (L + 1))`.
  - Proved the sharp concave lower bound `(sqrt(2) - 1) * eps * opt` for all concave nonnegative `g_1` (with `g_2 = 0`), attained uniquely by the affine replacement `g_1*(s) = (1 - (sqrt(2) - 1) * eta)(1 - s) + eta * s`.
- Added pure-integer/rational dual-mode verifier `verification/verify_lipschitz_and_concave_fig6_20261215.py` (AST 6-tuple `(0,0,0,0,0,0)`, `-I -B` vs `-I -B -O` 0-byte diff).
- Updated `paper/main.tex` (`hidelinks`, 2-pass `pdflatex` 0 warnings / 0 overfulls) and `CITATION.cff` / `README.md` / `RUN_RECORD.md`.

## 1.0.4 (2026-12-13)
- Added Section 3.1 (Proposition 2, Example 3, Table 2) comparing vanishing positive investment cost (c -> 0+) against zero cost from the start (c = 0) under stay-on-tie and move-on-tie equilibrium rules.
- Added pure-integer dual-mode verifier `verification/verify_vanishing_cost_tiebreak.py` (0 float, 0 assert, 0 division).
- Aligned page-1 metadata (B2AGI · TRANSOPERABILITY, common 4 keywords, homepages, pdftitle/pdfauthor).

## 1.0.3 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.2.

## 1.0.1 — 2026-12-05
- Lean 4 sources shipped at proof_files/C1, C2 and C3/Proof.lean, with digests equal to the LEAN_LINE RESULT.json lean_sha256 values. The two standalone blocks printed in Appendix C are now shipped at verification/replay_schelling_checks.py and verification/quadratic_and_ramp_witnesses.json, byte-identical to their printed digests c069d20f... and 67e4e96b.... Appendix B rewritten: shipped paths and replay commands printed, author-reported framing removed, Lean-grid versus Python-grid caveat kept.

