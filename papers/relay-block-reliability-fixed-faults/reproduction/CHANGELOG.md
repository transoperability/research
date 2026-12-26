# Changelog

## 1.1.4 (2026-12-24)

- Section 4: explicitly defined what it means for a block to survive at prefix time `t` (none of its relays among the first `t` failures, matching `F ∩ B_i ≠ ∅`).
- Section 5: updated Reproduction and Version History to cover all three verifiers and Versions 1.1.2–1.1.3; deduplicated `README.md` commands and listed all three scripts under Files.
- References: removed an erroneous DOI from Barlow and Proschan (1975).
- Verifiers: updated `verification/verify_table1_tv.py --negative-check` to compute `pinv` and `tv` dynamically at `(2,3)`, and added unknown CLI flag rejection (exit code `2`) to all three verification scripts.
- Metadata: added concept DOI `10.5281/zenodo.25072817` and previous-version DOI `10.5281/zenodo.25561585` to `CITATION.cff` and aligned p. 1 author header (`https://www.transoperability.com/` and `https://www.transoperability.org/`).
- All theorems, proofs, probability formulas, and Table 1 entries remain unchanged.

## 1.1.3 (2026-12-23)

- Added `--negative-check` handling to `verification/verify_table1_tv.py`, returning exit code `1` with explicit rejection message (`NEGATIVE_CHECK_REJECTED: pinv(2,3)=5/12 != tv=3/10`).
- Aligned version and previous-version DOI metadata across `paper.tex`, `README.md`, and `CITATION.cff` (`v1.1.2` = `doi:10.5281/zenodo.25554713`; `v1.1.1` = `doi:10.5281/zenodo.25547996`), removing the stale `25535463` reference.
- Mathematical results and the other two verification scripts (`verify_relay_blocks.py`, `verify_run_length.py`) are unchanged.

1.1.2 — 2026-12-23
- Post-release review fix in Section 4, Table 1: corrected `TV(P, Q)` in row `(2, 2)` from `1/3` to `1/4` and in row `(3, 4)` from `2/15` to `1/7`. All theorems, proofs, and other table entries remain unchanged (`p_inv` now strictly exceeds `TV(P, Q)` in every row of Table 1).
- Added pure-rational Table 1 verifier `verification/verify_table1_tv.py`.
- Removed placeholder DOI line from `CITATION.cff`, updated version metadata to `1.1.2`, and refreshed root `SHA256SUMS`.

## 1.1.1 — 2026-12-23
- Defined the first different-block failure index J and the initial run length T=J−1 separately in Theorem 4.3; restricted the displayed tail formula to 1 ≤ j ≤ N. No probability formula or conclusion changes.
- Added the exact run-length verifier and a small negative control.

## 1.1.0 — 2026-12-22
- Retained Theorem 2.1 and Proposition 3.1 from Version 1.0.0 (`doi:10.5281/zenodo.25072818`).
- Added Section 4: involution coupling across the full failure history under uniform failure order without repair.
- Proved exact strict-improvement frequency `(b - a + 1)(a + b) / [a * b * (b + 1)]` under the involution coupling (Proposition 4.2) and separated it from the two-block minimum total variation distance `TV(P, Q)` (Theorem 4.3; `3/10` vs. `5/12` at `a = 2, b = 3`).
- Proved exact expected duration of the unit survival gain `(a + b + 1) * [1/(a(a+1)) - 1/((b+1)(b+2))]` (`7/10` at `a = 2, b = 3`) and full `M`-relay scaling (Proposition 4.4).
- Added Table 1, expanded literature citations, four-part Open Questions, and `verification/verify_relay_blocks.py`.

## 1.0.0 — 2026-12-11
- Initial release (`doi:10.5281/zenodo.25072818`): exact generating-function identity, unit-transfer theorem, and majorization extrema under admissible bounds.
