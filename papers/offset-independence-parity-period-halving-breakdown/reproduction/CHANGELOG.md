# Changelog

## 1.0.5 (2026-12-25)

- **CRITICAL — Closed remaining certification gap (Gate 11):** Added Gate 11 to `verification/verify_offset_independence.py` certifying (a) the Open Question 3 drop at `(w,d) = (5,17)` (`colen(2)=12 -> colen(3)=8`), (b) Remark 1 `max(mu)` location exclusivity at `(3,17)` (`k = 9, 11`) and `(4,22)` half-period (`k = 4, 9`), and (c) the introductory example `(w,d,a) = (1,3,2)` (`colen(p=1)=0`, `colen(p=5)=2`). Updated Abstract, At a Glance, Remark 1, Section 3, and Table 2 to reflect `Gates 1--11` (`11/11 PASS`, `--negative`: `0/11 PASS`).
- **README alignment:** Updated reproduction commands and expected tokens (`SUMMARY: 11/11 PASS` and `SUMMARY: 0/11 PASS`), updated date to December 25, 2026, added expected runtime note, removed stale `1.0.2`/`1.0.3` DOI lines, and replaced with `Concept DOI: 10.5281/zenodo.25467862` and `Previous public version (1.0.4): 10.5281/zenodo.25616338`.
- **PDF metadata fix:** Removed remaining non-domain tags (`B2AGI, Transoperability, Theory of Transoperability, ToT`) from `pdfkeywords` in `paper/main.tex` to match the version 1.0.4 changelog entry.
- **Exposition & references:** Added the `d` width-shifts explanation in Section 1 connecting to Question 3.1 of Herzog--Hibi--Stamate (2021) and added Herzog--Stamate (2014, *J. Algebra* 418, 8--28, `arXiv:1308.4644`) for Vu's width-periodicity theorem; added a two-line minimality justification for the periods in Theorem 2(1)--(2); noted direct-computation observations (marked unproved) in Open Questions 1 and 4.

## 1.0.4 (2026-12-25)

- Added Gate 10 to `verification/verify_offset_independence.py` certifying exact rotated Table 1 profiles (all 7 core branches), all stated `max(mu)` values (`(4,14)=10`, `(3,17)=14`, `(4,22)=15`, `(5,17)=22`), the `(3,11)` midpoint (`colen(7)=15, mu(7)=14`), and the universal `m=1` flat condition (`mu(k) == 2w+2` iff `colen(k) > 0`, and `mu(k) == 1` iff `colen(k) == 0`).
- Enforced strict CLI argument validation in `verify_offset_independence.py` (unrecognized flags exit with code `2`).
- Aligned Abstract, At a Glance, Remark 1, Section 3, and Table 2 with Gates 1--10.
- Clarified Section 1 scope for the mod-`2w` congruence law (observed at `p=T, 2T` on the grid of Theorem 1, conjectured for `p >= T`) and `w=2` triangle observations, and added the shifted-family link to Question 3.1 of Herzog--Hibi--Stamate (2021).
- Updated `HHS2020` to the published journal citation (*Semigroup Forum* 103 (2021), 550--566, `doi:10.1007/s00233-021-10205-x`).
- Defined `sigma(w,a,d)` in the Abstract, simplified Theorem 1 wording, added the 1-line proof of triangle failure from the ramp formula, moved the `(5,17)` Gate 9 note to Remark 1, added `(5,17)` drop `4` to Open Question 3, and removed internal tags from PDF `pdfkeywords`.

## Version 1.0.3 (December 23, 2026)

Revisions applied following external scholarly audit of Version 1.0.2 (`doi:10.5281/zenodo.25553630`):

- **CRITICAL — Gate 9 added to cover all claimed extended branches:** Added Gate 9 to `verification/verify_offset_independence.py` directly certifying `(w, d) = (3, 17)` (`T = 20`, 1 zero, full-period palindrome, initial ramp `7k` for `0<=k<=3`, `max mu = 14 > 9` at `k = 9, 11`, midpoint `k = 10` with `colen = 23, mu = 9`), `(4, 22)` (`T = 26`, 2 zeros, half-period `T_h = 13`, initial ramp `9k` for `0<=k<=3`, `max mu = 15 > 11` at `k = 4, 9`), and `(5, 17)` (`T = 22`, 1 zero, full-period palindrome, initial ramp `6k` for `0<=k<=2`, midpoint `k = 11` with `colen = 23, mu = 22 > 13`). Updated Abstract, At a Glance, Theorem 2(4), Remark 1, Section 3, and Table 2 to reflect `9/9 PASS` (`0/9 PASS`, exit 1 under `--negative`).
- **Lineage & prior-claim scope:** Clarified in Section 1 that the mod-`2w` congruence law was observed in companion exact computations (not proved here in general). Added primary citation `[HHS2020]` (Herzog, Hibi, and Stamate, `arXiv:2008.01428v1`, 2020) linking `colen(tr(S))` to the canonical trace residue.
- **Cross-reference & metadata polish:** Fixed Open Question 3 reference from `Remark 3` to `Remark 1`. Removed non-domain keywords (`B2AGI`, `Transoperability`, `Theory of Transoperability`) and added `MSC 2020: 20M14, 13H10, 13D02`. Renamed top-level archive folder and verifier script to clean public names without legacy internal tags. Updated header to `December 23, 2026 · Version 1.0.3` and retained `Previous public version (1.0.2): doi:10.5281/zenodo.25553630`.

## Version 1.0.2 (December 22, 2026)

- Corrected `[HHS2019]` author list and DOI; clarified finite-grid verification scope in Abstract; removed standalone `ToT` keyword; updated header to Version 1.0.2.

## Version 1.0.1 (December 22, 2026)

- Clarified `mu <= 2w + 3` exception at `(4,14)`, spike location at `(3,17)`, and `w = 1, a = 0` odd-`d` slope wording.
