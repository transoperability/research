## Version 1.0.10 (January 1, 2027) — Candidate
- **Version bump above public 1.0.9:** Renamed release candidate from `1.0.9` to `1.0.10` (`paper/main.tex` cover version line, `CITATION.cff`, `README.md`, `RUN_RECORD.txt`, and `CHANGELOG.md`) because `1.0.9` is already published. No mathematical, theorem, or verifier code changes relative to `1.0.9`.
- **Rebuilt PDF & integrity records:** Recompiled `paper/main.pdf` (`184501` bytes, `5` pages, A4, SHA-256 `421ec3dead6d1f366349f0fb10aa5282807256a9f4e65136f9117e2aa7002649`) and refreshed `RUN_RECORD.txt`, `README.md`, and `SHA256SUMS` to match identically.

## 1.0.9 (2027-01-01)
- **RUN_RECORD.txt (MUST-FIX 1):** Rebuilt directly from the packaged `paper/main.pdf` bytes, page count, and SHA-256 (`468926` bytes, `5` pages, `c47679b35e8cefed8b1ba69b9fceb287d68ab407430da2bee03992539e02456a`), removing the contradictory `"typeset again"` paragraph and making every section agree identically.
- **Open Question 1 complexity & pigeonhole proof (MUST-FIX 2):** Replaced `O(a_p^4)` and `"depends on a_p rather than max(b,c)"` with the true bound `O(a_p^3 + log max(b,c))`, hoisted `_egcd(b,c)` outside the residue loop in `min_envelope_k3` (removing the dead branch), noted the `(2, F_100, F_101)` 100-step Euclidean witness, and added the one-line partial-sum pigeonhole proof of `x + y <= a_p - 1`.
- **Open Question 4 & `--scan80`:** Added `--scan80` mode to `verification/verify_self_w2_p01_oq33.py` asserting `TRIPLES=66175`, `TIES=0`, `MARGIN1=1533`, `MARGIN2=1315`, `DIST=46745/11834/7596` (plus `PRUNED=63263/132350`, `E0_ZERO=29762`); added the `(2,3,n)` proof sketch and attributed the finite `n=4..200` check explicitly outside the bundled verifier.
- **Bibliography:** Marked `oq27`–`oq32` explicitly as having no Zenodo DOI minted for those manuscript notes.
- **Version history:** Previous deposited version DOI updated to v1.0.8 (`10.5281/zenodo.25853534`).

## 1.0.8 (2027-01-01)
- Open Question 1 & verifier (CRITICAL fix): Replaced the `all_nonpivot_reps` loop over `0..w/b` inside `min_envelope_k3` in `verification/verify_self_w2_p01_oq33.py` with an extended-Euclidean lcm-spacing generator (`_egcd` and `reps_k3` using integer helpers only; zero divisions, floats, or assertions). On `(4,6,1000003)` pivot `p=1`, `min_envelope_k3` now completes immediately and returns `(1000006, 1000011)`. Updated Open Question 1 in `paper/main.tex` to state the `x + y <= a_p - 1` bound and the lcm-spacing enumeration.
- `RUN_RECORD.txt`: Rebuilt dynamically from the actual compiled `paper/main.pdf` bytes, page count, and SHA-256 digest so all sections agree identically (fixing the v1.0.7 mismatch where §1 reported `459571` bytes instead of `177844`).
- Open Question 4 (sharpness upgrade): Upgraded `(2,3,n)` (`n >= 4`) from `M_env^(2) >= n+1` to the exact values `M_env = (3,4,n+1)` whenever `n` is even or `n >= 9`, with only two exceptions: `n=5` gives `(3,4,9)` and `n=7` gives `(3,4,10)` (verified for all `n=4..120`).
- `--scan40` & Verification Summary: Added `MARGIN1=420` and `MARGIN2=366` tracking and assertion inside `run_scan40()`, and added both fields to the Verification Summary in `paper/main.tex`.
- Metadata & formatting: Bumped manuscript to Version `1.0.8` (January 1, 2027), updated prior version to `1.0.7` (`10.5281/zenodo.25849586`), removed the page-1 own-version DOI banner and verbatim URL macro, removed the trailing slash on `www.transoperability.com`, and updated `CITATION.cff` to `version: "1.0.8"` with no top-level `doi:` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.7 (2027-01-01)
- Open Question 4 (CRITICAL fix): Corrected the attribution of `(11,12,356)` (`a_2 = 356 > 80`) from the `<= 80` scan to a separate random search with `a_2 <= 400`, removed the inaccurate "closest near-tie" wording, noted that the `<= 80` scan is not reproducible from the bundled verifier alone, and added the exact sharpness result: on the infinite family `(2,3,n)` (`n >= 4`), `G = 2`, `M_env^(0) = 3`, `M_env^(1) = 4`, and `M_env^(2) >= n+1` (margin `1`), and among the `7,669` coprime triples with `a_2 <= 40`, `420` have margin `1` and `366` have margin `2` (independently verified against `min_envelope_k3`).
- `RUN_RECORD.txt`: Rebuilt dynamically from the actual compiled `paper/main.pdf` bytes, page count, and SHA-256 hash so all sections agree identically; removed the contradictory historical "deposited PDF" paragraph.
- Table 1: Updated row `jp_quad_prog_m110_A10` multiplicities from `(5,3,2,2)` to `(6,3,2,2)` to match `verification/verify_self_w2_p01_oq33.py`, and unified `d_0^{req}` to `d`.
- Corollary 1: Explicitly defined `m_r` as the target total draw.
- Open Question 1: Added the `O(a_p^4)` unit-cost arithmetic-operation upper bound proof sketch for the `k = 3` Pareto sweep (with input bit length `sum_j log a_j`).
- Metadata: Updated cover date to January 1, 2027 (Version 1.0.7), removed page-1 own-version DOI line and trailing slash on `www.transoperability.com`, and updated `CITATION.cff` to `version: "1.0.7"` with `identifiers:` (Concept DOI `10.5281/zenodo.25624726` and prior v1.0.6 DOI `10.5281/zenodo.25832488`) and no top-level `doi:` (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.6 (2026-12-31)

- Rewrote Corollary 1 (`cor:jp-prog`) into a self-contained statement using `gap(d) = min{|d - s| : s in S_0}` (removing undefined multi-slot shorthand `F_r(k)`, `[a_j]^{n_j}`, `S_1`, and `d_0^{req}` while retaining the brief contextual parenthetical referencing [oq27]).
- Added `ramirez` citation alongside `brauer` for the Brauer--Shockley theorem in Section 2.
- Refined Open Question 1 to note that for `k = 3` the exact Pareto sweep runs in time polynomial in `a_p` (pseudo-polynomial in bit length) and to ask for the encoding-explicit complexity for `k >= 4`.
- Appended the monotonicity sentence to Open Question 2 confirming that `6t - 2` lies in the window for every `n_0 < t - 1` and the representable set only shrinks, establishing `n_0 = t - 1` as the exact threshold.
- Added a note to Open Question 4 recording an extended scan up to `80` (`66,175` coprime triples, `0` ties, closest near-tie `(11, 12, 356)` with `M_env = (120, 121, 465)`).
- Added `and (e0_zero == 4257)` to the `ok` condition inside `run_scan40()` in `verification/verify_self_w2_p01_oq33.py`.
- Replaced `exact O(a_p) Pareto-sweep` with `exact Pareto sweep` in the 1.0.5 changelog entry.
- Updated `CITATION.cff` (`type: article`, quoted `version: "1.0.6"`, removed top-level unminted DOI, moved `1.0.5` DOI to `identifiers:`), removed the trailing slash from `www.transoperability.com` and the unminted own-version DOI banner from page 1, separated `Candidate build` from `Historical deposited build` in `RUN_RECORD.txt`, and updated cover date to December 31, 2026 (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.5 (2026-12-29)

- Upgraded Open Question 2 family `(2, 2t, 4t+1)` from `t=2..9` to a complete proof for every `t >= 2` (sufficient `n_0 >= 3t`, exact threshold `n_0 = t - 1` covering `[4t, 8t-1]`, minimality witness `6t-2` missed at `n_0 = t - 2`, unbounded gap `2t + 1`).
- Updated Open Question 4 with the `k = 4` optimal-pivot tie counterexample `(8, 10, 15, 37)` (`M_env = (82, 84, 89, 82)`, `p = 0` and `p = 3` tie) and narrowed the uniqueness question to `k = 3`.
- Added self-contained inline definitions of `S_1`, `F_r(k)`, `gap(k-1)`, and `full-suffix jump-peel` in Corollary 1.
- Extended `verification/verify_self_w2_p01_oq33.py` with `pivot_8_10_15_37_k4_tie`, `oq2_family_2_2t_4tp1_t2_9`, and `--scan40` (exact Pareto sweep reproducing all `7,669` coprime triples `2 <= a_0 < a_1 < a_2 <= 40`: `PRUNED=8857/15338`, `DIST=5975/1069/625`, `TIES=0`, `VIOLATIONS=0`, `E0_ZERO=4257`). Updated default verifier summary to `PASSED=25 FAILED=0 PROG_CASES=9 WIN_INTS=352 PIVOT_CHECKS=6 SHARP_CHECKS=6`.
- Reordered Figure 1 bar groups to match Theorem 2 order: `(11,12,21)`, `(11,15,18)`, `(9,16,20)`, `(11,16,17)`.
- Cleaned `RUN_RECORD.txt` to report one authoritative current build separately from historical deposited builds.
- Synchronized version lineage (`v1.0.4` `10.5281/zenodo.25714622` as previous version).
- Removed verbatim link macro from DOI link formatting and updated cover date to December 29, 2026.

## Version 1.0.4 (2026-12-28)
- Synchronized full version lineage in `paper/main.tex` and `README.md` (previous version v1.0.3 = `10.5281/zenodo.25705612`; prior versions v1.0.2 = `10.5281/zenodo.25702017`, v1.0.1 = `10.5281/zenodo.25700485`, v1.0.0 = `10.5281/zenodo.25624727`), bumped `CITATION.cff` to `1.0.4`, and separated candidate vs. final deposited PDF metrics in `RUN_RECORD.txt`.
- Added Remark (Pivot search window) before Remark (Sufficient vs. Necessary Threshold) with exact verification over all 7,669 coprime triples `2 <= a_0 < a_1 < a_2 <= 40` (8,857/15,338 non-smallest pivots pruned, 57.7%, 0 violations, 0 ties, distribution 5,975 / 1,069 / 625).
- Updated Open Question 2 with the exact unbounded-gap family `(2, 2t, 4t+1)` (`t=2..9`, `p=0`, surplus `3` on `a_1`: progressive `n_0 >= 3t` vs. true minimum `n_0 = t - 1`, gap `2t + 1`), clarified Table 1 row `sharp_uniq_mcnugget_n0_11` (`n_2 = 1 < m_2 = 2`, non-Theorem 1 case), and added Open Question 4 on uniqueness of the optimal pivot.
- `verification/verify_self_w2_p01_oq33.py` is unchanged from v1.0.3.

# Changelog

## 1.0.3 — 2026-12-28
- Refined Section 2 Remark (`Sufficient vs. Necessary Threshold`): replaced `never conversely` with `but not conversely in general (the two coincide when only one non-pivot generator has positive surplus)`.
- Removed process notes (`Unlike v1.0.0` in Section 3 and `an external AST scan confirms` in the Verification Summary).
- Added Crossref DOI `10.1093/acprof:oso/9780198568209.001.0001` to the Ramírez Alfonsín (2005) monograph entry and removed internal working labels (`legacy series labels`) from References [5]–[9].
- No mathematical statements, proofs, tables, or verification script changed relative to 1.0.2.

## 1.0.2 (2026-12-28)

- Corrected the `At a Glance` pivot-attainment criterion following editorial review (renaming the label to `Key idea.`): a pivot attaining `G + a_p - 1` has envelope no larger than any pivot `q` with `a_q >= a_p` (rather than winning unconditionally over smaller pivots; e.g., on `(11, 12, 21)`, `p = 2` attains `94 = 74 + 21 - 1` yet loses to `p = 1` with `85`).
- Unified remaining 1-based indexing (`a_1..a_k`, `n_1`) in `At a Glance`, Abstract, and Section 1 to 0-based indexing (`a_0..a_{k-1}`, `n_0`).
- Added the closed-form `k = 2` remark after Theorem 2 (`M_env^(0) = (a_0 - 1)a_1`, `M_env^(1) = (a_1 - 1)a_0`, showing non-monotonicity requires `k >= 3`), completed the `s_u = 0` case in Proposition 1(1)'s adjacent-exchange proof, and clarified Table 1's caption (`352 window integers`).
- Converted layout to A4, refreshed front-matter version links (`1.0.2`, previous `1.0.1` `10.5281/zenodo.25700485`, prior `1.0.0` `10.5281/zenodo.25624727`, Concept DOI `10.5281/zenodo.25624726`), removed trailing slash on `www.transoperability.com`, removed retired secondary domain URL from `README.md`, `CITATION.cff`, and `RUN_RECORD.txt`, and removed the stale own-version `1.0.1` DOI line from `CITATION.cff`.

## 1.0.1 (2026-12-26)

- Standardized the Apéry envelope definition to the minimum M_env^(p) = min sum_{j != p} (max_r c_{r,j}^{(p)}) a_j over all minimal-value Apéry representations, updating all affected figures, tables, text, and abstract savings (max reduction 42.2% on (11,12,21): 85 vs. 147; (11,15,18): 94 vs. 162, 42.0%; (9,16,20): 87 vs. 140, 37.9%; (11,16,17): 102 vs. 107 vs. 165, 38.2%).
- Added Proposition 1 establishing (1) ascending-order optimality for progressive surplus peeling via adjacent exchange and (2) the sharp lower bound M_env^(p) >= G + a_p - 1 (simplifying Theorem 1's overlap condition to C_0 >= 2 M_env^(p) - 1 alone and characterizing exact attainment).
- Unified zero-based pivot indexing (p = 0,1,2) across theorem statements, table, figure, and verifier; softened Theorem 2 quantifier with smallest-pivot-optimal control (3,4,5).
- Clarified that n_0 = 9 on McNugget (6,9,20) is required by the sufficient condition (actual threshold is n_0 = 6, first failure at n_0 = 5 missing 54, 63, 74, 83).
- Made Corollary 1 self-contained with explicit notation, clarified O(k) query-time scope, cited Johnson and Rødseth, removed unused bibliography entries, and distinguished table-size minimization from envelope minimization.
- Updated verification/verify_self_w2_p01_oq33.py to enumerate all minimal-value Apéry representations, check the lower bound, test (3,4,5) and McNugget's actual threshold, perturb expected data under --negative (exit code 1), and reject unrecognized CLI flags (exit code 2).
- Updated website URL metadata on page 1 and referenced the Zenodo concept record (doi:10.5281/zenodo.25624726).

## 1.0.0 (2026-12-19)

First version.
