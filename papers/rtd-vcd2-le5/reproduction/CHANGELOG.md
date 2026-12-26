# Changelog

## 1.0.3 — 2026-12-16
- Front-loaded the hand-verifiable parity obstruction (Lemma 1 and Table 1) into Section 2 and brought the complete self-contained proof of Theorem 1 into the main body (Section 3).
- Added Section 4 explicitly separating the unconditional direct human proof, the finite 13,824-assignment parity enumeration, and the conditional Lean 4 scopes (`ParityCollapse.lean` and `TwinFront.lean`).
- Updated author affiliation/URL metadata, versioned arXiv citations, common keywords, and scope-accurate `Use of AI tools.` statement.
- Fixed the trailing-coordinate parity check (`r[4]^r[5]^r[6]`) in `verification/locus_16row_control.py`, eliminated docstring escape warnings in `verification/parity_exact_locus_audit.py`, clarified `ALL-EQUAL` vs `ALL-EQUAL-SUBSET` across `parity_exact_locus_audit.py` and `parity_exact_structure.py`, and cleaned verification filenames.

## 1.0.2 — 2026-12-08
- Rewrote the opening to explain the problem, the earlier work it builds on and the question of this paper; made the acknowledgements specific and completed the references. Mathematics, certificates, verifiers and the replay record are unchanged from 1.0.1.

## 1.0.0 — 2026-12-01
- First public release.
- **1.0.3 (17 Dec 2026 update):** Added Section 5 (Open questions) before References stating the tight universal bound among 3, 4, and 5 and the unconditional Lean 4 formalization of Theorem 1.
