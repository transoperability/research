# Changelog

## Version 1.0.5 (2026-12-26)
- Synchronized package version metadata to `1.0.5` across folder name (`SELF-25469537-WR0_1.0.5`), `paper/main.tex`, `README.md`, `CHANGELOG.md`, and `RUN_RECORD.txt`; omitted own-version DOI line and listed `v1.0.3` (`10.5281/zenodo.25547331`) and `v1.0.4` (`10.5281/zenodo.25623700`) under prior release archives with Concept DOI `10.5281/zenodo.25522186`.
- Added reproducible figure script `paper/make_fig_wr0.py` (`pathlib.Path`, zero `import os`) generating `paper/fig_wr0.png` directly from `slice_stats_wR0`.
- Corrected Section 2, Remark 1 (`w_L = 3, p_L = 6`): removed erroneous `"(24 - 7 = 17)"`, recorded `max_q |G_{I,q}| = 1` at `m = 12` and `max_q |G_{I,q}| = 3` at `m = 24`, quasi-period `3p_L - 1 = 17` (`m = 18..24` repeats `m = 1..7`), and singleton spikes `8, 23, 38` at `m = 12, 29, 46` (outside the certified gates).
- Expanded `verification/verify_self_25469537_wr0.py` gates to cover Figure 1 ranges: `G1` `p_L in {5..12}, m <= 4*p_L` (`272/272`), `G2` `p_L in {5..10}, k <= 8` (`48/48`), `G3` `p_L in {5..10}, k <= 6` (`270/270`), total `590/590`; added strict CLI argument validation (`--bogus` exits `2`).
- Added explicit `K(S)`, least-nonnegative representative definitions, and slice equivalence `G_I(S) = {r : a_r in tr(K(S)), a_r not in I(S)}` in Section 1; cited `HHS20` Theorem 3.2 shifted-family eventual periodicity to scope the contribution.
- Standardized `"nearly Gorenstein"` terminology, added `www.transoperability.org` to the page-1 author block, and removed non-topical `pdfkeywords`.

## Version 1.0.4 (2026-12-25)
- Metadata/DOI repackaging only (no changes to Theorems 1–2, Corollary 1, Tables 1–3, Figure 1, or `verification/verify_self_25469537_wr0.py`; 184/184 checks unchanged from `1.0.3`).

## Version 1.0.3 (2026-12-23)
- Post-release review update: corrected Section 2, Remark 1 to remove the erroneous transient claim for `w_L = 4` (`p_L = 6`), noting that the exact period-11 pattern already holds from `m = 1` on the scanned range (`9, 5, 1, 0, 0, 0, 18, 14, 11, 11, 11` on `m = 1, ..., 11`, repeating on `m = 12, ..., 22`).
- Fixed the manifest filename reference in `README.md` (`SHA256SUMS.txt` -> `SHA256SUMS`).
- No changes to Theorems 1–2, Corollary 1, Tables 1–3, Figure 1, Section 4 (Open Questions), or `verification/verify_self_25469537_wr0.py` (all 184/184 pure-integer checks unchanged).

## Version 1.0.2 (2026-12-22)
- Post-release review update: updated the related-work label in `README.md`.
- Post-release review update: tightened Abstract wording (`resolve`/`sharp` -> `certify ... on the tested grid` / `parity contrast`).
- No changes to Theorems 1–2, Corollary 1, Remark 1, Tables 1–3, Figure 1, Section 4 (Open Questions), or `verification/verify_self_25469537_wr0.py`.

## Version 1.0.1 (2026-12-22)
- Post-release review update: restructured Section 4 (Open Questions) into the four explicit parts (Settled, Open, Decisive step, Start here) before Acknowledgments and References.
- No changes to Theorems 1–2, Corollary 1, Remark 1, Table 1–3 data, Figure 1, or `verification/verify_self_25469537_wr0.py` (all 184/184 pure-integer checks unchanged).

## Version 1.0.0 (2026-12-22)
- Initial release certifying exact periodicity for `w_L = 2` (90/90) and quasi-periodicity with resonant singleton spikes for `w_L = 1` (94/94) along `w_R = 0`.
