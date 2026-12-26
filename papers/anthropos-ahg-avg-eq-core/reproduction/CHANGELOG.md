# Changelog

## 1.0.7 — 2026-12-26
- Post-release review fixes since `10.5281/zenodo.25638731`:
  - **Theorem 5 (`thm:all-cycles`) proof precision**: expanded the `k=3` interior-vertex explanation (`P_5` block present only for `n>=13`), added the symmetric `v_4=C_3` case for `k=4, n=3 (mod 4)`, and enumerated all cross-pair arc distances (`1, 5, 5, 9` or `n-9>=5` at `n=14`; complementary `n-4>=9`) for `k=5`.
  - **Corollary 2 (`cor:six-models`) utility-shift quantification**: explicitly stated exact shifts `|B|-|K|` in EQ models and lower bounds `w(|B|-|K|)` in SF models and `|B|-|K|` in AL models (`w=n^4+1`), matching the proof's case split on whether `F_i ∩ B` is empty.
  - **Metadata & verification map alignment**: updated theorem/corollary numbering and removed duplicate DOI lines in `README.md`, corrected stale v1.0.6 metadata notes in `CHANGELOG.md`, separated v1.0.5 and v1.0.6 release-build headings in `RUN_RECORD.md`, added `cycle graphs` and `2-regular graphs` keywords in `CITATION.cff`, and expanded `verification/mapping_ahg_avg_eq.md` to cover Theorems 5–6, Corollaries 2, 7, 10, and Proposition 8.
  - **Minor scope clarifications**: noted the empty `m_j=11` subcase in Theorem 6's second case, added `"here"` to Section 7's open-question sentence for min-EQ/min-AL, added `www.transoperability.org` to the Page 1 author block, removed legacy keywords from `pdfkeywords`, and moved the self-DOI line off Page 1.
  - Python verifiers, Lean certificate, JSON witnesses, and raw files are byte-identical to v1.0.6 and were not re-executed in this delta round.

## 1.0.6 — 2026-12-24
- Post-release review fixes since `10.5281/zenodo.25549259`:
  - Corrected Rothe–Schlotter (Section 4) attribution in the Abstract and Section 1 to "complexity of deciding core and strict-core existence", and added Corollary `cor:complexity` noting that decision is `O(1)` on cycles and 2-regular graphs.
  - Corrected the isolated-vertex utility proof in Corollary `cor:isolated`: an isolated vertex `v` has `u_v(C) = -(|C| - 1)`, so `{v}` strongly blocks any partition where `v` shares its block; hence every core-stable partition keeps `v` alone, justifying the 1,024 edge-mask enumeration on `C_{10} ⊔ K_1`.
  - Separated payoff parameter `N >= 11` from cycle length `m_j >= 11` in the second case of Theorem `thm:two-regular`'s proof.
  - Restricted `C_n` notation and Theorem `thm:all-cycles` classification scope to `n >= 3` (noting orders 1 and 2 are covered by the small-order census).
  - Clarified DBHS terminology correspondence (strong core under friends appreciation = `val_i` order), cited Kerkmann et al. for weak/strict blocking, added Corollary `cor:six-models` extending component dominance to all six altruistic models, clarified `JungSmall` dependency in the Abstract, cited OEIS A000088 for `12,346`, and folded minor proof-wording fixes in Theorem `thm:all-cycles` and Section 7.
  - Updated metadata and bumped version to `1.0.6` (`Concept DOI: 10.5281/zenodo.24763403`, `Previous version (v1.0.5): doi:10.5281/zenodo.25549259`, record DOI `10.5281/zenodo.25638731`). Python verifiers, Lean certificate, JSON witnesses, and raw files are byte-identical to v1.0.5 and were not re-executed in this delta round.

## 1.0.5 — 2026-12-23
- Post-release review fix: corrected the ordinary-core partition count of $C_{10} \sqcup K_1$ (order 11) from 16 to **6 distinct partitions** (`{V(C_{10}), {v}}` and, with `{v}` kept alone, the five splits of $C_{10}$ into two arcs of five vertices). Previously, 16 counted blocking-free edge masks on $C_{10}$ (the empty mask and all 10 one-edge masks yield the same partition `{V(C_{10}), {v}}`, and 5 masks yield the two-$P_5$ splits).
- Updated `verification/verify_2regular_and_chorded_20261214.py` to deduplicate partitions via sets, verify the exact set of 6 ordinary-core partitions (`c10_k1_sc=0 c10_k1_oc=6`, retaining `c10_k1_oc_masks=16`), and aligned `paper/main.tex` (abstract, Corollary 6(2), proof, and Appendix A), `README.md`, `RUN_RECORD.md`, and `CITATION.cff` (`type: article`, record DOI, no `date-released`).
- Aligned Page 1 author block to include both `https://www.transoperability.com/` and `https://www.transoperability.org/` and labeled `Concept DOI`, `Previous version (v1.0.4)`, and `Baseline (v1.0.2)`.

## 1.0.4 — 2026-12-16
- Proved **Theorem 4 (All 2-regular friendship graphs)**: every disconnected 2-regular graph $G = \bigsqcup_{j=1}^r C_{m_j}$ ($r \ge 2$) has a nonempty strict core in `avg-EQ`, completing the classification of all 2-regular graphs (strict core empty iff $G \cong C_9$ or $C_{10}$; ordinary core empty iff $G \cong C_{10}$).
- Proved **Corollary 5 (Isolated-player thresholds)**: $C_9 \sqcup K_1$ and $C_{10} \sqcup 2K_1$ have nonempty strict cores, while $C_{10} \sqcup K_1$ has an empty strict core and $16$ ordinary-core arc-partitions.
- Proved **Proposition 6 (Single-chord stabilization)**: adding any single chord to $C_9$ or $C_{10}$ yields a nonempty strict core (all $7$ symmetry classes verified exhaustively).
- Added pure-integer AST-clean verifier `verification/verify_2regular_and_chorded_20261214.py` (`0` floats, `0` asserts, `0` division operators, dual-mode `-I -B` / `-I -B -O` `DIFF=0`).
- Replaced external binary dependency in `verification/verify_ahg_avg_eq_core.py` with a standalone pure-Python pairwise non-isomorphism verification of all $12{,}346$ 8-vertex `graph6` witnesses (OEIS A000088), standardized `positive_controls`/`negative_controls` labels, and ensured strict pure-integer AST cleanliness (`0` floats, `0` asserts, `0` division operators, dual-mode `DIFF=0`).

## 1.0.3 — 2026-12-14
- Proved **Theorem 3 (All-order cycle classification)**: every friendship cycle $C_n$ ($n \ge 11$) has a nonempty strict core in `avg-EQ` via an explicit residue-class construction of consecutive arcs of lengths $4$, $5$, and $3$, completely settling cycle strict-core existence ($n \notin \{9,10\}$) and cycle ordinary-core existence ($n \neq 10$).
- Added `verification/verify_all_cycles_strict_core.py` (pure-integer AST-clean verifier, `0` floats, `0` asserts, `0` division operators, dual-mode `-I -B` / `-I -B -O` `DIFF=0`) verifying the 14 symbolic inequalities for all $n \ge 11$, exhaustive $2^n-1$ coalition checks for $n \in \{1,\dots,8,11,12\}$, connected-coalition checks for $11 \le n \le 40$, and 4 negative controls.
- Aligned `paper/main.tex` metadata (`B2AGI, Transoperability` in `pdfkeywords` and visible `Keywords:`, `pdftitle`, `pdfauthor`, `https://www.transoperability.com/` before `https://www.transoperability.org/`) and replaced `xurl` with `url`.

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-03
- First public release.
