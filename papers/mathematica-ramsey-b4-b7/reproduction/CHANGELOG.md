## 1.0.9 — January 1, 2027
- Replaced the proof of Proposition `prop:blue_local_avoidance` following post-release review: for `(11,16,29)`, bounded red degrees inside `N_B(v)` through their degree sum (`32`, minimum `3`) rather than assuming minimum blue degree `6 - delta`.
- Replaced `verification/verify_ramsey_106.py` with the corrected pure-integer check using the red-degree sum and excess (`excess = 2 * deficit`, `small_end = lo + excess // 2`).
- Scoped Abstract, Introduction, and Appendix A.3 wording so that the 22 unbundled CNF/DRAT exclusions and the author-reported 27.14-second `(11,15,30)` refutation are clearly labeled as conditional on external replay, and noted the unconditional degree-distribution count (`14,030`) alongside the conditional count (`2,541`).
- Updated version metadata to `1.0.9` (`January 1, 2027`), removed the unminted page-1 own-DOI banner and top-level `CITATION.cff` `doi:`, updated prior version reference to `1.0.8` (`10.5281/zenodo.25842537`), and removed the trailing slash from the author website URL (in the reviewed candidate; the release step adds the version DOI and its release records to the deposited archive).

## 1.0.8 — January 1, 2027
- The verifier no longer starts outside programs. With `--sat` it now prints the 22 DIMACS formulas to standard output; the short shell script in the new `verification/SAT_REPLAY.md` solves them with `kissat --plain` and checks every proof with drat-trim (22/22 `s VERIFIED` on ARM64). The default run and its output are unchanged. Appendix A.1 and `README.md` describe the new command.

## 1.0.8 — December 31, 2026
- Added J. Yong's October 20, 2026 unrefereed archive (`10.5281/zenodo.23510386`), named R. Varfolomeev with exact title (`10.5281/zenodo.25073636`), and updated C. Hamilton to the December 26, 2026 revision (`10.5281/zenodo.25657403`, concept `10.5281/zenodo.25435253`) in References, Open Questions, and Acknowledgements.
- Updated prior public version reference from `1.0.5` (`25821105`) to `1.0.6` (`25829446`) in `paper/main.tex`, `README.md`, and `CITATION.cff`.
- In the Table 1 multiplicity proposition proof, explicitly excluded degrees 7 and 8 when deducing `d_v = 9` on the 11 remaining vertices under `Delta_R = 9`, and added the `k = 6, n_8 = 1` equality strengthening (six `(10,15,33)` vertices, one degree-8 vertex with `3f=12`, and fifteen vertices with `3f=8`).
- Noted in Open Questions that the 10-vertex 3-regular Petersen red neighborhood (`e_R = 15`) lies inside `(10,15,30)--(10,15,33)`.
- Wrapped the `Start here` line in Open Questions to eliminate the `Overfull \hbox` warning.

## 1.0.7-rc1 — December 31, 2026
- Cited the two unrefereed December 2026 preprints claiming `R(B_4, B_7) = 22` (`10.5281/zenodo.25073636` and `10.5281/zenodo.25435254`) in the Abstract, Section 1, Appendix A.3, and References; reframed `22 <= R(B_4, B_7) <= 23` as the last peer-reviewed state.
- Corrected archive replay scope in Appendix A.1, `certificates/ramsey_b4_b7_proof.md`, and `verification/mapping_ramsey_b4_b7_v1.md`: removed nonexistent full-mode claims and clarified that the 22 SAT/DRAT certificates are not bundled in this archive.
- Fixed the lexicographic symmetry-breaking proof in Proposition 2 using the whole-matrix transposition `(i i+1)` ordering.
- Tightened the Abstract statement of extremal red neighborhoods to the four triples `(9,13,35)`, `(9,13,36)`, `(11,16,29)`, `(11,16,30)`, marked `c_R, c_B` as inside `N_R(v)` in Proposition 8, added `n_5, n_6` exclusions and enumeration completeness in Proposition 5, and added the `k=6` eight-triple remark (`3f <= 4`).
- Added Goodman (1959) citation in Section 2 and References; added shared degree distribution `{8^4, 9^16, 10^1}` and branch-and-bound completeness sketch in Proposition 6.
- Updated `verify_ramsey_b4_b7_v1.py` to default to deterministic pure-Python mode with no arguments (`--sat` opt-in); added strict CLI rejection (exit code `2`) across all four verifiers and corrected the `verify_ramsey_105.py` docstring.
- Unified publication date to December 31, 2026; updated layout to A4 with `T1` font encoding, four-line author block, `Key idea.` box, and `Open Questions`; removed obsolete run-record file; aligned `README.md` and `CITATION.cff` with all archive contents.

# Changelog

## 1.0.6-rc1 — 2026-12-17
- Added Proposition 9 (internal book-avoidance of extremal blue neighborhoods): proved that for all 7 Table 1 triples at $d_v \in \{10, 11\}$ with $e_B(v) \ge 3(21-d_v)-1$, $G[N_B(v)]$ automatically satisfies $c_R(u,w) \le 3$ and $c_B(u,w) \le 5$ internally.
- Added Proposition 10 (SAT-independent 4-edge-flip repair impossibility for `C_BEST_ERR2_n22`): proved via pure-integer branch-and-bound (`10, 136, 1350, 13380` unique flip-sets for $k \le 1,2,3,4$) that no $(4,7)$-avoiding coloring lies within 4 edge-color changes of `C_BEST_ERR2_n22`.
- Fixed minor typo `n \neq 6` on p. 2.
- Added pure-integer companion verifier `verification/verify_ramsey_106.py` (0 floats, 0 assertions, 0 truedivs, `-I -B` vs `-I -B -O` 0-byte diff, 2 negative controls).
- Compiled 3-pass `pdflatex` with 0 warnings, 0 overfulls, and 0 underfulls (13 pages, Letter).

## 1.0.5 — 2026-12-16
- Added Proposition (`prop:table1_multiplicity`, Section 3): proved that any `(4,7)`-avoiding coloring of `K_22` has at least `6` vertices in Table 1 (with `k=6` forcing `n_5=n_6=n_7=0, n_8<=1`), at least `11` vertices in Table 1 when `Delta_R=9` (with `k=11` uniquely forcing `9`-regularity and `11` vertices at `(9,13,36)`), and `2,541` admissible degree distributions across `Delta_R in {9,10,11}` (`5` at `9`, `327` at `10`, `2,209` at `11`).
- Added Proposition (`prop:local_avoidance`, Section 5): proved analytically that extremal red neighborhoods `(9,13,35)`, `(9,13,36)`, `(11,16,29)`, and `(11,16,30)` automatically avoid blue `B_7` internally.
- Added pure-integer verifier `verification/verify_ramsey_105.py` (AST purity `0/0`, byte-identical `-I -B` / `-I -B -O` outputs, two negative controls).

# Changelog

## 1.0.4-rc1 — 2026-12-15
- Added Proposition (`prop:delta9`, Restriction at `Delta_R = 9`): proved from `eq:degdist` and degree-sum parity that any `(4,7)`-avoiding `K_22` with `Delta_R = 9` has `n_5 = n_6 = 0`, `3 n_7 + n_8 <= 5` with `n_8` even, and `n_9 >= 18`, leaving exactly five admissible degree distributions.
- Extended Proposition (`prop:witnesses`) with pure-Python exhaustive 1-vertex extension exclusion for **both** 21-vertex witnesses (`LMPV_21_red` and `IND_21_red`), eliminating SAT/DRAT dependency for the extension check.
- Added pure-integer verifier `verification/verify_ramsey_104.py` (AST `0/0/0`, two 20-vertex negative controls, `0-byte diff` under `-I -B` vs `-I -B -O`) and removed `\hbadness=10000\vbadness=10000` (`LATEX_CLEAN_0`, 11 pages).

## 1.0.3-rc1 — 2026-12-14
- Added Proposition on slack parity and global degree-distribution constraints at order 22, derived directly from Goodman's triangle identity and the book bounds.
- Corrected Appendix A.2 and A.3 so the description of the third adjacency array matches `C_BEST_ERR2_n22` in `witnesses/witnesses_b4b7.json` (2 violating red edges, 0 violating blue edges, degree multiplicities `7^1, 9^3, 10^{18}`, Goodman sum `44`).
- Updated `verification/verify_ramsey_b4_b7_v1.py` to support standalone `--pure` verification (21-vertex witnesses, graph6 decodings, triangle counts, 16-triple derivation, slack parity, global degree-distribution bounds, and `C_BEST_ERR2_n22` checks) alongside full `kissat`/`drat-trim` replay.
- Cleaned `CITATION.cff`, `README.md`, and `paper/main.tex` metadata (Concept DOI separation, house keywords, and portable `url`/`xurl` loading).

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-07
- Packaging cleanup; results unchanged. Internal identifiers and internal repository paths removed, PDF metadata (title, author) set in the preamble.

## 1.0.0 — 2026-12-01
- First public release.
