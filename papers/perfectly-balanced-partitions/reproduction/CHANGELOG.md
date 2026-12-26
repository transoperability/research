# Changelog

## 1.0.6 — 2026-12-25
- Must-fix 1: Corrected modulo-7 projected slice sizes in Proposition 4 (prop:spectrum), its proof (`2^7, 2^5, 2^3`), and Appendix A to state block-ordered slices over `(Q_0, Q_1, Q_2)` explicitly: `A=(7,5,3)`, `B=(3,7,5)`, `C=(5,3,7)`. Clarified that verifier token `seed_slices=7/3/5` reports the first-block (`Q_0`) slice size of each part `A, B, C` respectively.
- Must-fix 2: Added foundational citation Milne–Bulger–Herff (J. Math. Music 11(2–3), 2017/2018, doi:10.1080/17459737.2017.1395915) in Section 1, Appendix A, and bibliography; removed all `"proposed"` draft residue and compressed duplicated proof sketches in Appendix A to reference Propositions 4 and 5 cleanly.
- Recommended 1: Added Table 1 in Section 4 summarizing the phase-sign `s` distribution across all `24 x 68 = 1,632` pairs (`d=15`: 96/+1, 96/-1; `d=21`: 144/+1, 144/-1; `d=105`: 1,152 both).
- Recommended 2: Recorded in Section 4 that all `24` unordered tiling triples form a single orbit under `S_3(row) x S_3(col) x S_3(bit)` with canonical lexicographic representative `(A_rep, B_rep, C_rep)`.
- Recommended 3: Printed the full `27`-element (`180` matrices) and `13`-element (`72` triple matrices) cardinality spectrum lists in the proof of Proposition 4.
- Added cyclic-shift remark `(7,5,3) -> (3,7,5) -> (5,3,7)` and a brief Section 6 remark on the seed-minimality obstacle when lifting via `3x3x3` tensors to four distinct odd prime factors.

## 1.0.5 — 2026-12-25
- CRITICAL fix in Proposition 5(i): corrected order-165 Q-block sizes from `(1,2,8)` (which yield `(41,57,67)`) to `(2,3,6)` (which yield `(47,57,61)`, matching `verify_perfect_balance_3pq_v2.py`).
- Clarified Proposition 5(i) and Abstract to specify three pairwise distinct odd primes and arbitrary nonempty labelled 3-block partitions; reordered the lifting proof to place distinct-prime ordering first and added the CRT exponent-scaling remark.
- Moved the definition of `T_MPB(n)` before Proposition 5; corrected `Theorem 4.2` to `Theorem 4.4` of Lascabettes et al. in Proposition 5(ii)'s proof and Appendix A, adding explicit `2p`-periodicity and self-complementarity verification.
- Updated Section 4 verifier description to state the v2 exhaustive check (`1,632` pairs, `3,264` monic divisions), clarified Proposition 4 block incidence and slice-minimality wording, sharpened Section 6 open questions, and updated stale version labels in Appendix A, `README.md`, `RUN_RECORD.md`, and `CITATION.cff`.
- Cleaned `pdfkeywords`, added `b2agi.com` and `www.transoperability.org` alongside `www.transoperability.com`, and wrapped math in section headings with `\texorpdfstring`.

## 1.0.4 — 2026-12-16
- Released as 1.0.4: version 1.0.3 was already published (10.5281/zenodo.25235117); repackaged under the next version number.
- Added Proposition 3 (full 24-triple Fourier phase law across all 68 frequencies 1 <= k <= 104 with 3 nmid k, 35 nmid k, and non-filtered rank-1 counterexample), Proposition 4 (exact cardinality spectrum 27/13 and order-105 seed minimality), and Proposition 5 (general lifting to odd three-prime orders p1*p2*p3, order-165 witness 47/57/61, and T_MPB(6p) = 4).
- Added pure-integer exact-arithmetic verifier `verification/verify_perfect_balance_3pq_v2.py` and updated `verification/verify_perfect_balance_3pq_20261202.py` and Appendix A.
- Updated `paper/main.tex` (`\PassOptionsToPackage{hyphens}{url}`, `hidelinks`, `pdftitle`/`pdfauthor`, four common PDF keywords, `arXiv:2611.05441v2` citation), `CITATION.cff`, `README.md`, and `RUN_RECORD.md`.

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-02
- First public release.
