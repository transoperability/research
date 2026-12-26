# Changelog

## 1.0.3 — 2026-12-14
- Added Proposition 3 characterizing the exact 5-triple separating set $\Delta(p^\ast, Q)$ out of all 98 admissible triples in $T_{L_{19}}$, highlighting the external separator $(6,13,15) \notin S \cup S'$ with exact rational signed squared cosines, and extended `verification/check_techne_witnesses_v3.py` to verify all 98 admissible triples.
- Explicitly separated the exact $\mathbb{Q}$-rational rank, reflection counterexample, and pairwise cosine-separation proofs in Sections 3 and 5 from the floating-point $K_4-e$ sampling in Section 4, bounded `least_squares` starts in Section 6, and the external Lean 4 report in Appendix A.
- Restricted the `891/95` $K_4-e$ counts in Example 1, Appendix A, and `verification/mapping_techne*.md` to floating-point numerical observations of the four two-triangle choices in `verification/scripts/techne_gar_n6.py` (lines 7--52) alongside the `494/506` single-choice check in `verification/scripts/techne_analytic_k4e.py`, removing `exact` and `minimum` claims not established over all 70 four-angle subsets.
- Clarified in Appendix A that the Lean source and private input records are held outside this release archive, aligned `README.md` dependencies and `python3 -I -B` execution paths, and removed past internal version labels.
- Updated `verification/scripts/techne_l19_{fast_gar,fast_mp,standalone,true_gar}.py` to write `l19_witness_generated.json` into per-run temporary directories (`tempfile.mkdtemp`), aligned Page-1 metadata, `[hidelinks]`, visible `Keywords:` line, and `CITATION.cff` (omitting empty `date-released`).

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
