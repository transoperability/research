# Changelog

## 1.4.2 (2026-12-26)
- **Metadata & header (actual `paper.tex` fix):** Removed `B2AGI`, `Transoperability`, `Theory of Transoperability`, and `ToT` from `pdfkeywords` (verified via `pdfinfo`), added `https://www.transoperability.org/` alongside `https://www.transoperability.com/` on page 1, removed the own-version DOI line and its non-clickable link macro, bumped date to `December 26, 2026` and version to `1.4.2` (previous version: `doi:10.5281/zenodo.25634025`), and aligned AI disclosure wording verbatim.
- **Unconditional cyclic upper-bound witnesses:** Added `check_cyclic_upper_bounds` (`build_cyc_plus`) to `verify_q6_row16.py` and `verify_q6_row17.py` audit modes confirming `(12,18)=27`, `(16,16..18)=29..31`, `(17,17..18)=31..32`, and `(18,18)=33`. Updated Abstract, §1 item 2, Table 2 caption, §4, Open Question 1, and `README.md` to state that upper brackets are unconditional and equality is conditional only on the stored-table lower-bound searches.
- **CLI wording:** Clarified in §4 and `README.md` that only `verify_q6_row16.py` and `verify_q6_row17.py` enforce `--case` validation and `--negative`; the four carried-forward checkers take no arguments.
- **Re-execution & packaging:** Re-ran `row16`/`row17` audit modes (`-I -B` and `-I -B -O`, byte-identical), `--negative` (exit 1), and `--case bogus` (exit 2); refreshed logs, PDF (`min-lcs-q6-row17-1.4.2.pdf`), `CITATION.cff`, and `SHA256SUMS`.

## 1.4.1 (2026-12-25)
- **Token honesty (CRITICAL):** Replaced `INFINITE_RAY_PROVED` / `100PCT_CLOSED_UNCONDITIONAL` / `UNCONDITIONALLY_*_OPEN` tokens across all six verifiers and carried-forward logs with finite-range, table-conditional tokens (`FINITE_RAY_SEGMENT_*_CHECKED`, `*_REL_TABLE`, `ROW_16/17_VALUES_STORED_NOT_SEARCHED_IN_AUDIT_MODE`).
- **Strict CLI & negative controls:** Added `--negative` mutation checks (exit `1` on tampered `T15[15][18]` / `T16[16][18]`) and rejected unknown `--case` arguments with exit `2` in `verify_q6_row16.py` and `verify_q6_row17.py`. Re-executed both audit modes in dual mode (`-I -B` and `-I -B -O`, byte-identical).
- **Honest scope & provenance:** Reframed Abstract, §1, and §3 to lower bounds relative to stored tables; noted that matching upper-bound witness pairs, the table generator script, and row 16/17 full-search logs are not bundled.
- **Concept DOI & Builds on:** Corrected Concept DOI from `25458204` to `10.5281/zenodo.25458203`; added lineage citations (Chvátal–Sankoff 1975, Levenshtein 2001, Tiskin 2015), `has_witness` DP explanation, `s_2` lexicographic index note, and one-line saturation proof.
- **Metadata hygiene:** Updated header (`.com · .org`, `December 25, 2026  Version 1.4.1`), cleaned topical `pdfkeywords`, renamed PDF to `min-lcs-q6-row17-1.4.1.pdf`, updated `CITATION.cff`, and refreshed `SHA256SUMS`.

## 1.4.0 (2026-12-22)
- Added `verify_q6_row17.py` and captured audit log `verify_q6_row17.log`.
