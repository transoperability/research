# Changelog

## 1.0.5 — 2026-12-25
- Corrected the Gadagkar citation in Section 2, Acknowledgements, References, and `raw/REPORT.md`: the lower bound `R_ord(K_k, AP_4) >= ceil(7k/2) - 3` (`k >= 2`) belongs to Conjecture 4.22 (complete graph `K_k`), not Conjecture 4.13 (`MC_k`, which predicts `3k - 1` at `l = 4`). Updated author name to Rajath Gadagkar and title to *Exact upper bound for R_cyc(NM_4, MP_l) and matching lower bound for R_ord(K_k, AP_4)* (`aiXiv:2612.03481`).
- Added the missing bibliography entry for Gerloski (28 November 2026; cited in Wu) and linked it from the Introduction.
- Added strict command-line argument validation to both `verification/verify_ordered_ramsey_mc_ap_20261203.py` and `verification/verify_ordered_ramsey_mc_ap_v2.py` so any unexpected argument exits with code `2`.
- Added the two-line direct forest/bipartite proof of `R_ord(K_k, AP_3) = 2k - 1` in the Section 4 remark and linked the hand checks for `M_k`, `R_{3,4}`, and `B_{3,4}` in the Proposition 1 proof.
- Clarified arithmetic-only scope in `verification/lean_scope.md`, standardized URL and monospace formatting, updated project links on page 1 to include both `.com` and `.org`, and trimmed keywords to math and project terms.

## 1.0.4 — 2026-12-24
- Corrected attribution in the abstract, introduction, acknowledgements, `DISCOVERY.md`, and `raw/REPORT.md`: Conjectures 4.13 and 4.22 originate with Bašić, Damnjanović, Stevanović and Stošić (`arXiv:2604.16188v1`, April 2026) and are listed as open in Table 1 of Kucheriya, Petr and Yan (`arXiv:2611.08375v1`, November 2026). Clarified the prior status of the `l=3` identity (following from Theorems 4.18 and 4.24 of Bašić et al. via reversal and color swap as noted by Gadagkar `aiXiv:2612.03481`, proved by hand by Gerloski, and formalized in Lean by Wu) and noted Kim's general lower bound (`doi:10.5281/zenodo.24626508`).
- Clarified that `M_k` is a cyclic rotation `j -> (j-2) mod N` of Bašić et al. Theorem 4.6 (Kucheriya–Petr–Yan Lemma 2.5 for cyclic Ramsey numbers), that ordered Ramsey numbers are not invariant under cyclic rotation, and that both `M_k` and the unrotated blocks `{{2i,2i+1}}` avoid both patterns for the same direct reason proved in Section 4.
- Moved Acknowledgements, Use of AI tools, and References after Section 4 (before Appendix A).
- Defined search nodes and pruned branches explicitly so `red-pruned + blue-pruned = nodes + 1`, added the non-`-O` v2 replay command, refreshed `RUN_RECORD.md`, added references to Balko–Cibulka–Král–Kynčl (2020), Balko (2025), and Gadagkar (2026), listed Wu's four exact cells, added the hand-checkable triangle-free red complement proof for `B_{3,4}` and degree-4 distribution (`9` at `0`, `3` at `1`), and noted the `R_ord(K_k, AP_3) = 2k-1` corollary via reversal.
- Minor cleanup in `verification/verify_ordered_ramsey_mc_ap_v2.py` (removed duplicate `pure-integer` in docstring; printed `sols` and `ub_nodes` dynamically) and noted Lean `4.35.0`.

## 1.0.3 — 2026-12-15
- Released as 1.0.3: version 1.0.2 was already published (10.5281/zenodo.25229105); this is candidate 1.0.2-rc3 under the next version number.
- Paired explicit lower-bound avoiding colorings with exhaustive upper-bound pruning certificates for all three finite cases `(3,3)`, `(4,3)`, and `(3,4)`.
- Added structural analysis of the `N=7` avoiding colorings for `(3,4)` (all 12 solutions have 11 blue edges and 10 red edges, with degree sequence `(4,3,3,3,3,3,3)`), plus canonical witness `B_{3,4}` in `witnesses/ordered_witnesses.json`.
- Added pure-integer verifier `verification/verify_ordered_ramsey_mc_ap_v2.py` (36 checks, verified identically under `-I -B` and `-I -B -O`).
- Clarified control-case comments in `verification/verify_ordered_ramsey_mc_ap_20261203.py` to standard terminology (`Positive control` / `Negative control`), updated PDF metadata, `CITATION.cff`, project URLs, and citation of Wu (2026).

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-04
- First public release.
