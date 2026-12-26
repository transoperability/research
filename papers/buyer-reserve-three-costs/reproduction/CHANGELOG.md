# Changelog

## 1.0.2 — 2026-12-14
- Added Section 3.1 (`\label{sec:independence}`), pinpointing the exact step where the buyer-level threshold analysis and Bellam's distributional averaging equation (Appendix B.1, Eq. (6)) depend on the independence assumption $F(\cdot \mid v) = F(\cdot)$.
- Added Section 5.1 (`\label{sec:below-1-20}`, Proposition 2) and exact rational script `verification/verify_independence_and_below_1_20.py`, proving the $0.82$ bound extends via the same interval certificate to $[1/25, 1/20]$ (78 leaves) and $[1/100, 1/20]$ (435 leaves), documenting why the interval certificate breaks down on $[1/1000, 1/20]$ (19 unresolved depth-18 boxes and $A_0 = 0$ division), and separating certificate breakdown from actual counterexamples (0 violations across 2,527 exact grid points; max excess $-5580291/76783700$).
- Updated Section 6, Appendix A, and PDF/author metadata (`Keywords`, `pdftitle`, `pdfauthor`, homepages).
- Preserved `verification/verify_3cost_20261204.py`, `verification/BuyerOfferingThreeCost.lean`, and `witnesses/k3_witnesses.json` unchanged from 1.0.0.

## 1.0.1 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.0.

## 1.0.0 — 2026-12-04
- First public release.
