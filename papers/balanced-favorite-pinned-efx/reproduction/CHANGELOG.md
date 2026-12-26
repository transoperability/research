# Changelog

## 1.0.9 (2026-12-26)

Revisions following review of v1.0.8 (`doi:10.5281/zenodo.25638759`; Concept DOI `doi:10.5281/zenodo.24706570`):

- **Prior-art update (CRITICAL — Li `arXiv:2612.36871v1`, 22 Dec 2026)**: Added citation to Yaqiao Li's preprint *EFX exists for four agents along a cycle or at most ten goods* (`arXiv:2612.36871v1`, partially computer-assisted, not yet independently verified) in the bibliography and updated the Abstract, Introduction, Section 6 (Remaining questions), `PREDICTIONS.md`, and `certificates/mapping_efx4_m10_v1.md` accordingly, keeping unbounded `m` open.
- **Page 1 and metadata alignment**: Added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` in the Page 1 author block of `paper/main.tex`, removed the self-DOI line on Page 1 (retaining Concept DOI `10.5281/zenodo.24706570` and previous version v1.0.8 `10.5281/zenodo.25638759`), updated `pdfkeywords` to match the paper's topic and affiliation, deduplicated the archive DOI line in `README.md`, updated `CITATION.cff` to `version: "1.0.9"` (omitting self-DOI prior to deposit), and refreshed `RUN_RECORD.md` for v1.0.9 without duplicate release sections.
- **Bibliography cleanup**: Removed the uncited reference whose DOI pointed to this paper's own baseline v1.0.1 record (`10.5281/zenodo.24978739`) instead of the external Lean 4 record.
- **Scope clarification and witness polish**: Added a one-sentence clarification after Proposition 5 distinguishing EFX/EFX0 existence equivalence over general profiles from fixed-profile membership under zero-valued goods; updated `PREDICTIONS.md` items 1 and 3 to match Theorems 1–3; converted the docstring of `enumerate_canonical_census` in `witnesses/verify_efx4_m10_20261201.py` to a raw string to eliminate a Python `SyntaxWarning`.

## 1.0.8 (2026-12-23)

Revisions following post-release review of v1.0.7 (`doi:10.5281/zenodo.25554857`; Concept DOI `doi:10.5281/zenodo.24706570`):

- **Verification appendix (exploratory probe separation)**: Prefixed the unarchived random-probe bullet (`2,000` / `20,000` probes, `171` iterations) in Appendix A (`\S`Verification) with `[Exploratory, not used in any theorem; inputs not archived]` so it is explicitly separated from theorem-supporting exhaustive checks.
- **Metadata & house block**: Removed stale keyword metadata from `paper/main.tex` (`pdfkeywords` and visible `Keywords` line) and `CITATION.cff`; updated Page 1 author block to include both `https://www.transoperability.com/` and `https://www.transoperability.org/`; updated `CITATION.cff` (`version: "1.0.8"`, placeholder `doi: "10.5281/zenodo.25638759"`, `type: article`, omitted `date-released`).
- **Unchanged**: All theorems, proofs, and all six witness scripts under `witnesses/` remain byte-identical to v1.0.7.

## 1.0.7 — 2026-12-23 (post-release review of 1.0.6)

- **Proposition 2 proof (`paper/main.tex`):** Replaced the overly strong converse claim `v_j(B_j) >= v_j(j)+1` (which fails for `j=1` when `pi(1)=5` in 6 of the 18 allocations) with the exact inequalities holding for all 18 allocations (`v_j(B_j) >= v_j(j)+1` for `j in {0,3}\setminus{k}`, `v_1(B_1) >= v_1(1)=1`, `v_2(B_2)=4` when `k != 2`) and explicit bounds for `g in B_k` and `g in B_{j'}`.
- **Proposition 6 proof (`paper/main.tex`):** Corrected the one-sided bound direction from `|B_j \ {g}| - |B_i| <= m-5` to `|B_i| - |B_j \ {g}| <= m-5` (so `|B_j \ {g}| - |B_i| >= -(m-5)`), ensuring that every violation of size at least `m-4` in `(m-4)M^{(m)}` survives adding `1` to every entry.
- **Front-matter and metadata alignment:** Updated Page 1 author block with both websites, Concept DOI (`10.5281/zenodo.24706570`), and Previous version (v1.0.6: `10.5281/zenodo.25535162`); updated `CITATION.cff` (`version: "1.0.7"`, `type: article`, omitted `date-released`); cleaned historical draft labels in `paper/main.tex` and `CHANGELOG.md`.
- **Unchanged artifacts:** All six verification scripts in `witnesses/`, `witnesses_efx4_m10.json`, and `certificates/` are preserved byte-identical from v1.0.6.

## 1.0.6 — 2026-12-15
- Added Theorem 3 (`thm:m7-bin-min-cover`) in Section 6: proved that over the binary nonincreasing subcone `D_7^bin` (`8^4 = 4,096` profiles), no `4`, `5`, or `6` of the `4^7 = 16,384` complete allocations cover `D_7^bin` (forcing at least `7` allocations for any cover of `D_7`, a strict jump from `4` at `m=6`), and exhibited an explicit inclusion-minimal `7`-allocation cover `H_7` with unique witnesses.
- Added pure-integer dual-mode verifier `witnesses/verify_m7_binary_min_cover_20261215.py` (AST 6-tuple `(0,0,0,0,0,0)`, `-I -B` vs `-I -B -O` 0-byte diff).
- Rebuilt `paper/main.pdf` (2-pass `pdflatex`, 17 pages, 0 warnings / 0 overfulls) and updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`.

## 1.0.5 — 2026-12-15
- Added Theorem 2 (`thm:m6-global-min`) in Section 6: proved that no set of fewer than four complete allocations (across all `4^6 = 4,096`) can cover `D_6`, establishing `4` as the global minimum cover cardinality via the four-profile obstruction `{W_0, W_1, W_2, W_3}`.
- Added Corollary 2 (`cor:census-general`) in Section 4: closed-form canonical branch and cube counts `C(m)` for all `m >= 4`.
- Added Corollary 3 (`cor:pos-switch-general`) in Section 6: extended positive-value EFX to all `m >= 10` (`1,152 * 4^(m-10)` favorite-pinned allocations with balanced shapes surviving for every `m >= 10`).
- Added pure-integer dual-mode verifier `witnesses/verify_global_min_cover_and_general_m_20261215.py` (AST 6-tuple `(0,0,0,0,0,0)`, `-I -B` vs `-I -B -O` 0-byte diff).
- Removed legacy badness suppression directives from `paper/main.tex`, fixed `README.md` backticks, and rebuilt `paper/main.pdf` (2-pass `pdflatex`, 16 pages, 0 warnings / 0 overfulls).

## 1.0.4 — 2026-12-15
- Added Proposition 6 (`prop:strictly-positive`) in Section 5: proved that for all `m >= 10`, the strictly positive profiles `M_+^(m) = (m - 4)M^(m) + 1_{4 x m}` and `M_+_strict^(m) = 2M_+^(m) + I_diag` (where `EFX_0` and positive-value `EFX` coincide) admit only the `12` favorite-pinned `EFX_0` allocations from Corollary 1 satisfying `pi(1) != 5` (`k`-counts `2, 4, 4, 2`), all of shape `(2, 2, 2, m - 6)`.
- Added pure-integer dual-mode verifier `witnesses/verify_strictly_positive_obstruction_20261215.py` (AST 6-tuple `(0,0,0,0,0,0)`, `-I -B` vs `-I -B -O` 0-byte diff).
- Rebuilt `paper/main.pdf` (2-pass `pdflatex`, 0 warnings / 0 overfulls) and updated `CITATION.cff`, `README.md`, `RUN_RECORD.md`.

## 1.0.3 — 2026-12-14
- Added Section 5 (`sec:extensions`) with Proposition 5 (`prop:efx-pos-switch`) and Theorem 1 (`thm:m6-cover`).
- Proposition 5 (`prop:efx-pos-switch`): switching from `EFX_0` (any-good removal) to positive-value `EFX` restores `1,152` favorite-pinned fair allocations for `M` and `M_strict`, including `528` of balanced shape `(2,2,3,3)` (with explicit witness `({0,4,5},{1,6,7},{2,9},{3,8})`).
- Theorem 1 (`thm:m6-cover`): resolves the six-good full-region coverage question analytically, proving that just four allocations `H_4 = {A_5, A_8, A_{11}, A_{12}}` from the twelve-partition witness set form an inclusion-minimal cover of the entire nonnegative additive nonincreasing cone `D_6` (removing both bounded-integer and `v_i(1) > v_i(2)` restrictions).
- Added pure-integer verifier `witnesses/verify_m6_cover_and_efx_switch_20261214.py` (`-I -B` and `-I -B -O` identical).
- Applied `\usepackage[hidelinks]{hyperref}` in `paper/main.tex`.

## 1.0.2 — 2026-12-14
- Added Proposition 2 (`prop:pinned-classification`): elementary, search-free structural classification of all `4,096` favorite-pinned allocations of `M` and `M_strict`, proving that exactly `18` are `EFX_0` (`k`-counts `4, 4, 6, 4`), all of shape `(2,2,2,4)`.
- Recorded exact shape distributions across all `4^10` complete `EFX_0` allocations for `M` (`(1,2,2,5): 288`, `(2,2,2,4): 2,724`, `(2,2,3,3): 1,392`) and `M_strict` (`(1,2,2,5): 46`, `(2,2,2,4): 790`, `(2,2,3,3): 480`), showing `(2,2,3,3)` is feasible when unpinned and obstructed by pinning favorites.
- Added Corollary 1 (`cor:threshold`): deleting good `8` yields `18` favorite-pinned `EFX_0` allocations of balanced shape `(2,2,2,3)` at `m = 9`, whereas appending `m - 10` all-zero goods forces shape `(2,2,2,m-6)` and obstructs balanced favorite-pinned shapes for every `m >= 10`.
- Added pure-integer verifier `witnesses/verify_pinned_classification_20261214.py` (`-I -B` and `-I -B -O` identical).
- Updated metadata (`pdftitle`, `pdfauthor`, `Keywords`, author homepages) and replaced `xurl` with `url`.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-01
- First public release.
