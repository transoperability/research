# Changelog

## 1.0.3 — 2026-12-25
- Must-fix 1: Consolidated checksums into a single archive-root `SHA256SUMS` manifest covering all 9 other files (including `verification/verify_meal_delivery_batching.py` and `witnesses/verify_meal_delivery_batching.log`), removing the duplicate `witnesses/SHA256SUMS` file.
- Recommended 1: Added the weighted and in-tour-delay generalization `delta* = alpha / (2*(beta*s - alpha*d))` (when `beta*s > alpha*d`, else pairing never pays) in Section 4, and added a half-line on timeout sign invariance in the Abstract.
- Recommended 2: Added a CLI guard to `verification/verify_meal_delivery_batching.py` rejecting unsupported arguments with exit status 2 (`sys.argv`).
- Recommended 3: Added Concept DOI `10.5281/zenodo.25021820` alongside previous archive DOI `10.5281/zenodo.25622073` on the title page, cleaned `pdfkeywords`, and added `b2agi.com` and `www.transoperability.org`.

## 1.0.2 — 2026-12-16

Fixed the third control check (`INVALID_INPUT 3`) in `verification/verify_meal_delivery_batching.py` so it explicitly sets $\tau_2 = 24$, computes $s = 0$, and confirms that $1/(2s)$ raises `ZeroDivisionError`; added a negative control in `RUN_RECORD.md`. Updated full-text attribution to Shi and Xu (arXiv:2408.01047v2, Eq. (2)) and clarified Weng and Yu (arXiv:2109.14156v1) in `paper/main.tex`, `verification/verify_meal_delivery_batching.py`, and `raw/REPORT_DELIVERY_KO.md`. Updated `RUN_RECORD.md` and `README.md` for version 1.0.2.

## 1.0.1

Revised the typography and clarified the verification labels. The mathematical results and verification tests are unchanged.

## 1.0.0 — 2026-12-10
- First public release.
