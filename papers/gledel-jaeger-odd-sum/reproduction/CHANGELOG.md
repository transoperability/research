# Changelog

## 1.0.3 · 13 December 2026

Aligned the citation file and README with this revision and distinguished historical verification from the additional finite collision check.

## Earlier changes in this revision
- Updated the abstract and added the `(3,4,4)` four-question collision example at the start of Section 1.
- Streamlined Step 3 of Theorem 2 into a two-branch occurrence-vector proof (mixed-type double vs. same-type doubles) while preserving the attribution to Jäger–Drewes Lemma 4(a)–(c) and Gledel–Jäger Lemma 3(f)–(g), as well as the Lean verification scope (`GJReview/OddFull.lean`, `GJReview/OddCollision.lean`).
- Added `crosscheck/step3_collision_check.py` and `crosscheck/step3_collision_expected.txt` to enumerate all Step 2 row types and pairings for `1 <= m <= 6` and verify the `(3,4,4)` example.
- Certificates, SAT encoders, Lean proofs, and DRAT/LRAT replay archives are unchanged from 1.0.2.

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-11-27
- Author affiliation and discovery keywords updated. Mathematical statements and evidence unchanged.

## 1.0.0 — 2026-11-26
First public release: the paper with its proofs, certificates and Lean files. Earlier pre-release versions were not published.
