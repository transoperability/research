# Changelog

## 1.0.3 — 2026-12-14
- Explicitly distinguished seller-offering with a price cap from buyer-offering with a reserve in Section 1.
- Added Example 2 (`\label{ex:gap-cap}`) and Figure 1 (`\label{fig:gap-cap}`) showing on a 2x2 instance why restricting caps to buyer values misses full-welfare interior caps.
- Expanded Section 5 (`\label{sec:gaps}`) to decompose the 1,761 gap probes into 820 positive-profit tie breakpoints, 40 zero-profit stay-out thresholds, and 901 piecewise-constant open subintervals, and identified the maximizing gap cap `20893939/399886900` as the `c=0` positive-profit tie in `(9/200, 209/4000)`.
- Added pure-integer verifier `verification/verify_gap_structure_and_small_example.py` (`0 float, 0 assert, 0 ast.Div`), cleaned internal control-comment labels in `verification/verify_seller_cap_20261203.py`, and updated PDF/author metadata (`Keywords`, `pdftitle`, `pdfauthor`, `.com`/`.org` homepages).

## 1.0.2 — 2026-12-09
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.1 — 2026-12-04
- Corrected [bellam] title to match arXiv:2612.03036v1 and fixed C2 ledger paths.
