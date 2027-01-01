# Changelog

## 1.0.5 — January 2, 2027
- Following post-release review of v1.0.4 (`10.5281/zenodo.25862066`):
  - Fixed the internal digest conflict in `README.md` by removing the stale prior-version PDF digest and consolidating all manuscript checksums into a single `Build Checksums (v1.0.5)` section matching `SHA256SUMS`.
  - Added the `P`/`Q` symmetry note (`(0,3,5)` and `(0,5,3)` are the same search, so two searches suffice) and the DFS node-growth note (`53,150` at `(3,3)` to `20,618,761` at `(3,4)`) to Open Question 3 in `paper/main.tex`.
  - Standardized the page-1 version block (January 2, 2027, Version 1.0.5, Concept DOI and previous version v1.0.4 DOI as plain hyperlinks without legacy URL macros and without an unminted own-version DOI) and formatted the `Use of AI tools.` statement as a `\paragraph` immediately before References.
  - Updated `CITATION.cff` to version `1.0.5` (`2027-01-02`), moving `10.5281/zenodo.25862066` under `identifiers:` as `Previous version (v1.0.4)`. Verifier scripts (`verify_he_bounds.py`, `verify_he_bounds.c`) and `he_bounds_certificates.lean` (v1.0.0 arithmetic cores, `t08` at 254, not re-run without Lean) are unchanged (byte-identical to v1.0.4).
  - Note for repository metadata: both external deposit record titles for v1.0.3 (`10.5281/zenodo.25860665`) and v1.0.4 (`10.5281/zenodo.25862066`) should match the manuscript title `"Linear Bounds and Laminar Chords for Vertex-Deleted Perfect Matchings"`.

## 1.0.4 — January 1, 2027
- Following post-release review of v1.0.3 (`10.5281/zenodo.25860665`):
  - Defined `u_2(x)`, `u_3(x)`, `succ_P`, and `succ_Q` in the Section 5 exact DFS completeness paragraph, together with the one-line projection/lifting equivalence between `D_2, D_3` and `E_2, E_3` and the first-use label enlargement note.
  - Replaced the fixed `4.6 s` benchmark phrasing for `--deep` (`CHECK_9_P3S4_EXACT_DFS`, `20,618,761` nodes) in Section 6 and `README.md` with a machine-independent node-count and timing range statement.
  - Added the conditional gain for the next `a = 0` DFS targets `(0,3,5)`, `(0,4,4)`, and `(0,5,3)` to Open Question 3 (`238 -> 142` if all three settle at `|A| = 23, 25, 23`; `226` from `(0,4,4)` alone).
  - Updated version metadata to `1.0.4` (`CITATION.cff`, `README.md`, PDF cover and filename), removed legacy DOI formatting macro and previous-version DOI confusion from page 1, and moved `10.5281/zenodo.25860665` under `identifiers:` in `CITATION.cff`. Verifier scripts (`verify_he_bounds.py`, `verify_he_bounds.c`) and `he_bounds_certificates.lean` (v1.0.0 arithmetic cores, `t08` at 254, not re-run without Lean) are unchanged (byte-identical to v1.0.3).
  - Note for repository metadata: the external deposit record title for v1.0.3 should match the manuscript title `"Linear Bounds and Laminar Chords for Vertex-Deleted Perfect Matchings"`.

## 1.0.3 — January 1, 2027
- Renamed the verifier output token from `CHECK_2_BIPARTITE_14_EXACT_WITNESSES` to `CHECK_2_BIPARTITE_14_WITNESSES` in both `verify_he_bounds.py` and `verify_he_bounds.c` (and updated the parenthetical to `maximality proved for rows 1-9 only`).
- Replaced the Section 5 DFS description with the exact auxiliary-digraph ($E_2,E_3$) characterization on $A$ and completeness proof via projection/lifting along $M_1$ and first-use $D_1$-topological words; replaced `solve_ps_exact` in both Python and ISO C99 verifiers with a direct, portable $E_2,E_3$ reachability DFS.
- Added `--deep` mode to both verifiers running `CHECK_9_P3S4_EXACT_DFS: PASS (max_A=18 nodes=20618761)` for row 9 `(0,3,4)` (verified in 4.6 s under ISO C99 `-O2`), updating Abstract, Key idea, Section 5, Table 2, Section 6, and Open Question 3 to reflect rows 1–9 maximal and five remaining $a>0$ rows.
- Hardened CLI argument validation in both Python and ISO C99 so out-of-range or non-integer `--negative` values exit with status `2` and print usage text.
- Updated `README.md` to list the actual PDF filename (`paper/linear-bounds-laminar-chords-vertex-1.0.3.pdf`) and prior Zenodo versions v1.0.2 (`10.5281/zenodo.25742030`), v1.0.1 (`10.5281/zenodo.25737966`), and v1.0.0 (`10.5281/zenodo.25732777`).
- Moved the Corollary 1 optimality Remark outside the proof environment, updated the title to *Linear Bounds and Laminar Chords for Vertex-Deleted Perfect Matchings* (removing informal "collapse" wording across title, headings, theorem names, and abstract), replaced the page-1 DOI link format with a plain hyperlink to v1.0.2, and bumped version metadata to 1.0.3 (January 1, 2027).

## 1.0.2 — December 29, 2026
- Following post-release review of v1.0.1 (`10.5281/zenodo.25737966`), updated the `CHECK_2_BIPARTITE_14_EXACT_WITNESSES` output token text (retaining `_EXACT_` in the identifier until v1.0.3) in both Python and ISO C99 verifiers to state `maximality proved for rows 1-8 only` and replaced stale `254 vs 714` comments with `238 vs 714`.
- Added `CHECK_8_P3S3_EXACT_DFS` to both `verify_he_bounds.py` and `verify_he_bounds.c`: an exact exhaustive depth-first search over topologically ordered `D_1`-words certifying `max |A| = 13` for `(a,b,c) = (0,3,3)` (`53,150` nodes, reproducing rows 3–6), narrowing the smallest unproved row of Table 2 to `(0,3,4)`.
- Refined the Abstract to name the two specific quadratic hypotheses of Lemma 2.4 (`|V(J)| <= 4ps-2p-2s+2` and `|V(J)| <= (p+s)^2`) and attribute `|V(H)| <= 238` to analytic child accounting.
- Expanded the `l`-derivative argument in Case (2) of Corollary 1, added a Remark documenting optimality of `r >= 139` and `r >= 144` within the integer-`A`, `h = ceil(m/3)` scheme, and clarified in Section 6 that `he_bounds_certificates.lean` is unchanged from v1.0.0.
- Updated version metadata to 1.0.2 (`CITATION.cff` with `10.5281/zenodo.25737966` under `identifiers:` as `Previous version (v1.0.1)`, `README.md`, PDF cover and filename).

## 1.0.1 — December 29, 2026

Revision addressing post-release review items on v1.0.0:

- Corrected statements about Lovász–Plummer Conjecture 1.2 in the Key idea box, Abstract, Section 1, Theorem 4, and Open Question 1 to note that Xiaoling He (arXiv:2612.41226v1) disproved it in general (counterexample with r = 1, t = 3); conditional bounds apply to the range of r in which the inequality holds.
- Downgraded the 14 bipartite triples in Section 5, Table 2, Key idea, Abstract, Section 6, and verifier output from "certified exact" to witness sizes, stating clearly that maximality is proved for rows 1–7 (a = 0, b <= 2) by Theorems 1–2 while rows 8–14 lack unsatisfiability certificates in this archive.
- Fixed the definition of q(H) in Section 1 to match He's q(H) = (h_2(H) + h_3(H))/2 and restated the connectedness and h_1(H) = 0 hypotheses in Theorem 4.
- Corrected the bibliography entries for Kotzig (1959, "linear factor II", pp. 136–159) and Lovász (1978, "Some finite basis theorems on graph theory").
- Strengthened Theorem 3(3) for m = 2 (q = 4) from 254 to 238 using He's Claim 3.1 (sum m_j <= 2, m_j <= 1).
- Added Corollary 1 (linear-term threshold improvement): under the sharp quadratic hypothesis, P(m) = 34m^2 + 280m + 6 lowers the conditional threshold from r >= 192 to r >= 139; under C_0 = 1, P(m) = 34m^2 + 651m + 6 lowers it from r >= 220 to r >= 144. Qualified A = 48 and A = 55 as exact-minimal for the pure form P(m) = Am^2 + 6.
- Expanded the proof details in Theorem 2 Step 5 (Phi-walk Y_hit uniqueness) and Theorem 3(2) (q = 3 counting reduction), clarified the scope of the Lean 4.35.0 algebraic certificates and CHECK_6 finite range in Section 6, and relabeled Table 1 rows 114/714 as "Lemma 3.2 proof" values.
- Removed the unminted own-version DOI line from page 1, moved the v1.0.0 DOI under `identifiers:` in `CITATION.cff`, and added `CHECK_7_LINEAR_TERM_THRESHOLD` to both the Python and ISO C99 verifiers.

## 1.0.0 — December 29, 2026

Initial release.
