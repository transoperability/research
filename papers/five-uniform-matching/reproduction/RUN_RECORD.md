
## Version 1.1.8 (2026-12-23) — Post-release review delta
- Fixed one arithmetic/prose typo in Section 9 (`paper/main.tex`, `sec:ladder`): replaced `max(0, 9-10)` and `KK_{3,2}[8] = 9 < 10 = n` with `max(0, 10-10)` and `KK_{3,2}[8] = 10 = n` ("so the g=8 triples force no pairs beyond the n=10 already counted").
- Verified `8 = C(4,3)+C(3,2)+C(1,1) => KK_{3,2}[8] = C(4,2)+C(3,1)+C(1,0) = 10` directly and by brute-force over all `C(20,8) = 125,970` 8-subsets of triples on 6 points (minimum shadow `10`).
- All numerical conclusions (`t_2 = 2,925`, `t_1 = 2,921`, binding tuple, `O_p(715) = 545 - 10p`, required gains, Theorems 1-3) are unchanged.

# Run Record

Version: 1.1.6 (December 2026)
Author: Henry Chan Jung (B2AGI · TRANSOPERABILITY · ORCID 0009-0007-6512-3326)
Previous: 10.5281/zenodo.25379450 (v1.1.5); earlier versions 10.5281/zenodo.25367531 (v1.1.3), 10.5281/zenodo.25339489 (v1.1.1), 10.5281/zenodo.25325834 (v1.1.0), and 10.5281/zenodo.25082789 (v1.0.0).

## Changes in Version 1.1.1

1. `verification/verify_flagship02_sortie339.py`: replaced the NC4 cutoff-sentinel check `u13_margin(714, 55) == -1` with direct recomputed value checks `o55_true == -5`, `o78_true == -235`, and `u13_margin(714, 54) == 5`.
2. `paper/main.tex`: added the affine margin law paragraph (`O(p,714) = 545 - 10p` for `41 <= p <= 129`, maximal interval, single tuple `m=773, q=58, x=714, e=1, n=10, g=8`), updated Open Question 1 target to `c >= 10p - 544` (`c >= 236` for `55 <= p <= 78`), and tightened Section 8 heading to the specified finite branch.
3. Attribution and locator updates: replaced stale Open Question 2 with the weighted-partition recovery question citing J. Lopez (15 December 2026, v1.0.0, CC BY 4.0); corrected Reference [11] title to *Six- and seven-sets with no four pairwise disjoint members*; updated Hou--Hu--Liu locator to Theorem 2.24; replaced Kleitman endpoint citation with Kleitman's theorem [5]; added a priority sentence in Acknowledgments.
4. Build record updated to exact compiled PDF size (`8 pages, A4, 242409 bytes`).

## Build and Verification (Historical v1.1.1 Note)

- Historical record (superseded): the prior line recorded `SOURCE_DATE_EPOCH=1765900000 pdflatex -interaction=nonstopmode -halt-on-error paper/main.tex` (3 passes; 8 pages, A4, `242409` bytes). That line did not describe the deposited v1.1.1 PDF on Zenodo (`10.5281/zenodo.25339489` lineage, record `25339489`).
- Deposited v1.1.1 build (reconciled): `Tectonic/XeTeX (xdvipdfmx 0.1)`, `104,051` B, SHA-256 `a46bdc6ef0459ae8d41693f6ee7d62313787c82794c9b26d67cf6bd3e6c62d17`, `CreationDate 2026-12-17 18:11:35 UTC`.
- DOI line note: the previous-version DOI line is unconditionally present in `paper/main.tex:39` (not conditional on a rebuild).
- Verifiers unchanged from prior dual-mode run (`S339_DIFF=0`, `WT_DIFF=0`).

## Version 1.1.2-rc1 (2026-12-18 KST)
- Base: `1.1.1-rc2` (independent review PASS, 2026-12-17 23:40 KST).
- Added Section 9 (`\label{sec:ladder}`): Hilton--Milner placement family $\mathcal{H}(S',b',X')$, Proposition (`prop:ladder`, seven rungs through $t=1366$ via two-line binomial proof), Corollary (`cor:1366`, $d_{\min}(1366)\le 1366$), Proposition (`prop:noext`, no $(1365,1366)$ one-edge extension), honest lower-bound status pending `Cost.tex` definitional reading check for $k\ge 836$, and $\delta=715$ binding-point anatomy at $(q,x,e)=(58,715,1), m=774, (n,g)=(10,8), t_1=2921, t_2=2925, D[58]=2380$.
- Updated §1 and §2 lineage sentences, tightened Theorem 3 parenthetical label (`\mathrm{HF216} stability closure at n=23, \delta\le 714`), and updated Open questions (1--4).
- Added `verification/f02_upgrade/*.py` (12 scripts). Independently executed:
  - `ladder_verify2.py`: `|H0| = 16781`, center-swap `(1365, 1365)`, non-E `|X'∩E| = 4..0` all `(1366, 1366)`, cover-change `(2875, 2875)` and `(9471, 9471)`.
  - `extension_test.py`: swap control `0/1365`, non-E `0/1366`.
  - `regimes_1366.py`: Case 1a min `1727` (`shadow(137,15,4)=2744`), `h=2` min `1595` at `k=81`, 28-orbit `db==1035` count `0`.
  - `k836_check.py`: 9/9 boundary values OK, min `px=1197` over `[836,1156]`, negative control `k=835` True.
  - `delta715.py` & `delta715_argmin.py`: `O_p(715)=545-10p`, binding point `(q=58,x=715,e=1)`, `m=774`, `(n=10,gg=8)`, `t1=2921`, `t2=2925`, `D[58]=2380`.
  - `verify715.py` (long-running cap=715 search) NOT executed in this run.
- Compiled `paper/main.tex` with 3-pass `pdflatex` (11 pages, A4, `274,283` bytes, 0 errors, 0 warnings).

## Version 1.1.2-rc2 (2026-12-18 KST)
- Archive hygiene update requested on `1.1.2-rc1`:
  - `verification/f02_upgrade/delta715_argmin.py`: replaced hardcoded path with `pathlib.Path(__file__).resolve().parent` so it exits 0 under `python3 -I -B`.
  - `verification/f02_upgrade/candidates.py`: replaced recursive backtracking `dfs` (which hit `RecursionError`) with exact structural `nu <= 3` certificates (3-part intersecting partition for `H(S,b,X)` and pigeonhole check for `A(23)`) plus exhaustive `tau >= 4` check across all 1,771 triples.
  - `verification/f02_upgrade/long_running/verify715.py`: moved long-running (>300 s) optional `cap = 715` search script out of the fast default verifier directory and documented it as optional/unexecuted in this build.
  - Removed internal seat reference and abbreviated phrasing from `RUN_RECORD.md`.
- Every script in `verification/f02_upgrade/*.py` now exits 0 cleanly under `python3 -I -B`.
- Paper PDF (`paper/main.pdf`, 11 pp., A4, `274,283` B) is unchanged from `1.1.2-rc1`.

## Version 1.1.2-rc3 (2026-12-18 KST)
- Comment-only scrub: replaced local absolute paths and internal source references in the header comments of `verification/f02_upgrade/verify339_local.py` and `verification/f02_upgrade/long_running/verify715.py` with neutral descriptions.
- Paper PDF (`paper/main.pdf`, 11 pp., A4, `274,283` B) is byte-identical to `1.1.2-rc2`.

## Version 1.1.2-rc4 (2026-12-18 KST)
- Build record reconciliation for the actual `paper/main.pdf` in this archive (byte-identical to `1.1.2-rc1`, `1.1.2-rc2`, and `1.1.2-rc3`):
  - Tool: `pdflatex` (3 passes)
  - Creator: `LaTeX with hyperref`
  - Producer: `pdfTeX-1.40.24`
  - PDF version: `1.5`
  - CreationDate / ModDate: `2026-12-17 16:47:37 UTC`
  - Pages / size: `11 pages`, A4 (`595.276 x 841.89 pts`), `274,283` bytes
  - SHA-256: `6f75efa574deec107901f8243b3aefa067875e1f54781f5a6791b1b5bbcd80a6`
- Reconciled historical v1.1.1 deposited-PDF build note (`Tectonic/XeTeX (xdvipdfmx 0.1)`, `104,051` B, SHA-256 `a46bdc6ef0459ae8d41693f6ee7d62313787c82794c9b26d67cf6bd3e6c62d17`, `CreationDate 2026-12-17 18:11:35 UTC`) and clarified that the previous-version DOI line is unconditionally in `paper/main.tex:39`.
- Connectivity remark (Theorem 1 uniqueness): `paper/main.tex:275–277` already states the one-sentence proof that the disjointness graph on four-sets of the remaining `n-4` points is connected (sets differing in one point share a disjoint neighbor, and one-point changes connect all four-sets). Converting it into a separate numbered lemma is deferred to avoid renumbering subsequent lemmas or altering the `rc3` PDF.
- `verification/f02_upgrade/long_running/verify715.py`:
  - Gated the long-running (>5 min) `gate2_global_712_and_714_orbits` (`cap = 715`) branch-and-bound search behind `--full` so default replay finishes quickly (~1.3 s) while running `ast_5zero_check`, `build_tables`, and `gate1_u13_and_core_714`.
  - Removed the duplicated docstring line introduced during the `rc3` comment scrub.
  - `--full` was NOT executed in this build; default fast mode verified under `python3 -I -B` and `python3 -I -B -O`.
- All `1.1.2-rc3` comment scrubs and fixes are preserved verbatim.

## Version 1.1.2-rc5 (2026-12-18 KST)
- Page 1 `Previous version` line update (`paper/main.tex:39`, `README.md`, `RUN_RECORD.md`):
  - Removed internal label `internal v1.1.1-rc2` (zero `-rc` occurrences in `paper/main.tex` and `paper/main.pdf`).
  - Updated direct previous version to `10.5281/zenodo.25339489 (v1.1.1); earlier versions 10.5281/zenodo.25325834 (v1.1.0) and 10.5281/zenodo.25082789 (v1.0.0).`
- Rebuilt `paper/main.pdf` (3-pass `pdflatex`):
  - Creator: `LaTeX with hyperref`
  - Producer: `pdfTeX-1.40.24`
  - PDF version: `1.5`
  - CreationDate / ModDate: `2026-12-18 01:25:42 UTC`
  - Pages / size: `11 pages`, A4 (`595.276 x 841.89 pts`), `274,384` bytes
  - SHA-256: `3d3c9090a6c079f381fa433532bd21ae027662fffd39a8423d20dbd49d7d74c9`
- All `1.1.2-rc3` and `1.1.2-rc4` fixes (including `verify715.py` `--full` gating and neutral comments) remain intact and untouched.

## Version 1.1.3-rc1 (2026-12-18 KST)
- Base: `1.1.2-rc5` (citation-only update).
- F1 (`paper/main.tex`, §7): Changed `[7, Theorem 2.24]` to `[7, Theorem 2.10]` matching the cited `arXiv:2605.26060v2` (`hhl` bibitem unchanged on `v2`).
- R1 (`paper/main.tex`, bibliography): Preserved `[8]` (`csw`) pin on `arXiv:2610.16203v1` (Theorems 1.4 and 9.2 exist in `v1`).
- Updated Version line to `Version 1.1.3` and Previous version line to reference `v1.1.2` (concept `10.5281/zenodo.25082788`) and earlier archived versions `v1.1.1`/`v1.1.0`/`v1.0.0`.
- Build (`paper/main.pdf`): `pdflatex` (3 passes), `pdfTeX-1.40.24`, PDF `1.5`, `11 pages`, A4 (`595.276 x 841.89 pts`), `274,514` bytes, CreationDate `2026-12-18 03:42:30 UTC`, SHA-256 `34d0a4aafe3883bcf70007d73e56f2087e8d1c471fac88093ab53e64c7acd786`.
- All verification scripts, certificates, and Lean files are byte-identical to `1.1.2-rc5`.

## Version 1.1.3-rc2 (2026-12-18 KST)
- Base: `1.1.3-rc1` (editorial/hygiene delta only; zero mathematical or executable code changes).
- Inserted the Table 1 explanatory sentences (`11,781` vs `11,628`, difference `153`) and the §9 `δ=715` relaxation note (`At deficit 715 the relaxation leaves candidates... The first unresolved node at p=55 needs a gain of six.`).
- Scrubbed internal team labels from 3 comment-header lines (`lean/Flagship0225Sortie339.lean:2-3`, `verification/verify_flagship02_sortie339.py:3`).
- Build (`paper/main.pdf`): `pdflatex` (3 passes), `pdfTeX-1.40.24`, PDF `1.5`, `11 pages`, A4 (`595.276 x 841.89 pts`), `274981` bytes, SHA-256 `21244172c1dc95461ee6bcf5a2ed877ab41de1598b39710235a4cc7fc0c61b9c`.


## Version 1.1.4-rc1 (2026-12-18 KST)
- Relabeled from `1.1.3-rc2` because `v1.1.3` is published (`10.5281/zenodo.25367531`).
- Updated `paper/main.tex` Version line to `Version 1.1.4` and `Previous version:` to `10.5281/zenodo.25367531 (v1.1.3)`.
- Build (`paper/main.pdf`): `pdflatex` (3 passes), `pdfTeX-1.40.24`, PDF `1.5`, `11 pages`, A4, `274974` bytes, SHA-256 `adaafe954739c534f59376b3439db84205a6635c89705f8854491b5e0c79ae7e`.
- All non-paper files are byte-identical to `1.1.3-rc2`.

## Version 1.1.5-rc1 (2026-12-18 KST — ART PASS)
- Base: `1.1.4-rc1` (mathematics, theorems, certificates, Lean file, and all verification scripts unchanged; byte-identical to `1.1.4-rc1`).
- First page & narrative upgrades (zero math changes):
  - Opened Section 1 directly with Erdős's two-candidate question, the `21 <= n <= 31` gap between Kleitman and Frankl, our exact answers (including Frankl–Kupavskii's stability problem with uniqueness at `n = 20, 21`), and the 153-set reversal / 7-rung staircase on Page 1 alongside Table 1.
  - Added a concise "Standing on the shoulders of giants, and the decisive idea" paragraph crediting Erdős (1965), Kleitman (1968), Frankl (2013, Theorem 1.1), and Frankl–Kupavskii (2019, Conjecture 2 & Theorem 3) and highlighting the Vandermonde slice propagation and `b_j = min(a_j, 15+j)` fiber-weight projection.
  - Added a one-line framing sentence introducing the four concrete Open questions.
  - Added common keywords `Theory of Transoperability, ToT` to `pdfkeywords` and `www.transoperability.com` under ORCID.
  - Preserved canonical `Use of AI tools.` two-sentence disclosure verbatim; updated `Version 1.1.5` label and kept `Previous version: 10.5281/zenodo.25367531 (v1.1.3)`.
- Build (`paper/main.pdf`): `pdflatex` (3 passes), `pdfTeX-1.40.24`, PDF `1.5`, `11 pages`, A4 (`595.276 x 841.89 pts`), `277,546` bytes, CreationDate `2026-12-18 09:20:38 UTC`, SHA-256 `ec18c5621d4735fda4141957261e5d56a93efb31c91c3478b37fed5fee604924`.

## Version 1.1.6-rc2 (2026-12-19 KST — Doc & Reproducibility Delta Repair)
- Base: `1.1.6-rc1` (mathematics, theorems, certificates, Lean file, and all verification scripts unchanged; byte-identical to `1.1.6-rc1`).
- Applied 3 documentation/reproducibility fixes from post-release audit of `10.5281/zenodo.25379450` (v1.1.5):
  - **D1**: Updated `RUN_RECORD.md` header from stale `Version: 1.1.1` to `Version: 1.1.6 (December 2026)` and `Previous: 10.5281/zenodo.25379450 (v1.1.5)`.
  - **D2**: Updated `README.md` Build Record to match the actual `paper/main.pdf` in this archive (`278,034` B, SHA-256 `0c003d6a...a06762`, `pdfTeX-1.40.24`, `2026-12-18 17:34:55 UTC`) and noted the prior deposited v1.1.5 PDF (`129,818` B, `40f93f07...646990`, `xdvipdfmx (0.1)`).
  - **D3**: Added one-line reproducibility scope note below the Section 8 (`HF216` closure) summary table in `paper/main.tex`: `Rows for caps 713 and 714 report an unshipped run; only the cap-712 replay (321 nodes) is reproducible from this archive.`
- Build (`paper/main.pdf`): `pdflatex` (3 passes), `pdfTeX-1.40.24`, PDF `1.5`, `11 pages`, A4 (`595.276 x 841.89 pts`), `278,034` bytes, CreationDate `2026-12-18 17:34:55 UTC`, SHA-256 `0c003d6acdab865684b5261bbd69137b949a36bb30c2e1cc83ee7a5f59a06762`.

## Release build

- Released version: 1.1.7, https://doi.org/10.5281/zenodo.25546790
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.

## Release build

- Released version: 1.1.9, https://doi.org/10.5281/zenodo.25562908
- The deposited PDF was typeset again from the same paper source with Tectonic (XeTeX engine) to print the DOI on page 1; its PDF creation date is the release date. The checks above describe the submitted candidate and were re-run on the released archive.
