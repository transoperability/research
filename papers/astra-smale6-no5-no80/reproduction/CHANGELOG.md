# Changelog

## 1.0.2 (2026-12-14)
- Neutralized all remaining shorthand control-label tokens across the verification script, JSON certificates, markdown logs, and manuscript to `positive_control`/`negative_control`, and regenerated `SHA256SUMS` and PDF/ZIP artifacts.

## preliminary 1.0.2 — 2026-12-14
- Added worked bridge subtraction and sign-reversal/permutation comparisons for No. 80 and No. 79 (branch 0) in Section 2, and explicit stored z-levels ([3], [1], [1]) for No. 79 (branch 1) in Section 5.
- Distinguished unchanged Lean 4 declarations from the new preliminary 1.0.2 exposition; replaced internal positive_control/negative_control stdout tokens with reader-friendly valid/invalid labels in `verify_smale6_no5_no80.py`.
- Added `pdftitle` and `pdfauthor` in `\hypersetup`, homepage links (`https://www.transoperability.com/`, `https://www.transoperability.org/`), and `ToT` keywords.

## 1.0.1 — 2026-12-09
- Expanded the opening to present the six-body finiteness question, the earlier work it builds on and the triangle-pair idea; updated the acknowledgements and references. Lean proofs, certificates, verifier and replay outputs are unchanged from 1.0.0.

## 1.0.0 — 2026-12-02
- First public release.
